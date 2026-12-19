BFLY: 0 significant, 0 new, 7 nothing new, 9 skipped (2 holder filings, 7 routine docket entries)

BFLY watch report, 2026-12-19 (weekend)
Baselines read from BFLY_watch.md as of 2026-11-18 (some items updated to 2026-12-01 and 2026-12-10)

Nothing new
- W1 to W6: checked, nothing newer than the baselines in this run's waiting items
- W3 lawsuit: the Disney v. Midjourney entries this week (2026-12-14 to 2026-12-17) were all routine
  briefing and sealing, with no order, ruling, settlement, trial or hearing date:
  - 4 applications for leave to file under seal (#315, #316, #319 and one unnumbered, 2026-12-14 and
    2026-12-17)
  - 2 sealed declarations in support (#318, 2026-12-15; #320, 2026-12-17)
  - 1 reply in support of a pending motion (#321, 2026-12-17). Which motion is not in the entry
    title; the studios' v8 source-code motion (#274) and Midjourney's motion for review of Dkt. 255
    are the open ones in the baseline. A reply is the last brief before a ruling, so a decision on
    one of them may follow.
  Source: [CourtListener docket](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc),
  entry titles from its API.
  The week's two court-issued entries, #317 (Order, 2026-12-16) and #322 (minutes of the informal
  discovery videoconference, 2026-12-18), came through the rulings feed in weekday runs and are not
  repeated here.
- W7: not due. The rule is the first weekend of the month or when it is among the waiting items, and
  neither applies. For the record, the state file holds +0.779 over the 60 trading days from
  2026-09-25 to 2026-12-18 (computed by the free check from yfinance), against +0.71 for 2026-09-11
  to 2026-12-04 in the baseline: still high.

Skipped (not relevant to the thesis, judged from the title)
- Rothberg Sells Butterfly Network Shares Dec 16-18, kalkine.com (2026-12-19)
- Rothberg Files Schedule 13D Amendment 13 for Butterfly Network, kalkine.com (2026-12-19)

  Both are an insider's sales and his amended holder filing. Rule 5 says Form 4s and 13D/G filings
  are already covered by the repo's code (the daily page and `scripts/report.py` read them from
  EDGAR), so they were not opened. They follow a headline of 2026-12-04, "Rothberg Plans Sale of
  253,447 Butterfly Network Shares" (kalkine.com, unverified). Amounts and the stake after the sales are on the daily page or
  [BFLY's EDGAR filings](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001804176&type=&dateb=&owner=include&count=40).

Could not check
- none. The feeds file has no `[[weekend_only]]` checks, and the state file lists no failing sources.
- Reminder from the baseline: the Midjourney Medical blog (W3) is never checked automatically
  (Cloudflare refuses automated reads); it is the owner's to check by hand.

Coming up in the next 30 days (from the calendar)
- January 2027, day not yet known: Disney v. Midjourney hearing on Midjourney's motion for review of
  the magistrate judge's order, Dkt. 255 (#281). W3.
- Q1 2027 (stated "next quarter" on 2026-12-01, no date): fourth-generation Core product launch. It
  may fall inside or after this window.
