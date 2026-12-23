"""What changed today, for the daily page and its notice. Pure functions; fetching is in
scripts/daily.py.

Every line carries its source and date. Routine numbers (price, volume, short interest) are shown
every day and flagged past the thresholds below. Filings, insider trades and watch reports are
listed when they are new: an item counts as new on the first run that sees it (recorded in
reports/daily_state.json), and stays on that day's page if the run is repeated.
"""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

from src.catalysts import Catalyst, recent_8ks
from src.dilution import OFFERING_FORMS
from src.edgar import Filing
from src.ownership import DISCRETIONARY, HOLDER_FORMS, INSIDER_FORMS, InsiderTrade
from src.prices import Bar
from src.technicals import ShortInterest, sma


@dataclass(frozen=True)
class Thresholds:
    """Owner's choice, 2026-11-24."""
    price_pct: float = 5.0  # close-to-close move on the day, either way
    volume_ratio: float = 2.0  # the day's volume against the 50 sessions before it
    short_pct: float = 10.0  # change in short interest between two reports, either way


THRESHOLDS = Thresholds()
COMING_UP_DAYS = 14
STATE_DAYS = 45  # how long the state file remembers what it has shown
PERIODIC = {"10-Q", "10-Q/A", "10-K", "10-K/A"}
OTHER_FORMS = {"144": "Notice of a proposed insider sale (Form 144)"}


@dataclass(frozen=True)
class Line:
    group: str  # Price, Short interest, SEC filing, Insider trade, Watch report, Coming up
    text: str
    source: str  # who says so, and when
    url: str = ""
    flagged: bool = False


@dataclass(frozen=True)
class Benchmark:
    """What the benchmark (the W7 one in the feeds file, ARKK for BFLY) did in the same session."""
    ticker: str
    change_pct: float | None  # None when it has no bar for one of the two sessions


def benchmark_move(bars: list[Bar], day: date, previous_day: date) -> float | None:
    closes = {b.day: b.close for b in bars}
    if not closes.get(previous_day) or day not in closes:
        return None
    return (closes[day] / closes[previous_day] - 1) * 100


@dataclass(frozen=True)
class PriceMove:
    day: date
    close: float
    previous_day: date
    previous_close: float
    volume: float
    volume50: float | None  # average of the 50 sessions before `day`
    high52: tuple[date, float] | None  # the year before `day`, not counting it
    low52: tuple[date, float] | None
    high: float
    low: float

    @property
    def change_pct(self) -> float:
        return (self.close / self.previous_close - 1) * 100

    @property
    def volume_ratio(self) -> float | None:
        return self.volume / self.volume50 if self.volume50 else None

    @property
    def new_high(self) -> bool:
        return self.high52 is not None and self.high > self.high52[1]

    @property
    def new_low(self) -> bool:
        return self.low52 is not None and self.low < self.low52[1]


def price_move(bars: list[Bar]) -> PriceMove | None:
    """The last completed session against the one before. `bars` are completed sessions,
    oldest first (see technicals.completed_bars)."""
    if len(bars) < 2 or not bars[-2].close:
        return None
    last, previous = bars[-1], bars[-2]
    before = bars[:-1]
    year = [b for b in before if b.day > last.day - timedelta(days=365)]
    high = max(year, key=lambda b: b.high) if year else None
    low = min(year, key=lambda b: b.low) if year else None
    return PriceMove(
        day=last.day, close=last.close, previous_day=previous.day, previous_close=previous.close,
        volume=last.volume, volume50=sma([b.volume for b in before], 50),
        high52=(high.day, high.high) if high else None, low52=(low.day, low.low) if low else None,
        high=last.high, low=last.low,
    )


def _shares(value: float) -> str:
    if value >= 1e6:
        return f"{value / 1e6:.1f}M"
    if value >= 1e3:
        return f"{value / 1e3:.0f}K"
    return f"{value:,.0f}"


def _against(benchmark: Benchmark | None, change_pct: float) -> str:
    if benchmark is None:
        return ""
    if benchmark.change_pct is None:
        return f"; {benchmark.ticker} not available for that session"
    gap = change_pct - benchmark.change_pct
    return f"; {benchmark.ticker} {benchmark.change_pct:+.1f}% the same session ({gap:+.1f} points against it)"


