BFLY: 1 significant (W7 correlation stays high, +0.71), 3 new (W3 hearing dates moved, W3 new sealed motion and oppositions, W5 Gestala $45M headline unconfirmed), 9 nothing new, 1 skipped

BFLY watch report, 2026-12-05
Baselines read from BFLY_watch.md as of 2026-11-18 (W3 docket updated 2026-11-26, W7 2026-11-20)

New findings
- [W7] SIGNIFICANT ("staying high") The 60-day correlation of daily returns, BFLY against ARKK,
  is +0.707 for 2026-09-11 to 2026-12-04. That is up from the baseline's +0.62 for 2026-08-27 to
  2026-11-19. Source: computed by the free check from yfinance, stored in
  `research/BFLY/watch/BFLY_watch_state.json` (not recomputed here).
  Thesis: neutral for the thesis itself. It says BFLY still trades mostly on AI and growth
  sentiment rather than its own news, so W4 (sector funding) and W6 (AI capex) deserve more weight.
  It is a continuation, not a change of regime.
  Suggested new baseline: +0.71 over the 60 trading days 2026-09-11 to 2026-12-04 (yfinance,
  2026-12-05).

- [W3] Disney v. Midjourney: two dates moved. Neither is a ruling on the merits.
  - #281 (2026-11-25): Judge Kronstadt, on the court's own motion, moved the hearing on
    Midjourney's motion for review of the magistrate judge's order (Dkt. 255) from 2026-12-28,
    a day the court is not in session, to a January date. The entry's title is cut off at "Ja...",
    so the exact day is not known.
  - #289 (2026-12-01): Magistrate Judge Richlin moved the informal discovery conference from
    2026-12-03 to Wednesday 2026-12-09, 9:30 am, by Zoom.

  Source: [CourtListener, Disney docket #281](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc#entry-281),
  [#289](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc#entry-289)
  (entry titles from the CourtListener API).
  Thesis: neutral. These are scheduling changes in the discovery fight. Nothing here touches
  Midjourney's ability to pay its fixed fees.
  Suggested new baseline: "Motion for review of the magistrate's order (Dkt. 255) to be heard in
  January 2027, exact date not yet known (#281, 2026-11-25). Informal discovery conference
  2026-12-09 (#289)." As of 2026-12-05.

- [W3] Disney v. Midjourney: a new motion and two oppositions, contents not public.
  - #287 (2026-11-30): a sealed motion.
  - #288 (2026-11-30): an entry labelled only "Review". It may be a new motion for review of a
    magistrate's order, but its label alone doesn't say.
  - #296 (2026-12-03) and #300 (2026-12-04): oppositions to a motion, each with sealed supporting
    declarations (#294, #299). Which motion they oppose is not in the titles; #274 (the studios'
    motion to compel on the v8 source code) and the Dkt. 255 review motion are the likely ones.

  Source: [CourtListener, Disney docket](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc#entry-300)
  (entry titles from the CourtListener API).
  Thesis: neutral. The discovery dispute over Midjourney's source code is still active, but
  nothing has been decided.
  Suggested new baseline: add "sealed motion #287 and entry #288 'Review' (2026-11-30);
  oppositions #296 (2026-12-03) and #300 (2026-12-04), targets not public." As of 2026-12-05.

- [W5] Gestala (China, ultrasound brain interface): a Dealroom headline, "China's Gestala raises
  $45M for ultrasound brain interface", dated 2026-12-04 by the feed. **I could not confirm it.**
  The Google News link returned no article. Dealroom's
  [company page](https://dealroom.co/companies/gestala/) shows the headline without a date, and its
  funding table still ends at July 2026: $58M in July 2026 and $21M in March 2026 (unverified).
  Earlier coverage put the total at about $84M (RMB 570M) across those two rounds
  ([TechNode / PR Newswire, 2026-08-26](https://technode.global/prnasia/chinas-bci-race-accelerates-gestala-raises-us84-million-in-six-months/);
  unverified). No source found for a $45M round, so this may be a new round or a relabelled
  older one.
  Thesis: neutral for now. If confirmed, it shows brain-interface money still flowing, which
  supports W2/W4. But the money goes to a Chinese ultrasound BCI that the baseline judges unlikely
  to buy from a US supplier. If a new $45M round is confirmed, it would meet W5's "large round at
  a peer".
  Suggested new baseline: "Gestala: $21M (Mar 2026) and $58M (Jul 2026) per Dealroom; about
  $84M total per its 2026-08-26 release; a $45M headline (2026-12-04) is unconfirmed." As of
  2026-12-05 (all unverified).

Nothing new
- W3, Disney v. Midjourney: 9 routine entries: the transcript of the 2026-11-23 proceedings and
  its filing notices (#284, #285, unnumbered), a transcript order form (#286), sealing requests
  (#291, #292, #293, #298), and proofs of service (#297, #301). The transcript confirms that a
  hearing took place on 2026-11-23, as the baseline assumed.
- W3, motion #139 (judgment on the pleadings): no waiting item carries a ruling, so the
  baseline's open question about #282 still stands.
- W3, text-only scheduling notices (Disney 2026-12-01 and 2026-12-03; EVOX 2026-12-04): there is
  no public text beyond the label, so nothing is known to have changed.
- W1, W2, W4, W6: nothing newer than the baseline among the waiting items.

Skipped (not relevant to the thesis, judged from the title)
- "Did Butterfly Network's 100% Run Pass You By? What The Bulls Got Right", finance.yahoo.com
  (a recap of the share-price run; prices are covered by the repo's code, and the title names no
  company news)

Could not check
- W3, "News: Midjourney medical": the Google News feed returned HTTP 429 (rate limited) on
  2026-12-05, its first failure (count 1). No source has 3 or more repeated failures.
- W3, the Midjourney Medical blog: Cloudflare refuses automated reads (see the baseline). The
  owner checks it by hand.
- W3, the text of #281 (the full January date), #282, #287, #288, #296 and #300: it is on PACER,
  and the CourtListener API gives only the titles.
- W5, Gestala's $45M: the article didn't load (see above).
- No `[[weekend_only]]` checks are defined in BFLY_feeds.toml.

Coming up in the next 30 days (from the calendar or news; weekend runs)
- 2026-12-09, 9:30 am: informal discovery conference in Disney v. Midjourney, by Zoom (W3, #289).
- January 2027 (exact day unknown, possibly after 2027-01-04): hearing on the motion for review
  of the magistrate judge's order (Dkt. 255) in Disney v. Midjourney (W3, #281).
- Nothing from the watchlist's calendar falls in the window. Big tech Q4 results come in late
  January and early February 2027, and BFLY's Q4 results in about late February 2027.
