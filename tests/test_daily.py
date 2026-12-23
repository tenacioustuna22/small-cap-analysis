import importlib.util
import json
from datetime import date, timedelta
from pathlib import Path

import pytest

from src import daily
from src.catalysts import Catalyst
from src.edgar import Filing
from src.ownership import PLAN_SALE, SALE, InsiderTrade
from src.prices import Bar
from src.technicals import ShortInterest

START = date(2026, 1, 1)


def bars(closes: list[float], volumes: list[float] | None = None) -> list[Bar]:
    volumes = volumes or [1000.0] * len(closes)
    return [Bar(START + timedelta(days=i), c, c * 1.01, c * 0.99, c, v) for i, (c, v) in enumerate(zip(closes, volumes))]


def test_price_move_change_volume_ratio_and_flags():
    series = bars([10.0] * 60 + [10.6], [1000.0] * 60 + [2500.0])
    move = daily.price_move(series)
    assert move.change_pct == pytest.approx(6.0)
    assert move.volume50 == pytest.approx(1000.0)
    assert move.volume_ratio == pytest.approx(2.5)
    assert move.new_high and not move.new_low
    lines = daily.price_lines(move)
    assert lines[0].flagged and "+6.0% on the day" in lines[0].text and "2.5× its 50-day average" in lines[0].text
    assert lines[1].text.startswith("New 52-week high") and lines[1].flagged


@pytest.mark.parametrize("close, volume, flagged", [
    (10.49, 1000.0, False),  # +4.9%, normal volume
    (10.50, 1000.0, True),   # +5.0%
    (9.50, 1000.0, True),    # -5.0%
    (10.10, 1999.0, False),  # volume 1.999x
    (10.10, 2000.0, True),   # volume 2x
])
def test_price_thresholds_on_both_sides(close, volume, flagged):
    series = bars([10.0] * 30 + [11.0] + [10.0] * 30 + [close], [1000.0] * 61 + [volume])  # 11.0 keeps the high
    assert daily.price_lines(daily.price_move(series))[0].flagged is flagged


def test_a_new_low_is_flagged_and_too_little_history_gives_none():
    move = daily.price_move(bars([10.0] * 5 + [8.0]))
    assert move.new_low and move.volume50 is None
    assert any(line.text.startswith("New 52-week low") for line in daily.price_lines(move))
    assert daily.price_move(bars([10.0])) is None


def short(shares, prior, as_of=date(2026, 11, 14)):
    return ShortInterest(shares, 6.1, 3.2, as_of, prior, date(2026, 10, 31))


def test_short_interest_flagged_only_on_a_new_report_past_ten_percent():
    assert daily.short_line(short(11.0e6, 10.0e6), is_new=True).flagged
    assert not daily.short_line(short(10.9e6, 10.0e6), is_new=True).flagged
    assert not daily.short_line(short(9.1e6, 10.0e6), is_new=True).flagged
    assert daily.short_line(short(9.0e6, 10.0e6), is_new=True).flagged
    line = daily.short_line(short(11.0e6, 10.0e6), is_new=False)
    assert not line.flagged and line.text.startswith("No new report")


def test_short_report_is_new_for_the_first_session_seen_and_on_a_rerun_of_it():
    state = {}
    s = short(11e6, 10e6)
    assert daily.short_is_new(s, state, date(2026, 11, 24))
    assert daily.short_is_new(s, state, date(2026, 11, 24))  # rerun
    assert not daily.short_is_new(s, state, date(2026, 11, 25))
    assert daily.short_is_new(short(12e6, 11e6, date(2026, 11, 28)), state, date(2026, 12, 1))