def price_lines(move: PriceMove, t: Thresholds = THRESHOLDS, benchmark: Benchmark | None = None) -> list[Line]:
    source = f"yfinance (unofficial), session {move.day}"
    ratio = move.volume_ratio
    volume = f"volume {_shares(move.volume)}" + (f", {ratio:.1f}× its 50-day average" if ratio else "")
    lines = [Line(
        "Price",
        f"Closed ${move.close:,.2f}, {move.change_pct:+.1f}% on the day (from ${move.previous_close:,.2f} "
        f"on {move.previous_day}){_against(benchmark, move.change_pct)}; {volume}",
        source,
        flagged=abs(move.change_pct) >= t.price_pct or (ratio is not None and ratio >= t.volume_ratio),
    )]
    if move.new_high:
        lines.append(Line("Price", f"New 52-week high: ${move.high:,.2f} during the session (previous high "
                                   f"${move.high52[1]:,.2f} on {move.high52[0]})", source, flagged=True))
    if move.new_low:
        lines.append(Line("Price", f"New 52-week low: ${move.low:,.2f} during the session (previous low "
                                   f"${move.low52[1]:,.2f} on {move.low52[0]})", source, flagged=True))
    return lines


def short_line(short: ShortInterest, is_new: bool, t: Thresholds = THRESHOLDS) -> Line:
    parts = [f"{_shares(short.shares)} shares short"]
    if short.pct_float is not None:
        parts.append(f"{short.pct_float:.1f}% of float")
    if short.days_to_cover is not None:
        parts.append(f"{short.days_to_cover:.1f} days to cover")
    text = ", ".join(parts) + f", as of {short.as_of or 'an unknown date'}"
    change = short.change_pct
    if change is not None:
        text += f"; {change:+.0f}% against {_shares(short.prior_shares)} on {short.prior_as_of or 'the report before'}"
    text = ("New report: " if is_new else "No new report. Latest: ") + text
    flagged = is_new and change is not None and abs(change) >= t.short_pct
    return Line("Short interest", text, "yfinance (unofficial), exchange short interest report", flagged=flagged)


def filing_lines(filings: list[Filing], since: date) -> tuple[list[Line], list[Filing]]:
    """SEC filings dated `since` or later, as lines, newest first. Form 4s are returned
    separately so the caller can read the trades in them."""
    lines: list[Line] = []
    recent = [f for f in filings if f.filed >= since]
    for k in recent_8ks(recent, since):
        items = "; ".join(f"{n} {d}" for n, d, _ in k.items)
        lines.append(Line("SEC filing", f"{k.filing.form}: {items}", f"SEC EDGAR, filed {k.filing.filed}",
                          k.filing.url, flagged=k.flagged))
    form4s = []
    for f in recent:
        base = f.form.removesuffix("/A")
        if f.form in INSIDER_FORMS:
            form4s.append(f)
        elif base in OFFERING_FORMS:
            label = OFFERING_FORMS[base] + (" (amendment)" if f.form.endswith("/A") else "")
            lines.append(Line("SEC filing", f"{f.form}: {label}", f"SEC EDGAR, filed {f.filed}", f.url, flagged=True))
        elif f.form in PERIODIC:
            period = f" for the period ended {f.report_date}" if f.report_date else ""
            lines.append(Line("SEC filing", f"{f.form}{period}", f"SEC EDGAR, filed {f.filed}", f.url, flagged=True))
        elif f.form in HOLDER_FORMS:
            lines.append(Line("SEC filing", f"{f.form}: a 5% holder's filing", f"SEC EDGAR, filed {f.filed}", f.url))
        elif f.form in OTHER_FORMS:
            lines.append(Line("SEC filing", OTHER_FORMS[f.form], f"SEC EDGAR, filed {f.filed}", f.url))
    lines.sort(key=lambda line: line.source, reverse=True)
    return lines, form4s


def insider_lines(trades: list[InsiderTrade], unread: list[Filing]) -> list[Line]:
    lines = []
    for t in sorted(trades, key=lambda t: t.day, reverse=True):
        price = f" at ${t.price:,.2f}" if t.price else ""
        who = t.owner + (f" ({t.role})" if t.role else "")
        lines.append(Line("Insider trade", f"{who}: {t.kind.lower()}, {t.shares:,.0f} shares{price} on {t.day}",
                          f"Form 4, filed {t.filing.filed}", t.filing.url, flagged=t.kind in DISCRETIONARY))
    for f in unread:
        lines.append(Line("Insider trade", f"{f.form} filed (not read)", f"SEC EDGAR, filed {f.filed}", f.url))
    return lines


