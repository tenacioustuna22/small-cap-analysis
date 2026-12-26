BFLY: 0 significant, 0 new, 7 nothing new, 7 skipped (routine docket entries)

BFLY watch report, 2026-12-26 (weekend)
Baselines read from BFLY_watch.md as of 2026-11-18 (some items updated to 2026-12-22)

Nothing new
- W1, W2, W4, W5, W6: checked, nothing newer than the baselines in this run's waiting items.
- W2, hand checks of the two failing sources (below): nothing newer than the baseline.
  - Aleph Neuro Form D: the EDGAR full-text search the free check runs, opened by hand on
    2026-12-26, returned zero Form D hits for "Aleph Neuro" from 2026-11-18 to 2026-12-26
    ([EDGAR full-text search](https://efts.sec.gov/LATEST/search-index?q=%22Aleph+Neuro%22&forms=D&dateRange=custom&startdt=2026-11-18&enddt=2026-12-26)).
    A web search for "Aleph Neuro" funding found only other companies named Aleph. The baseline
    (no funding disclosed, as of 2026-11-20) stands.
  - Mendaera news: a web search on 2026-12-26 found nothing newer than the $73M Series B of
    2024-09-26 already in the baseline
    ([Business Wire release](https://www.businesswire.com/news/home/20240926902349/en)).
- W3 lawsuit: the Disney v. Midjourney entries from 2026-12-21 to 2026-12-23 were all routine. No
  order, ruling, settlement, trial date, hearing date or dismissal:
  - 1 sealed declaration (#323, 2026-12-21) supporting the application (#319) to seal Midjourney's
    reply in support of its motion for review "re Dkt. 240". So a reply on a motion for review of
    Dkt. 240 is now filed. A reply usually closes the briefing, so a ruling may follow (it would
    meet W3's "any ruling" test). The baseline names the open motion for review as concerning
    Dkt. 255, with a hearing on 2027-01-25 (#281). The entry titles don't say whether these are
    the same motion or two motions.
  - 1 application for leave to file under seal (#328, 2026-12-23)
  - 1 proof of service (#324, 2026-12-21)
  - 2 transcript order forms (#325, 2026-12-21; #329, 2026-12-23)
  - 1 transcript (#326) and its notice of filing (unnumbered), both 2026-12-23. The entry titles
    don't say which hearing or conference the transcript covers, and its text is not on CourtListener.

  Source: the [CourtListener docket](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc),
  entry titles from its API.
  Still open from the baseline: no ruling on #139 (judgment on the pleadings, under submission
  since 2026-11-23), and no order on the proposed schedule change (Dkt. 317). No EVOX entries came
  in this week.
- W7: not due, because this is not the first weekend of the month and it is not among the waiting
  items. For the record, the state file holds **+0.761** over the 60 trading days from 2026-10-01
  to 2026-12-24 (computed by the free check from yfinance,
  `research/BFLY/watch/BFLY_watch_state.json`). The latest baseline is +0.78 for 2026-09-25 to
  2026-12-18, so the correlation is still high and nowhere near 0.2-0.3.

Skipped (not relevant to the thesis, judged from the title)
- none beyond the 7 routine docket entries listed under W3 above.

Could not check
- The free check: "EDGAR: Form D naming a partner" failed 4 runs in a row for Aleph Neuro (SEC
  HTTP 500, since 2026-12-25), and "News: Mendaera" failed once (HTTP 429). I checked both by hand
  (see "Nothing new"). If the SEC errors go on, the free check stays blind to new Form Ds for that
  partner until they stop.
- The feeds file has no `[[weekend_only]]` checks.
- From the baseline: the Midjourney Medical blog (W3) is never checked automatically, because
  Cloudflare refuses automated reads. The owner checks it by hand.

Coming up in the next 30 days (from the calendar)
- 2027-01-13, 1:30 pm PT: BFLY presents at the J.P. Morgan Healthcare Conference (webcast;
  [release, 2026-12-16](https://ir.butterflynetwork.com/News/press-releases/news-details/2026/Butterfly-Network-to-Present-at-the-45th-Annual-J-P--Morgan-Healthcare-Conference/default.aspx)). W1.
- 2027-01-25: Disney v. Midjourney hearing on Midjourney's second motion for review of a discovery
  order (Dkt. 317, p. 4). W3.
- Late January 2027: big tech Q4 results and capex guidance. W6.
- Q1 2027 (stated "next quarter" on 2026-12-01, no date yet): fourth-generation Core product
  launch. It may fall inside or after this window.