def test_filings_are_grouped_and_dated_and_form4s_set_aside():
    filings = [
        Filing("8-K", date(2026, 11, 24), "", "k1", items="2.02,9.01"),
        Filing("8-K", date(2026, 11, 23), "", "k2", items="3.01"),
        Filing("424B5", date(2026, 11, 24), "", "p"),
        Filing("10-Q", date(2026, 11, 21), "", "q", report_date=date(2026, 9, 30)),
        Filing("4", date(2026, 11, 22), "", "f4"),
        Filing("SCHEDULE 13G", date(2026, 11, 22), "", "g"),
        Filing("144", date(2026, 11, 22), "", "n"),
        Filing("8-K", date(2026, 11, 20), "", "old", items="8.01"),  # before the window
    ]
    lines, form4s = daily.filing_lines(filings, since=date(2026, 11, 21))
    by_url = {line.url: line for line in lines}
    assert set(by_url) == {"k1", "k2", "p", "q", "g", "n"}
    assert [f.url for f in form4s] == ["f4"]
    assert not by_url["k1"].flagged and by_url["k2"].flagged  # 3.01 is a flagged item
    assert by_url["p"].flagged and by_url["q"].flagged and not by_url["g"].flagged
    assert by_url["q"].text == "10-Q for the period ended 2026-09-30"
    assert "9.01" not in by_url["k1"].text
    assert lines[0].source.endswith("2026-11-24")  # newest first


def test_insider_lines_flag_discretionary_trades_only():
    f = Filing("4", date(2026, 11, 22), "", "f4")
    trades = [
        InsiderTrade("Jane Doe", "CEO", date(2026, 11, 20), "S", SALE, 10000, 6.1, False, 5e5, f),
        InsiderTrade("John Roe", "Director", date(2026, 11, 19), "S", PLAN_SALE, 5000, 6.0, False, 1e5, f),
    ]
    lines = daily.insider_lines(trades, [Filing("4", date(2026, 11, 22), "", "bad")])
    assert lines[0].flagged and "Jane Doe (CEO): open-market sale, 10,000 shares at $6.10" in lines[0].text
    assert not lines[1].flagged
    assert lines[2].text == "4 filed (not read)"


REPORT = """BFLY: 1 significant (W2 Merge Labs raise), 3 nothing new, 6 skipped

```
BFLY: 1 significant (W2 Merge Labs raise), 3 nothing new, 6 skipped

BFLY watch report, 2026-11-25

New findings
- [W2] SIGNIFICANT Merge Labs raised $500M,
  2026-11-24. Source: https://example.com
  Thesis: supports, because the partner can pay

Nothing new
- W1, W3: checked
```
"""


def test_watch_report_count_line_and_findings(tmp_path):
    (tmp_path / "BFLY_2026-11-25_pm.md").write_text(REPORT, encoding="utf-8")
    (tmp_path / "BFLY_2026-11-20_am.md").write_text("BFLY: 0 significant, 0 new, 1 nothing new, 0 skipped\n", encoding="utf-8")
    (tmp_path / "notes.md").write_text("not a report", encoding="utf-8")
    reports = daily.watch_reports(tmp_path, since=date(2026, 11, 24))
    assert [r.name for r in reports] == ["BFLY_2026-11-25_pm.md"]
    r = reports[0]
    assert r.summary.startswith("BFLY: 1 significant") and r.significant and r.slot == "pm"
    assert r.findings[0].startswith("[W2] SIGNIFICANT Merge Labs raised $500M, 2026-11-24.")
    line = daily.watch_lines(reports, lambda name: f"https://x/{name}")[0]
    assert line.flagged and line.url == "https://x/BFLY_2026-11-25_pm.md"
    quiet = daily.parse_watch_report("BFLY_2026-11-24_am-2.md", "BFLY: 0 significant, 0 new, 1 nothing new, 0 skipped")
    assert not quiet.significant and quiet.findings == [] and quiet.slot == "am-2"


def test_first_shown_keeps_items_on_a_rerun_and_drops_them_the_next_session():
    shown = {"old": "2026-09-01"}
    assert daily.first_shown(["a", "b"], shown, date(2026, 11, 24)) == ["a", "b"]
    assert daily.first_shown(["a", "b"], shown, date(2026, 11, 24)) == ["a", "b"]  # rerun
    assert daily.first_shown(["a", "b", "c"], shown, date(2026, 11, 25)) == ["c"]
    assert "old" not in shown