# ------------------------------------------------------------------ watch reports

_REPORT_NAME = re.compile(r"^(?P<ticker>[A-Z]+)_(?P<day>\d{4}-\d{2}-\d{2})_(?P<slot>[\w-]+)\.md$")
_MARKED = re.compile(r"(\[[^\]]*\]\s*)?\W*SIGNIFICANT\b")
_SECTIONS = ("New findings", "Nothing new", "Skipped", "Not read", "Could not check", "Coming up")


@dataclass(frozen=True)
class WatchReport:
    name: str
    day: date
    slot: str
    summary: str  # the count line at the top
    findings: list[str] = field(default_factory=list)  # entries under "New findings"

    @property
    def marked(self) -> list[str]:
        """Findings marked significant: "[W1] SIGNIFICANT ...", not "Not marked SIGNIFICANT"."""
        return [f for f in self.findings if _MARKED.match(f)]

    @property
    def significant(self) -> bool:
        return bool(self.marked) or bool(re.search(r"\b[1-9]\d* significant", self.summary))


def parse_watch_report(name: str, text: str) -> WatchReport | None:
    m = _REPORT_NAME.match(name)
    if not m:
        return None
    lines = [line.rstrip() for line in text.splitlines()]
    summary = next((line.strip() for line in lines if line.strip() and not line.startswith("```")), "")
    findings, current, inside = [], [], False
    for line in lines:
        stripped = line.strip()
        if any(stripped.startswith(s) for s in _SECTIONS):
            inside = stripped.startswith("New findings")
            continue
        if not inside:
            continue
        if stripped.startswith("- "):
            if current:
                findings.append(" ".join(current))
            current = [stripped[2:]]
        elif stripped and current and not stripped.startswith("```"):
            current.append(stripped)
    if current:
        findings.append(" ".join(current))
    return WatchReport(name, date.fromisoformat(m["day"]), m["slot"], summary, findings)


def watch_reports(folder: Path, since: date) -> list[WatchReport]:
    out = []
    for path in sorted(folder.glob("*.md")) if folder.exists() else []:
        report = parse_watch_report(path.name, path.read_text(encoding="utf-8"))
        if report and report.day >= since:
            out.append(report)
    return out


def watch_lines(reports: list[WatchReport], url_for, folder_url: str = "") -> list[Line]:
    """One line per report with something in it (its count line, plus any significant finding);
    reports with nothing new share one line."""
    lines, quiet = [], []
    for r in sorted(reports, key=lambda r: r.name, reverse=True):
        if not r.significant and re.search(r"\b0 new\b", r.summary):
            quiet.append(r)
            continue
        text = r.summary
        if r.marked:
            text += ". " + " | ".join(_clip(f, 240) for f in r.marked)
        lines.append(Line("Watch report", text, f"watch report {r.day} {r.slot}", url_for(r.name),
                          flagged=r.significant))
    if quiet:
        names = ", ".join(f"{r.day:%m-%d} {r.slot}" for r in quiet)
        lines.append(Line("Watch report", f"{len(quiet)} report{'s' if len(quiet) != 1 else ''} with nothing new",
                          f"watch reports {names}", folder_url))
    return lines


def _clip(text: str, length: int) -> str:
    return text if len(text) <= length else text[: length - 1].rsplit(" ", 1)[0] + "…"


def coming_up(events: list[Catalyst], today: date, days: int = COMING_UP_DAYS) -> list[Line]:
    end = today + timedelta(days=days)
    return [
        Line("Coming up", f"{c.when}: {c.event}", c.source + (" (estimate)" if c.estimate else ""), c.source_url)
        for c in sorted(events, key=lambda c: c.day)
        if today <= c.day <= end
    ]


# ------------------------------------------------------------------ what is new today


def first_shown(keys: list[str], shown: dict[str, str], session: date) -> list[str]:
    """Keys new this session: never shown before, or first shown for this session (a repeated run
    keeps them, and so does a Saturday or holiday rebuild, which has no session of its own).
    Records the new ones in `shown`, and forgets entries older than STATE_DAYS."""
    stamp = session.isoformat()
    new = [k for k in keys if shown.get(k, stamp) == stamp]
    for k in new:
        shown[k] = stamp
    cutoff = (session - timedelta(days=STATE_DAYS)).isoformat()
    for k in [k for k, v in shown.items() if v < cutoff]:
        del shown[k]
    return new


