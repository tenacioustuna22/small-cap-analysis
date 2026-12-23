from datetime import date, timedelta

import pytest

from src.prices import Bar
from src.technicals import _bar_from_quote, completed_bars, compute_technicals, rolling_sma, rsi, short_interest

START = date(2025, 1, 1)


def bars(closes: list[float], volume: float = 1000) -> list[Bar]:
    return [Bar(START + timedelta(days=i), c, c * 1.01, c * 0.99, c, volume) for i, c in enumerate(closes)]


def test_moving_averages_high_low_and_returns():
    series = bars([10 + i * 0.01 for i in range(400)])  # a steady climb
    t = compute_technicals(series)

    assert t.last.close == pytest.approx(13.99)
    assert t.sma50 == pytest.approx(sum(10 + i * 0.01 for i in range(350, 400)) / 50)
    assert t.sma200 == pytest.approx(sum(10 + i * 0.01 for i in range(200, 400)) / 200)
    assert t.vs_sma50 > 0 and t.vs_sma200 > 0
    assert t.trend == "above both averages, with the 50-day above the 200-day"
    assert t.high52 == (series[-1].day, pytest.approx(13.99 * 1.01))
    assert t.from_high == pytest.approx((1 / 1.01 - 1) * 100)
    # 12 months back from 2026-02-04 is 2025-02-04, day 34 of the series.
    assert t.returns["12 months"] == pytest.approx((13.99 / 10.34 - 1) * 100)
    assert len(t.sma200_series) == 201 and len(t.sma50_series) == 351
    assert t.sma50_series[-1] == (series[-1].day, pytest.approx(t.sma50))
    assert t.rsi14 == 100.0  # no down days
    assert t.notes == []


def test_short_history_and_big_moves_are_noted():
    t = compute_technicals(bars([10, 10, 16, 16]))
    assert t.sma50 is None and t.trend == "not enough history"
    assert any("+60% on" in n for n in t.notes)
    assert any("only 4 sessions" in n for n in t.notes)

    split = [Bar(START, 10, 10, 10, 10, 1), Bar(START + timedelta(days=1), 2, 2, 2, 2, 1, split=0.2)]
    assert any("stock split" in n for n in compute_technicals(split).notes)


def test_sessions_below_a_dollar_are_counted_and_noted():
    t = compute_technicals(bars([1.2, 0.9, 1.1, 0.95, 0.8, 0.7]))
    assert t.sessions_below_1 == 3
    assert any("below $1.00 for the last 3 sessions" in n for n in t.notes)
    assert compute_technicals(bars([0.9, 1.0])).sessions_below_1 == 0


def test_rsi_and_rolling_average():
    assert rsi([1, 2] * 10) == pytest.approx(50, abs=5)
    assert rsi([5.0] * 5) is None
    assert rolling_sma(bars([1, 2, 3, 4]), 2) == [(START + timedelta(days=1), 1.5),
                                                 (START + timedelta(days=2), 2.5),
                                                 (START + timedelta(days=3), 3.5)]


def test_live_session_is_left_out():
    series = bars([10, 11, 12])
    last_day = series[-1].day
    stamp = (last_day - date(1970, 1, 1)).days * 86400 + 15 * 3600  # 15:00 UTC that day
    live = {"marketState": "REGULAR", "regularMarketTime": stamp, "gmtOffSetMilliseconds": -18000000}
    kept, dropped = completed_bars(series, live)
    assert dropped and kept[-1].close == 11
    assert completed_bars(series, {**live, "marketState": "POST"}) == (series, False)


def test_before_the_open_the_previous_session_is_complete():
    series = bars([10, 11, 12])
    last_day = series[-1].day
    close = (last_day - date(1970, 1, 1)).days * 86400 + 21 * 3600  # 21:00 UTC, the close that day
    pre = {"marketState": "PRE", "regularMarketTime": close, "gmtOffSetMilliseconds": -18000000}
    assert completed_bars(series, pre) == (series, False)  # 2026-11-24: this bar was dropped
    placeholder = series + bars([10, 11, 12, 12.5])[-1:]  # a bar dated the next day, before its open
    placeholder[-1] = placeholder[-1].__class__(last_day + timedelta(days=1), 12.5, 12.5, 12.5, 12.5, 0)
    kept, dropped = completed_bars(placeholder, pre)
    assert dropped and kept == series


def test_short_interest_from_quote_data():
    info = {"sharesShort": 34272659, "shortPercentOfFloat": 0.1593, "shortRatio": 6.72,
            "dateShortInterest": 1793318400, "sharesShortPriorMonth": 31641985}
    s = short_interest(info)
    assert s.pct_float == pytest.approx(15.93)
    assert s.as_of == date(2026, 10, 30)
    assert s.change_pct == pytest.approx(8.31, abs=0.01)
    assert short_interest({}) is None


def test_a_session_yahoo_blanked_overnight_comes_from_the_quote():
    """2026-12-23 02:56 UTC: the history had no close for 12-22, so 12-21 passed for the latest."""
    series = [Bar(date(2026, 12, 18), 6.6, 6.8, 6.5, 6.61, 13602000), Bar(date(2026, 12, 21), 6.5, 6.6, 6.4, 6.43, 3191800)]
    info = {"marketState": "PREPRE", "regularMarketTime": 1797973202, "gmtOffSetMilliseconds": -18000000,
            "regularMarketOpen": 6.2, "regularMarketDayHigh": 6.2795, "regularMarketDayLow": 5.66,
            "regularMarketPrice": 5.73, "regularMarketVolume": 3786745, "regularMarketPreviousClose": 6.43}
    kept, dropped = completed_bars(series, info)
    assert not dropped and kept[:2] == series
    assert kept[2] == Bar(date(2026, 12, 22), 6.2, 6.2795, 5.66, 5.73, 3786745)
    assert completed_bars(kept, info) == (kept, False)  # nothing to add when the history has it
    # Not while the market is open, with a value missing, or with a session in between missing too.
    assert _bar_from_quote(series, {**info, "marketState": "REGULAR"}) is None
    assert _bar_from_quote(series, {**info, "regularMarketOpen": None}) is None
    assert _bar_from_quote(series[:1], info) is None