def test_coming_up_window():
    events = [
        Catalyst(date(2026, 12, 1), "2026-12-01", "Evercore fireside chat", "conference", "u", "catalysts.csv"),
        Catalyst(date(2027, 2, 26), "2027-02-26", "10-K due", "filing deadline", "", "SEC deadline", estimate=True),
    ]
    lines = daily.coming_up(events, date(2026, 11, 24))
    assert [line.text for line in lines] == ["2026-12-01: Evercore fireside chat"]


def test_nothing_changed_and_the_notice():
    move = daily.price_move(bars([10.0] * 30 + [11.0] + [10.0] * 30 + [10.1]))  # 11.0 keeps the high
    d = daily.Daily("BFLY", "Butterfly Network", date(2026, 11, 24), move=move, routine=daily.price_lines(move))
    assert d.nothing_changed
    text = daily.notice_text(d, "https://p")
    assert text.startswith(f"**BFLY session {move.day}:** $10.10, +1.0%") and "nothing else changed" in text
    assert "⚑" not in text

    big = daily.price_move(bars([10.0] * 60 + [11.0], [1000.0] * 60 + [3000.0]))
    d = daily.Daily("BFLY", "", date(2026, 11, 24), move=big, routine=daily.price_lines(big),
                    changes=[daily.Line("SEC filing", "8-K: 2.02", "SEC EDGAR, filed 2026-11-24", "k"),
                             daily.Line("Watch report", "BFLY: 0 significant", "watch report", "w")])
    text = daily.notice_text(d, "https://p")
    assert not d.nothing_changed
    assert "+10.0% ⚑" in text and "volume 3.0× average ⚑" in text and "new 52-week high ⚑" in text
    assert "1 new filing ·" in text and "watch: nothing significant" in text

    none = daily.Daily("BFLY", "", date(2026, 11, 24), price_error="HTTP 429")
    text = daily.notice_text(none, "u")
    assert "prices unavailable (HTTP 429)" in text
    assert "<!--" not in text  # unmarked, so a later run can still post the session


def test_quiet_watch_reports_share_one_line():
    quiet = [daily.parse_watch_report(f"BFLY_2026-11-2{i}_pm.md", "BFLY: 0 significant, 0 new, 1 nothing new, 0 skipped")
             for i in (3, 4)]
    found = daily.parse_watch_report("BFLY_2026-11-24_am.md", "BFLY: 0 significant, 1 new (W2 x), 0 nothing new, 0 skipped")
    lines = daily.watch_lines(quiet + [found], lambda n: n, "folder")
    assert [line.text for line in lines] == ["BFLY: 0 significant, 1 new (W2 x), 0 nothing new, 0 skipped",
                                            "2 reports with nothing new"]
    assert lines[1].source == "watch reports 11-24 pm, 11-23 pm" and lines[1].url == "folder"


# ------------------------------------------------------------------ benchmark, flag log, notes


def test_benchmark_move_needs_both_sessions():
    series = bars([10.0, 10.5, 10.29])
    assert daily.benchmark_move(series, series[-1].day, series[-2].day) == pytest.approx(-2.0)
    assert daily.benchmark_move(series, series[-1].day + timedelta(days=1), series[-1].day) is None


def test_price_line_shows_the_benchmark_and_the_gap():
    move = daily.price_move(bars([10.0] * 30 + [11.0] + [10.0] * 30 + [10.63]))
    line = daily.price_lines(move, benchmark=daily.Benchmark("ARKK", 2.1))[0]
    assert "ARKK +2.1% the same session (+4.2 points against it)" in line.text
    missing = daily.price_lines(move, benchmark=daily.Benchmark("ARKK", None))[0]
    assert "ARKK not available for that session" in missing.text
    d = daily.Daily("BFLY", "", date(2026, 11, 24), move=move, benchmark=daily.Benchmark("ARKK", 2.1))
    text = daily.notice_text(d, "u")
    assert "+6.3% ⚑ (ARKK +2.1%)" in text and text.endswith(f"<!-- daily BFLY {move.day} -->")