def short_is_new(short: ShortInterest | None, state: dict, session: date) -> bool:
    """A short interest report is new for the first session it is seen (and on reruns of it)."""
    if short is None or short.as_of is None:
        return False
    as_of = short.as_of.isoformat()
    if state.get("short_as_of") != as_of:
        state["short_as_of"], state["short_seen"] = as_of, session.isoformat()
    return state.get("short_seen") == session.isoformat()


@dataclass
class Daily:
    ticker: str
    company: str
    today: date
    move: PriceMove | None = None
    benchmark: Benchmark | None = None
    price_error: str = ""
    missing: date | None = None  # a finished session whose close Yahoo does not give
    routine: list[Line] = field(default_factory=list)  # price and short interest, every day
    changes: list[Line] = field(default_factory=list)  # filings, trades, watch reports new today
    coming: list[Line] = field(default_factory=list)

    @property
    def session(self) -> date:
        """The session the page is about: the last completed one, or without prices the one that
        is missing, or today."""
        return self.move.day if self.move else self.missing or self.today

    @property
    def flagged(self) -> list[Line]:
        return [line for line in self.routine + self.changes if line.flagged]

    @property
    def nothing_changed(self) -> bool:
        return not self.changes and not self.flagged


def needs_push(d: Daily) -> bool:
    """Whether the notice mentions the owner, which is the phone notification: any flag, or prices
    missing (owner, 2026-12-22). A significant watch report alone does not count, because its own
    issue already mentioned the owner."""
    return d.move is None or any(line.group != "Watch report" for line in d.flagged)


def notice_text(d: Daily, page_url: str) -> str:
    """One line for the daily issue comment. The hidden mark says the session has been posted, so
    a notice without prices leaves it out and a later run can still post the session."""
    parts = []
    if d.move:
        mark = " ⚑" if abs(d.move.change_pct) >= THRESHOLDS.price_pct else ""
        b = d.benchmark
        against = f" ({b.ticker} {b.change_pct:+.1f}%)" if b and b.change_pct is not None else ""
        parts.append(f"${d.move.close:,.2f}, {d.move.change_pct:+.1f}%{mark}{against}")
        ratio = d.move.volume_ratio
        if ratio is not None and ratio >= THRESHOLDS.volume_ratio:
            parts.append(f"volume {ratio:.1f}× average ⚑")
        if d.move.new_high:
            parts.append("new 52-week high ⚑")
        if d.move.new_low:
            parts.append("new 52-week low ⚑")
    else:
        parts.append(f"prices unavailable ({d.price_error or 'no data'})")
    if any(line.group == "Short interest" and line.flagged for line in d.routine):
        parts.append("short interest moved ⚑")
    filings = [line for line in d.changes if line.group in ("SEC filing", "Insider trade")]
    if filings:
        flagged = sum(line.flagged for line in filings)
        parts.append(f"{len(filings)} new filing{'s' if len(filings) != 1 else ''}"
                     + (f" ({flagged} flagged ⚑)" if flagged else ""))
    reports = [line for line in d.changes if line.group == "Watch report"]
    if reports:
        significant = sum(line.flagged for line in reports)
        parts.append(f"watch: {significant} significant ⚑" if significant else "watch: nothing significant")
    if d.nothing_changed:
        parts.append("nothing else changed")
    session = f"session {d.move.day}" if d.move else str(d.today)
    mark = f" <!-- daily {d.ticker} {d.session} -->" if d.move else ""
    return f"**{d.ticker} {session}:** " + " · ".join(parts) + f" · [page]({page_url}){mark}"


# ------------------------------------------------------------------ the flag log and notes
#
# research/<T>/<T>_flags.csv keeps every flagged line, one row each, dated by session, with a
# `note` column for the owner's commentary. Notes arrive as the owner's replies on the daily
# issue (notes_from_comments), by hand on GitHub, or from a Claude session. They are the owner's
# view, not sourced facts, unless they cite a source.

FLAG_COLUMNS = ["date", "group", "what", "source", "url", "note"]
NOTE_GROUP = "Note"  # a row that only carries a note, for a session with no flags
BOT = "github-actions[bot]"  # the author of the notices
NOTICE_MARK = re.compile(r"<!-- daily (?P<ticker>[A-Z]+) (?P<day>\d{4}-\d{2}-\d{2}) -->")
NOTE_PREFIX_TICKER = re.compile(r"([A-Z]{1,5}):\s*")
NOTE_PREFIX_DAY = re.compile(r"(\d{4}-\d{2}-\d{2}):\s*")


