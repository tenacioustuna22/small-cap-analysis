BFLY: 0 significant, 3 new (W3 court scheduling and briefing, no rulings), 1 nothing new line, 9 skipped (routine docket entries)

BFLY watch report, 2026-12-12 (weekend)
Baselines read from BFLY_watch.md as of 2026-11-18 (W3 docket recorded to 2026-12-04, updated 2026-12-10)

All findings below come from the court's own entry descriptions, read through the CourtListener
API by the free check. The docket pages and documents were not opened (CourtListener refuses
automated page reads, and most documents are sealed or on PACER only).

New findings
- [W3] EVOX v. Midjourney: the court held a hearing on a motion to dismiss. Entry #39 is labelled
  "Dismiss Case AND Motion Hearing", 2026-12-10, most likely the hearing's minutes. Two transcript
  order forms followed the same day (#40, #41), and the transcript was filed on 2026-12-11 (#42,
  plus a notice of filing). So the hearing took place. The label doesn't say whether the judge
  ruled or took the motion under submission, or who filed it (the defendant, Midjourney, most
  likely). The motion's filing date isn't in the baseline either. The unnumbered text-only
  scheduling notice of 2026-12-04, already logged, probably set this hearing.
  Source: [EVOX docket #39](https://www.courtlistener.com/docket/73698332/evox-productions-llc-v-midjourney-inc/?order_by=desc#entry-39)
  and [#42](https://www.courtlistener.com/docket/73698332/evox-productions-llc-v-midjourney-inc/?order_by=desc#entry-42)
  Thesis: neutral for now. EVOX is a separate, smaller suit from the Disney case. Dismissing it would
  remove one legal risk to Midjourney, which can only pay BFLY's fixed fees if it stays solvent.
  Denying the motion would keep that risk. Until the outcome is public, nothing about that risk has
  changed.
  Suggested new baseline: "EVOX v. Midjourney: hearing on a motion to dismiss held 2026-12-10
  (#39); transcript filed 2026-12-11 (#42); outcome not public as of 2026-12-12."

- [W3] Disney v. Midjourney: the informal discovery conference was moved from 2026-12-09 to
  **2026-12-15, 9:30 am, by Zoom**. The parties had to file a joint status update by 2026-12-11.
  This is Magistrate Judge A. Joel Richlin's text-only scheduling notice (#295), entered
  2026-12-03. The baseline's 2026-12-09 date (#289) is therefore out of date.
  Source: [Disney docket #295](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc#entry-295)
  Thesis: neutral. This is scheduling in the source-code discovery dispute, with no ruling.
  Suggested new baseline: "Informal discovery conference continued to 2026-12-15, 9:30 am, Zoom
  (#295, 2026-12-03)."

- [W3] Disney v. Midjourney: briefing goes on in a pending motion. Entries:
  - a sealed opposition (#309, 2026-12-10)
  - a "Reply (Motion related)" (#314, 2026-12-11), with an application to seal (#311) and a
    sealed supporting declaration (#312).

  The entries don't say which motion either one concerns. Likely candidates are the studios' v8
  source-code motion to compel (#274) and Midjourney's motion for review of the Dkt. 255 order. A
  reply usually completes a motion's briefing, so a ruling on one of them may follow.
  Source: [Disney docket #314](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc#entry-314),
  [#309](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc#entry-309)
  Thesis: neutral. These are procedural filings, with no ruling, injunction, settlement or damages
  figure.
  Suggested new baseline: "Sealed opposition #309 (2026-12-10) and a reply #314 (2026-12-11) in an
  unidentified pending motion; no ruling as of 2026-12-12."

Nothing new
- W1, W2, W4, W5, W6: no waiting items this week, so nothing newer than the baseline. The
  weekday runs reported their items as they came.
- W7: not due. It is reported monthly, on the first Saturday of the month (it was reported
  2026-12-05), or when it is among the waiting items, and this week it is neither. The free check
  stored +0.69 for the 60 days from 2026-09-18 to 2026-12-11
  (`research/BFLY/watch/BFLY_watch_state.json`), against the baseline's +0.71 (to 2026-12-04).
  That is about the same, so it doesn't meet W7's "falling toward 0.2-0.3" test.

Skipped (not relevant to the thesis, judged from the title)
- 9 routine docket filings:
  - Disney: a sealed document (#310), the sealing application (#311), the sealed declaration
    (#312) and a proof of service (#313), all 2026-12-10/11. #311 and #312 support the reply in the
    third finding.
  - EVOX: a notice of appearance or withdrawal of counsel (#38, 2026-12-09), two transcript order
    forms (#40, #41), the transcript (#42) and the notice of filing it (unnumbered), all
    2026-12-10/11. #40 to #42 and the notice only confirm the hearing in the first finding.

Could not check
- W2: Google News search for "Mendaera" failed (HTTP 429, rate limited; its first failure, since
  2026-12-12). It isn't a repeated failure (count 1, below the 3 that calls for a check by hand),
  so it wasn't checked by hand. The next run retries it, and the separate "Mendaera press releases"
  page source reported no failure.
- W3: the outcome of the EVOX motion-to-dismiss hearing and the text of the Disney filings. The
  entries are sealed or on PACER only, and no news report was among the waiting items.
- No `[[weekend_only]]` checks are defined in `BFLY_feeds.toml`. The Midjourney Medical blog stays
  with the owner's check by hand (Cloudflare refuses automated reads).

Coming up in the next 30 days (from the calendar or news; weekend runs)
- 2026-12-15, 9:30 am: Disney v. Midjourney informal discovery conference, by Zoom (#295). W3.
- January 2027 (day not yet known; it may fall inside this window): Disney v. Midjourney hearing on
  Midjourney's motion for review of the magistrate judge's order, Dkt. 255 (#281). W3.
- Q1 2027 (stated "next quarter", 2026-12-01): the fourth-generation Core product launch, possibly
  after this window.
- Any time: a ruling on the EVOX motion to dismiss, or on the pending Disney motion (#314 reply
  filed).