def flagged_day(day=date(2026, 11, 23)):
    move = daily.price_move(bars([10.0] * 30 + [11.0] + [10.0] * 30 + [10.63]))
    return daily.Daily("BFLY", "", day, move=move, routine=daily.price_lines(move),
                       changes=[daily.Line("SEC filing", "8-K: 3.01", "SEC EDGAR", "k", flagged=True),
                                daily.Line("SEC filing", "8-K: 2.02", "SEC EDGAR", "k2")])


def test_log_flags_adds_each_flag_once_dated_by_session():
    d = flagged_day()
    rows = []
    assert daily.log_flags(rows, d) == 2
    assert daily.log_flags(rows, d) == 0  # a rerun
    assert {r["date"] for r in rows} == {d.session.isoformat()}
    assert [r["group"] for r in rows] == ["Price", "SEC filing"]
    failed = daily.Daily("BFLY", "", date(2026, 11, 24), price_error="HTTP 429",
                         routine=[daily.Line("Price", "Prices unavailable: HTTP 429", "yfinance", flagged=True)])
    assert daily.log_flags(rows, failed) == 0


def test_notes_go_on_the_sessions_first_row_or_a_row_of_their_own(tmp_path):
    rows = []
    daily.log_flags(rows, flagged_day())
    day = rows[0]["date"]
    daily.add_note(rows, day, "Likely the Nvidia CEO news")
    daily.add_note(rows, day, "Likely the Nvidia CEO news")  # the same note again
    daily.add_note(rows, day, "Volume was light")
    assert rows[0]["note"] == "Likely the Nvidia CEO news | Volume was light" and rows[1]["note"] == ""
    daily.add_note(rows, "2026-01-10", "Quiet day, fell 4%", "https://c")
    assert rows[-1]["group"] == daily.NOTE_GROUP and rows[-1]["url"] == "https://c"
    path = tmp_path / "BFLY_flags.csv"
    daily.save_flags(path, rows)
    again = daily.load_flags(path)
    assert [r["date"] for r in again] == ["2026-01-10", day, day]  # sorted, a day's order kept
    days = daily.flag_days(again, before=date(2026, 11, 24))
    assert [fd.day for fd in days] == [day, "2026-01-10"]
    assert days[0].notes == ["Likely the Nvidia CEO news", "Volume was light"] and len(days[0].flags) == 2
    assert days[1].flags == [] and days[1].notes == ["Quiet day, fell 4%"]
    assert daily.flag_days(again, before=date.fromisoformat(day))[0].day == "2026-01-10"  # the current session is left out


def comment(cid, login, body, created):
    return {"id": cid, "user": {"login": login}, "body": body, "created_at": created, "html_url": f"https://c/{cid}"}


def test_notes_come_from_the_owners_replies_after_a_notice():
    comments = [
        comment(1, "tenacioustuna22", "Before any notice", "2026-11-20T10:00:00Z"),
        comment(2, "github-actions[bot]", "**BFLY session 2026-11-23:** ... <!-- daily BFLY 2026-11-23 -->", "2026-11-23T21:50:00Z"),
        comment(3, "tenacioustuna22", "> **BFLY session 2026-11-23:** quoted\n\nLikely the Nvidia\nCEO news", "2026-11-23T23:00:00Z"),
        comment(4, "someone-else", "Buy now!", "2026-11-23T23:05:00Z"),
        comment(5, "tenacioustuna22", "2026-11-20: Fell with ARKK", "2026-11-24T01:00:00Z"),
        comment(6, "TenaciousTuna22", "BFLY: Short report out", "2026-11-24T02:00:00Z"),
        comment(7, "github-actions[bot]", "**BFLY session 2026-11-24:** ... <!-- daily BFLY 2026-11-24 -->", "2026-11-24T21:50:00Z"),
        comment(8, "tenacioustuna22", "AI: names aren't tickers, 2026-13-01: nor bad dates", "2026-11-24T22:00:00Z"),
    ]
    notes = daily.notes_from_comments(comments, "tenacioustuna22")
    assert [(n.id, n.day, n.text) for n in notes] == [
        (3, "2026-11-23", "Likely the Nvidia CEO news"),
        (5, "2026-11-20", "Fell with ARKK"),
        (6, "2026-11-23", "Short report out"),
        (8, "2026-11-24", "AI: names aren't tickers, 2026-13-01: nor bad dates"),
    ]
    assert notes[0].url == "https://c/3" and notes[0].ticker == "BFLY"