def load_flags(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return [{k: row.get(k) or "" for k in FLAG_COLUMNS} for row in csv.DictReader(f)]


def save_flags(path: Path, rows: list[dict]) -> None:
    rows = sorted(rows, key=lambda r: r["date"])  # stable: a day's rows keep their order
    with open(path, "w", newline="", encoding="utf-8") as f:
        # \n on every system: GitHub (Linux) and this repo's Windows copies must agree
        writer = csv.DictWriter(f, fieldnames=FLAG_COLUMNS, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def log_flags(rows: list[dict], d: Daily) -> int:
    """Append the session's flagged lines that the log doesn't have yet. A failed price fetch
    is flagged on the page but isn't an event, so it stays out."""
    day = d.session.isoformat()
    have = {(r["date"], r["group"], r["url"] or r["what"]) for r in rows}
    added = 0
    for line in d.flagged:
        if line.group == "Price" and d.move is None:
            continue
        key = (day, line.group, line.url or line.text)
        if key in have:
            continue
        rows.append({"date": day, "group": line.group, "what": line.text, "source": line.source,
                     "url": line.url, "note": ""})
        have.add(key)
        added += 1
    return added


def add_note(rows: list[dict], day: str, text: str, url: str = "") -> None:
    """A note for a session: on its first row, after any note already there, or on a row of
    its own when the session had no flags."""
    for row in rows:
        if row["date"] == day:
            if text not in row["note"]:
                row["note"] = f"{row['note']} | {text}" if row["note"] else text
            return
    rows.append({"date": day, "group": NOTE_GROUP, "what": "", "source": "owner's note", "url": url, "note": text})


@dataclass(frozen=True)
class Note:
    ticker: str
    day: str
    text: str
    url: str
    id: int


def posted_sessions(comments: list[dict], bot: str = BOT) -> set[tuple[str, str]]:
    """(ticker, day) of every session that already has a notice on the daily issue. Only the bot's
    comments count, since anyone can comment on a public repo."""
    return {mark for c in comments if (c.get("user") or {}).get("login") == bot
            for mark in NOTICE_MARK.findall(c.get("body") or "")}


def notes_from_comments(comments: list[dict], owner: str, bot: str = BOT) -> list[Note]:
    """The owner's replies on the daily issue (GitHub API comment objects). A reply is a note on
    the sessions of the notice before it, read from that notice's hidden marks. "HYPR: ..." picks
    one ticker, and "2026-11-20: ..." an earlier session. Quoted lines are dropped. Only the
    owner's comments count, since anyone can comment on a public repo."""
    sessions: dict[str, str] = {}
    notes = []
    for c in sorted(comments, key=lambda c: c.get("created_at", "")):
        login = (c.get("user") or {}).get("login", "")
        body = c.get("body") or ""
        if login == bot:
            marks = NOTICE_MARK.findall(body)
            if marks:
                sessions = dict(marks)
            continue
        if login.lower() != owner.lower() or not sessions:
            continue
        text = " ".join(" ".join(x for x in body.splitlines() if not x.lstrip().startswith(">")).split())
        tickers = list(sessions)
        if (m := NOTE_PREFIX_TICKER.match(text)) and m[1] in sessions:
            tickers, text = [m[1]], text[m.end():]
        day = None
        if m := NOTE_PREFIX_DAY.match(text):
            try:
                day = date.fromisoformat(m[1]).isoformat()
                text = text[m.end():]
            except ValueError:
                pass
        if text:
            notes += [Note(t, day or sessions[t], text, c.get("html_url", ""), int(c.get("id", 0))) for t in tickers]
    return notes


@dataclass(frozen=True)
class FlagDay:
    day: str
    flags: list[dict]
    notes: list[str]


def flag_days(rows: list[dict], before: date, count: int = 10) -> list[FlagDay]:
    """The latest `count` sessions before `before` with a flag or a note, newest first."""
    days: dict[str, FlagDay] = {}
    for row in rows:
        if row["date"] >= before.isoformat():
            continue
        fd = days.setdefault(row["date"], FlagDay(row["date"], [], []))
        if row["group"] != NOTE_GROUP:
            fd.flags.append(row)
        for note in filter(None, (n.strip() for n in row["note"].split(" | "))):
            if note not in fd.notes:
                fd.notes.append(note)
    return [days[k] for k in sorted(days, reverse=True)[:count]]
