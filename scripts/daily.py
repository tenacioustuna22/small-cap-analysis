"""The daily page: what changed today for each ticker with a status page, then where its watch
items stand. Writes reports/index.html (served on GitHub Pages) and reports/daily_state.json
(what earlier runs have shown, so each item is new for one session only).

Usage:
    python scripts/daily.py                    active tickers that have research/<T>/<T>_status.md
    python scripts/daily.py BFLY --refresh     ignore cached prices and EDGAR lists
    python scripts/daily.py --notice out.md    also write the one-line notice for the daily issue
    python scripts/daily.py --comments c.json  add the owner's replies on the daily issue as notes
    python scripts/daily.py --open             open the page in the browser

Flagged lines are also kept in research/<T>/<T>_flags.csv, with a note column for the owner's
commentary. --comments takes the issue's comments as one JSON list of GitHub API
comment objects; a reply after a notice becomes a note on that notice's session. Comments already
applied are remembered in the state file.

--comments also shows which sessions have a notice. For one of those (a late backup run, a market
holiday, a Saturday) or an earlier one the page is rebuilt and new notes are added, but no notice is written, no flag
is logged, and the state is left alone, so whatever arrived after the notice is new in the next one.
The page never goes back to an earlier session, or loses its prices to a failed rerun.
The notice mentions the owner only when something is flagged or failed (daily.needs_push).

.github/workflows/daily-report.yml runs this after each close.

The weekly full analysis is scripts/report.py (reports/<T>/full.html and reports/summary.html).
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import sys
import webbrowser
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv  # noqa: E402

from src import daily, edgar, news_watch, prices  # noqa: E402
from src.catalysts import earnings_from_quote, load_catalysts, next_filing_deadline  # noqa: E402
from src.daily_page import flag_log_html, render_daily, status_html, ticker_block  # noqa: E402
from src.ownership import parse_form4  # noqa: E402
from src.technicals import completed_bars, last_session, short_interest  # noqa: E402
from src.watchlist import load_tickers, load_watchlist  # noqa: E402

REPORTS_DIR = ROOT / "reports"
STATE_PATH = REPORTS_DIR / "daily_state.json"
RESEARCH = ROOT / "research"
PACIFIC = ZoneInfo("America/Los_Angeles")
REPO = os.environ.get("GITHUB_REPOSITORY", "tenacioustuna22/small-cap-analysis")
OWNER, NAME = REPO.split("/", 1)
PAGE_URL = f"https://{OWNER}.github.io/{NAME}/"


def status_path(ticker: str) -> Path:
    return RESEARCH / ticker / f"{ticker}_status.md"


def flags_path(ticker: str) -> Path:
    return RESEARCH / ticker / f"{ticker}_flags.csv"


def benchmark_ticker(ticker: str) -> str | None:
    """The W7 benchmark in the ticker's feeds file (kind = "correlation"), so it is set in one place."""
    path = RESEARCH / ticker / "watch" / f"{ticker}_feeds.toml"
    if not path.exists():
        return None
    for source in news_watch.load_config(path).sources:
        if source.get("kind") == "correlation" and source.get("ticker") == ticker:
            return source.get("benchmark")
    return None