def test_note_links_are_short_and_escaped():
    from src.daily_page import flag_log_html, note_html
    html = note_html("See https://www.sec.gov/Archives/x.htm; <b>bold</b>")
    assert html == 'See <a href="https://www.sec.gov/Archives/x.htm">sec.gov</a>; &lt;b&gt;bold&lt;/b&gt;'
    one = flag_log_html([daily.FlagDay("2026-11-23", [], ["n"])], "log")
    assert "The latest flagged session" in one and "No note yet" not in one


# ------------------------------------------------------------------ one notice per session

QUIET = [10.0] * 30 + [11.0] + [10.0] * 30 + [10.1]
UP = [10.0] * 60 + [11.0]


def a_day(closes, *changes):
    move = daily.price_move(bars(closes))
    return daily.Daily("BFLY", "", move.day, move=move, routine=daily.price_lines(move), changes=list(changes))


def test_only_a_flag_or_missing_prices_needs_a_push():
    significant = daily.Line("Watch report", "BFLY: 1 significant", "watch report", "w", flagged=True)
    filing = daily.Line("SEC filing", "8-K: 2.02", "SEC EDGAR", "k", flagged=True)
    assert not daily.needs_push(a_day(QUIET))
    assert not daily.needs_push(a_day(QUIET, significant))  # its own issue already pushed
    assert daily.needs_push(a_day(QUIET, significant, filing))
    assert daily.needs_push(a_day(UP))
    assert daily.needs_push(daily.Daily("BFLY", "", date(2026, 11, 24), price_error="HTTP 429"))


def test_posted_sessions_come_from_the_bots_marks_only():
    mark = "<!-- daily BFLY 2026-11-24 -->"
    comments = [{"user": {"login": "github-actions[bot]"}, "body": f"text {mark}"},
                {"user": {"login": "someone"}, "body": mark.replace("24", "25")},
                {"user": None, "body": None}]
    assert daily.posted_sessions(comments) == {("BFLY", "2026-11-24")}


@pytest.fixture
def script(tmp_path, monkeypatch):
    """scripts/daily.py writing to tmp_path, with build() replaced: the returned function runs it
    for a day's closes and filings, and gives the exit code and the notice (None if not written)."""
    path = Path(__file__).resolve().parents[1] / "scripts" / "daily.py"
    spec = importlib.util.spec_from_file_location("daily_script", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, "ROOT", tmp_path)
    monkeypatch.setattr(module, "REPORTS_DIR", tmp_path / "reports")
    monkeypatch.setattr(module, "STATE_PATH", tmp_path / "reports" / "daily_state.json")
    monkeypatch.setattr(module, "RESEARCH", tmp_path / "research")
    monkeypatch.setattr(module, "OWNER", "me")
    monkeypatch.setattr(module.sys.stdout, "reconfigure", lambda **kw: None, raising=False)
    (tmp_path / "research" / "BFLY").mkdir(parents=True)
    notice, comments = tmp_path / "out" / "notice.md", tmp_path / "comments.json"

    def run(closes, filings=(), posted=()):
        def build(ticker, company, today, state, refresh):
            if isinstance(closes, date):
                return daily.Daily("BFLY", "", closes, price_error="no close", missing=closes)
            if closes is None:
                raise module.edgar.EdgarError("HTTP 503")
            d = a_day(closes)
            new = daily.first_shown(list(filings), state.setdefault("shown", {}), d.session)
            d.changes = [daily.Line("SEC filing", k, "SEC EDGAR", k, flagged=True) for k in new]
            return d
        monkeypatch.setattr(module, "build", build)
        comments.write_text(json.dumps(list(posted)), encoding="utf-8")
        monkeypatch.setattr(module.sys, "argv", ["daily.py", "BFLY", "--notice", str(notice), "--comments", str(comments)])
        code = module.main()
        return code, notice.read_text(encoding="utf-8") if notice.exists() else None

    run.root = tmp_path
    return run


