"""The daily page: what changed today, then where each watch item stands (the owner's status
page, research/<TICKER>/<TICKER>_status.md, shown as written). Phone first."""
from __future__ import annotations

import re
from datetime import datetime

import markdown

from src.daily import THRESHOLDS, Daily, FlagDay, Line
from src.html_kit import DISCLAIMER, e, link, page


def status_html(text: str, repo: str, ticker: str) -> str:
    """The status page as HTML. Its own title is dropped (the page has a masthead), headings
    move down a level, relative links point at the file on GitHub, and table cells carry their
    column name so a phone can show each row as a card."""
    text = re.sub(r"\A\s*# .*\n", "", text)
    html = markdown.markdown(text, extensions=["tables"], output_format="html")
    html = re.sub(r"<(/?)h([1-5])\b", lambda m: f"<{m[1]}h{int(m[2]) + 1}", html)
    base = f"https://github.com/{repo}/blob/main/research/{ticker}/"
    html = re.sub(r'href="(?![a-z][a-z0-9+.-]*:|#|/)([^"]+)"', lambda m: f'href="{base}{m[1]}"', html)
    return _label_cells(html)


def _label_cells(html: str) -> str:
    def one_table(m: re.Match) -> str:
        table = m[0]
        labels = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", table, re.S)]
        if not labels:
            return table

        def one_row(row: re.Match) -> str:
            count = iter(range(10_000))
            return re.sub(r"<td(\s[^>]*)?>",
                          lambda td: (f'<td{td[1] or ""} data-label="{e(labels[i])}">' if (i := next(count)) < len(labels)
                                      else td[0]), row[0])

        return re.sub(r"<tr>.*?</tr>", one_row, table, flags=re.S)

    html = re.sub(r"<table>.*?</table>", one_table, html, flags=re.S)
    return html.replace("<table>", '<div class="table-wrap"><table class="cards">').replace("</table>", "</table></div>")


def _line(line: Line, show_group: bool = True) -> str:
    text = e(line.text)
    if line.url:
        text = f'<a href="{e(line.url)}">{text}</a>'
    mark = '<span class="flag" aria-label="flagged">⚑ </span>' if line.flagged else ""
    group = f'<span class="group">{e(line.group)}</span>' if show_group else ""
    return (f'<li class="{"flagged" if line.flagged else ""}">{group}'
            f'<span class="line">{mark}{text}</span><span class="src">{e(line.source)}</span></li>')


def _headline(d: Daily) -> str:
    if d.nothing_changed:
        return "Nothing changed today"
    flagged, new = len(d.flagged), len(d.changes)
    parts = []
    if flagged:
        parts.append(f"{flagged} flagged")
    if new:
        parts.append(f"{new} new item{'s' if new != 1 else ''}")
    return ", ".join(parts)


_URL = re.compile(r"https?://[^\s<>\"']+[^\s<>\"'.,;:)]")


def note_html(text: str) -> str:
    """A note, escaped, with each address turned into a short link named by its site."""
    out, last = [], 0
    for m in _URL.finditer(text):
        site = re.sub(r"^(www\.)", "", m[0].split("/")[2])
        out += [e(text[last:m.start()]), f'<a href="{e(m[0])}">{e(site)}</a>']
        last = m.end()
    return "".join(out) + e(text[last:])


def flag_log_html(days: list[FlagDay], log_url: str) -> str:
    """Earlier sessions with a flag or a note, newest first, each with its notes."""
    if not days:
        return ""
    items = []
    for fd in days:
        flags = "".join(
            f'<li><span class="group">{e(r["group"])}</span><span class="line">'
            + (f'<a href="{e(r["url"])}">{e(r["what"])}</a>' if r["url"] else e(r["what"]))
            + f'</span><span class="src">{e(r["source"])}</span></li>'
            for r in fd.flags)
        notes = "".join(f'<p class="note"><span class="label">Note</span> {note_html(n)}</p>' for n in fd.notes)
        if not notes:
            notes = '<p class="note empty">No note yet</p>'
        items.append(f'<li><p class="day">{e(fd.day)}</p>'
                     + (f'<ul class="changes">{flags}</ul>' if flags else "") + f"{notes}</li>")
    return ('<section class="block"><p class="eyebrow">Earlier flags</p>'
            + ("<h2>The latest flagged session</h2>" if len(days) == 1 else f"<h2>The last {len(days)} flagged sessions</h2>")
            +
            '<p class="small">Every flagged line is kept in '
            f'<a href="{e(log_url)}">the flag log</a>. A note is your commentary: reply on the daily '
            "issue and the next run adds it to that session (start with a date, such as "
            "\"2026-11-20: \", for an earlier one), or edit the log. Notes are opinion, not sourced "
            "facts, unless they cite a source.</p>"
            f'<ol class="flaglog">{"".join(items)}</ol></section>')


def ticker_block(d: Daily, status: str, status_note: str, links: list[tuple[str, str]],
                 flag_log: str = "") -> str:
    move = d.move
    if move:
        price = (f'<p class="quote"><span class="close">${move.close:,.2f}</span> '
                 f'<span class="move{" flagged" if abs(move.change_pct) >= THRESHOLDS.price_pct else ""}">{move.change_pct:+.1f}%</span> '
                 f'<span class="src">close of {move.day}, yfinance</span></p>')
    else:
        price = f'<p class="quote"><span class="src">Prices unavailable: {e(d.price_error or "no data")}</span></p>'
    lines = d.routine + d.changes
    ordered = [x for x in lines if x.flagged] + [x for x in lines if not x.flagged]
    parts = [
        f'<header class="masthead" id="{e(d.ticker)}"><div><h1 class="wordmark">{e(d.ticker)}</h1>'
        + (f'<p class="company">{e(d.company)}</p>' if d.company else "")
        + f"</div>{price}</header>",
        '<section class="block"><p class="eyebrow">What changed today</p>'
        f"<h2>{e(_headline(d))}</h2>"
        '<p class="small">Price and short interest every day; filings, insider trades and watch reports '
        "when new since the last session. ⚑ marks a move past the thresholds (price ±5% on the day, volume "
        "2× its 50-day average, short interest ±10%, a new 52-week high or low) or a filing worth reading.</p>"
        f'<ul class="changes">{"".join(_line(x) for x in ordered)}</ul></section>',
    ]
    if flag_log:
        parts.append(flag_log)
    if d.coming:
        parts.append('<section class="block"><p class="eyebrow">Coming up</p><h2>The next two weeks</h2>'
                     f'<ul class="changes">{"".join(_line(x, show_group=False) for x in d.coming)}</ul></section>')
    parts.append(f'<section class="block status"><p class="eyebrow">Where things stand</p>'
                 f'<p class="small">{status_note}</p>{status}</section>')
    parts.append('<nav class="links" aria-label="More">' + " · ".join(link(u, t) for t, u in links) + "</nav>")
    return "".join(parts)


def render_daily(blocks: list[str], built: datetime) -> str:
    footer = (f"<footer><p>Built {built:%Y-%m-%d %H:%M} Pacific from SEC EDGAR, yfinance prices and the "
              f"watch reports. {DISCLAIMER}</p></footer>")
    return page("Daily watch", "".join(blocks) + footer)