def build(ticker: str, company: str, today: date, state: dict, refresh: bool) -> daily.Daily:
    d = daily.Daily(ticker, company, today)
    filings = edgar.recent_filings(profile := edgar.submissions(ticker, refresh=refresh))
    info: dict = {}
    try:
        info = prices.quote_info(ticker, refresh)
        bars, _ = completed_bars(prices.price_history(ticker, refresh), info)
        finished = last_session(info)
        if finished and bars and bars[-1].day < finished:  # never pass off an older session as the latest
            d.missing = finished
            raise prices.PriceError(f"{ticker}: Yahoo has no complete prices for {finished}")
        d.move = daily.price_move(bars)
        if d.move is None:
            d.price_error = "fewer than two completed sessions"
    except prices.PriceError as error:
        d.price_error = str(error)
    if d.move and (bench := benchmark_ticker(ticker)):
        try:
            bench_bars, _ = completed_bars(prices.price_history(bench, refresh), prices.quote_info(bench, refresh))
            change = daily.benchmark_move(bench_bars, d.move.day, d.move.previous_day)
        except prices.PriceError:
            change = None
        d.benchmark = daily.Benchmark(bench, change)
    if d.move:
        d.routine += daily.price_lines(d.move, benchmark=d.benchmark)
    else:
        d.routine.append(daily.Line("Price", f"Prices unavailable: {d.price_error}", "yfinance (unofficial)", flagged=True))
    short = short_interest(info) if info else None
    if short:
        d.routine.append(daily.short_line(short, daily.short_is_new(short, state, d.session)))

    # Anything since the previous completed session (a Monday covers the weekend). Items
    # already shown for an earlier session drop out through the state file.
    since = d.move.previous_day if d.move else today - timedelta(days=4)
    filing_lines, form4s = daily.filing_lines(filings, since)
    trades, unread = [], []
    for f in form4s:
        try:
            trades += parse_form4(edgar.xml_document(f), f)
        except (edgar.EdgarError, ET.ParseError):
            unread.append(f)
    folder = RESEARCH / ticker / "watch" / "reports"
    folder_url = f"https://github.com/{REPO}/tree/main/research/{ticker}/watch/reports"
    watch = daily.watch_lines(daily.watch_reports(folder, since),
                              lambda name: f"https://github.com/{REPO}/blob/main/research/{ticker}/watch/reports/{name}",
                              folder_url)
    candidates = filing_lines + daily.insider_lines(trades, unread) + watch
    keys = [f"{x.url}|{x.text[:60]}" for x in candidates]  # short, and stable for a given item
    new = set(daily.first_shown(keys, state.setdefault("shown", {}), d.session))
    d.changes = [x for x, k in zip(candidates, keys) if k in new]

    events = load_catalysts(ticker)
    for automatic in (earnings_from_quote(info, today) if info else None,
                      next_filing_deadline(filings, profile.get("category", ""), profile.get("fiscalYearEnd", ""), today)):
        if automatic:
            events.append(automatic)
    d.coming = daily.coming_up(events, today)
    return d


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the daily page, reports/index.html.")
    parser.add_argument("tickers", nargs="*", help="tickers (default: active ones with a status page)")
    parser.add_argument("--refresh", action="store_true", help="ignore cached prices and EDGAR lists")
    parser.add_argument("--notice", type=Path, help="write the daily issue comment here")
    parser.add_argument("--comments", type=Path, help="the daily issue's comments (GitHub API JSON), for notes")
    parser.add_argument("--open", action="store_true", help="open the page in the browser")
    args = parser.parse_args()
    load_dotenv(ROOT / ".env")
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # the Windows console is cp1252

    tickers = [t.upper() for t in args.tickers] or [t for t in load_tickers() if status_path(t).exists()]
    if not tickers:
        print("No active ticker has a research/<T>/<T>_status.md.")
        return 1
    watchlist = load_watchlist()
    now = datetime.now(PACIFIC)
    today = now.date()
    state = json.loads(STATE_PATH.read_text(encoding="utf-8")) if STATE_PATH.exists() else {}
    comments = json.loads(args.comments.read_text(encoding="utf-8")) if args.comments else []
    notes, posted = daily.notes_from_comments(comments, OWNER), daily.posted_sessions(comments)
    applied = set(state.setdefault("_notes_applied", []))

    blocks, notices, failed, push, keep_page = [], [], False, False, False
    for ticker in tickers:
        before = copy.deepcopy(state.get(ticker, {}))
        try:
            d = build(ticker, watchlist.get(ticker, {}).get("company", ""), today, state.setdefault(ticker, {}), args.refresh)
        except edgar.EdgarError as error:
            print(f"{ticker}: ERROR: {error}")
            notices.append(f"**{ticker}:** the daily page could not be built: {error}")
            failed = push = True
            continue
        failed = failed or d.move is None
        latest = max((day for t, day in posted if t == ticker), default="")
        repeat = d.session.isoformat() <= latest
        if repeat:
            state[ticker] = before
            if d.move is None or d.session.isoformat() < latest:
                keep_page = True  # it already shows this session, with prices, or a later one
        path = status_path(ticker)
        if path.exists():
            note = (f'From <a href="https://github.com/{REPO}/blob/main/research/{ticker}/{path.name}">{path.name}</a>, '
                    "kept up to date by hand after each watch report; the figures' sources are in the watch file.")
            status = status_html(path.read_text(encoding="utf-8"), REPO, ticker)
        else:
            note, status = "No status page yet.", ""
        links = [
            ("Full analysis (weekly)", f"{ticker}/full.html"),
            ("Watchlist summary", "summary.html"),
            ("Watch reports", f"https://github.com/{REPO}/tree/main/research/{ticker}/watch/reports"),
            ("Open watch issues", f"https://github.com/{REPO}/issues?q=is%3Aissue+is%3Aopen+label%3Awatch"),
        ]
        log_path = flags_path(ticker)
        rows = daily.load_flags(log_path)
        added = 0 if repeat else daily.log_flags(rows, d)
        mine = [n for n in notes if n.ticker == ticker and n.id not in applied]
        for n in mine:
            daily.add_note(rows, n.day, n.text, n.url)
            applied.add(n.id)
        if added or mine or not log_path.exists():
            daily.save_flags(log_path, rows)
        if mine:
            print(f"{ticker}: {len(mine)} note(s) from the daily issue")
        log_url = f"https://github.com/{REPO}/blob/main/research/{ticker}/{log_path.name}"
        flag_log = flag_log_html(daily.flag_days(rows, before=d.session), log_url)
        blocks.append(ticker_block(d, status, note, links, flag_log))
        notice = daily.notice_text(d, PAGE_URL)
        print(f"{notice}{' (already posted)' if repeat else ''}")
        if not repeat:
            notices.append(notice)
            push = push or daily.needs_push(d)

    index = REPORTS_DIR / "index.html"
    index.parent.mkdir(parents=True, exist_ok=True)
    if keep_page:
        print("Kept the page: it already shows a later session, or this one with prices.")
    elif blocks:  # with no ticker built, the last good page stays
        index.write_text(render_daily(blocks, now), encoding="utf-8")
        print(f"Wrote {index.relative_to(ROOT)}")
    state["_notes_applied"] = sorted(applied)
    STATE_PATH.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if args.notice:
        args.notice.unlink(missing_ok=True)  # no file means there is nothing to post
        if notices:
            args.notice.parent.mkdir(parents=True, exist_ok=True)
            lines = notices + ([f"cc @{OWNER}"] if push else [])
            args.notice.write_text("\n\n".join(lines) + "\n", encoding="utf-8")
    if args.open:
        webbrowser.open(index.as_uri())
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