def test_a_posted_session_is_not_repeated_but_takes_notes_and_keeps_late_items_for_the_next(script):
    flags, state = script.root / "research/BFLY/BFLY_flags.csv", script.root / "reports/daily_state.json"
    code, first = script(UP, ["8-K a"])
    assert code == 0 and "cc @me" in first
    logged, before = daily.load_flags(flags), json.loads(state.read_text(encoding="utf-8"))
    posted = [comment(1, daily.BOT, first, "2026-11-24T21:50:00Z"), comment(2, "me", "my view", "2026-11-24T22:00:00Z")]

    code, notice = script(UP, ["8-K a", "8-K late"], posted)
    page = (script.root / "reports/index.html").read_text(encoding="utf-8")
    assert code == 0 and notice is None
    assert "8-K a" in page and "8-K late" in page
    rows = daily.load_flags(flags)
    assert len(rows) == len(logged) and rows[0]["note"] == "my view"
    assert json.loads(state.read_text(encoding="utf-8"))["BFLY"] == before["BFLY"]

    code, notice = script(UP + [11.1], ["8-K a", "8-K late"], posted)
    assert "1 new filing (1 flagged" in notice and "cc @me" in notice


def test_a_quiet_session_is_posted_without_a_mention(script):
    code, notice = script(QUIET)
    assert code == 0 and "nothing else changed" in notice and "@" not in notice


def test_a_failed_build_keeps_the_last_page_and_mentions_the_owner(script):
    script(QUIET)
    page = (script.root / "reports/index.html").read_text(encoding="utf-8")
    code, notice = script(None)
    assert code == 1 and "could not be built: HTTP 503" in notice and "cc @me" in notice
    assert (script.root / "reports/index.html").read_text(encoding="utf-8") == page


def test_the_flag_log_has_the_same_line_endings_on_every_system(tmp_path):
    path = tmp_path / "BFLY_flags.csv"
    daily.save_flags(path, [{"date": "2026-11-24", "group": "Price", "what": "x"}])
    assert b"\r" not in path.read_bytes()


def test_the_page_never_goes_back_to_an_earlier_session_or_loses_its_prices(script):
    _, notice = script(UP)
    page = script.root / "reports/index.html"
    good, state = page.read_text(encoding="utf-8"), (script.root / "reports/daily_state.json").read_text(encoding="utf-8")
    posted = [comment(1, daily.BOT, notice, "2026-11-24T21:50:00Z")]
    code, notice = script(UP[:-1], ["8-K a"], posted)  # the late run of 2026-12-22 found only 12-21
    assert code == 0 and notice is None
    code, notice = script(a_day(UP).session, [], posted)  # the posted session, now without its close
    assert code == 1 and notice is None
    assert page.read_text(encoding="utf-8") == good
    assert (script.root / "reports/daily_state.json").read_text(encoding="utf-8") == state


def test_not_marked_significant_is_not_a_flag():
    text = ("BFLY: 0 significant, 1 new (W3 minutes), 0 nothing new, 0 skipped\n\nNew findings\n"
            "- [W3] Minutes of the discovery conference.\n  - Not marked SIGNIFICANT. Not a ruling.\n")
    report = daily.parse_watch_report("BFLY_2026-12-18_am.md", text)
    assert not report.significant and not daily.watch_lines([report], str)[0].flagged
    for mark in ("[W5] SIGNIFICANT: Kaon", '[W7] SIGNIFICANT ("staying high") The', "**SIGNIFICANT** x"):
        report = daily.parse_watch_report("BFLY_2026-12-18_am.md", f"count line\n\nNew findings\n- {mark}\n")
        assert report.significant and report.marked == [mark]
