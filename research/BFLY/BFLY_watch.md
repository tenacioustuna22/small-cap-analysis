# BFLY watchlist: what could move the price

**For the checker.** Check the items below for information newer than each baseline, and report
in the format at the bottom. Baselines are as of **2026-11-18** unless the item says otherwise.

**How the checking is automated:**

- **The free check:** twice a day, `scripts/watch_check.py` reads the news feeds and EDGAR queries
  in `research/BFLY/watch/BFLY_feeds.toml`. It logs anything new in
  `research/BFLY/watch/BFLY_seen.csv` and uses no Claude.
- **Claude's report:** when the free check finds something, Claude follows
  `research/watch_agent_prompt.md`, judges the items against this file, and writes a report in
  `research/BFLY/watch/reports/`. The report is posted to a GitHub issue labelled `watch`.
- **Fast lane:** on weekdays, every 15 minutes around market hours, the free check also looks at
  Butterfly's press releases and its 8-Ks only, so a deal announcement is reported within about
  half an hour.
- **Saturdays:** Claude also covers the week's routine court docket entries, and W7. Court rulings
  are sent the same day.
- **The workflow** is `.github/workflows/watch-check.yml`.

- **This file:**
  <https://raw.githubusercontent.com/tenacioustuna22/small-cap-analysis/main/research/BFLY/BFLY_watch.md>
- **Background, if needed:** the summary
  <https://raw.githubusercontent.com/tenacioustuna22/small-cap-analysis/main/research/BFLY/BFLY.md>.
  The full notes are `research/BFLY/BFLY_detail.md` in the same repo.

## Rules

1. **Every figure needs a source link and a date.** Never state a number from memory. If a source
   is secondary (news, aggregator), label it **(unverified)**.
2. **Only report what is newer than the baseline.** If a finding repeats the baseline, leave it
   out. If it conflicts with the baseline, report the conflict and both sources. Rows in
   `research/BFLY/watch/BFLY_seen.csv` marked `reported`, `baselined` or `dismissed` have already been
   reported; don't report them again.
3. **If you could not check an item,** say so and why (page wouldn't load, no access). Don't skip
   it silently.
4. **No buy or sell advice.** Say which part of the thesis a finding supports or weakens, and why.
5. **Some things are already covered by code in the repo,** so don't spend time on them:
   - stock prices and short interest
   - Yahoo analyst consensus
   - BFLY's SEC 8-K items, Form 4 insider trades and 13D/G holder filings
   - earnings dates.

   Exception: the free check flags BFLY 8-K items 1.01, 7.01 and 8.01, because a new Embedded
   deal can appear there first. When one is flagged, read it for W1.

## The thesis in three lines

1. Butterfly's Core business (handheld ultrasound, about $85M a year, about 6% growth) is worth
   roughly $1.22 a share. About four-fifths of the price is a bet on **Embedded**, the program that
   licenses its ultrasound chip to other companies.
2. The companies signing Embedded deals are AI and brain-interface firms. The chip turns
   ultrasound into raw data for software, so **new, large deals depend on AI and neurotech money**.
3. Value depends on how many large deals are signed, whether partners' products ship (so the
   revenue share and royalties start), and AI sentiment, which also sets what BFLY pays for new
   cash through its $150M stock sale program (ATM).

## Items, most important first

### W1. New Embedded deals and partner news from Butterfly

- **Tests:** deal flow, the core of the thesis.
- **How often:** weekly.
- **Where:**
  - [Butterfly press releases](https://ir.butterflynetwork.com/News/press-releases/default.aspx).
    The list loads dynamically; if it fails, search Business Wire for "Butterfly Network".
  - [BFLY filings on EDGAR](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001804176&type=8-K&dateb=&owner=include&count=40),
    for exhibits attached to a deal announcement.
  - Partner announcements (see W2).
- **Baseline:**
  - **Named partners:** Midjourney (Nov 2025), Forest Neurotech (Oct 2023), Mendaera (Dec 2023),
    Sonic Incytes, Aleph Neuro, Merge Labs (release 2026-09-01), Bridge Neurotech (announced 2026-10-06; signed by 2026-09-30, as it earned Q3 revenue),
    and one brain-interface partner still in stealth.
  - **Source for the 2026-12-01 baselines below:** the [Investing.com write-up, 2026-12-01](https://www.investing.com/news/transcripts/butterfly-network-at-evercore-healthconx-platform-shift-gains-speed-93CH-5059898) of the Evercore Healthcare
    Conference fireside chat (CEO Joe DeVivo, CFO John Doherty), unverified. It replaced the
    owner's notes from the live call on 2026-12-10, at the owner's request.
  - **Partner count (2026-12-01):** "12 signed partnerships", 6 public and 6 in stealth. Earlier:
    11 in the Q2 2026 release. The Q3 2026 release said three brain-interface partners were added,
    but gave no total.
  - **Seven partners are named publicly, though the company says six.** Merge Labs spun out of Forest
    Neurotech ([TechCrunch, 2026-01-15](https://www.techcrunch.com/2026/01/15/openai-invests-in-sam-altmans-brain-computer-interface-startup-merge-labs/)),
    so the two may be counted as one. The write-up names Mendaera, Sonic Incytes, Merge Labs,
    Midjourney and "multiple" brain-interface companies, which doesn't settle it. Report any
    statement that does.
  - **Exclusivity tiers (2026-12-01):**
    - Tier 1, investigational: partners buy software and hardware for research, with no IP
      protection. "Most" partners.
    - Tier 2, development: freedom to operate, and the partner can build its own IP on Butterfly's
      platform. "About two" partners (Merge's one-way exclusivity fits here; our reading).
    - Tier 3, commercial: exclusivity and supply-chain protection. One partner, Midjourney.
  - **Outside healthcare:** the first non-healthcare deal is "close to signing" (2026-12-01). No
    market or partner named. A Morgan Stanley conference summary (2026-09-15) mentioned material
    stress sensing.
  - **Sales:** moved "from mostly inbound interest to proactive outreach"; a dedicated Embedded team,
    senior B2B hires and weekly pipeline calls (2026-12-01).
  - **2027 Embedded:** the CFO said to use the 2026 year-end exit rate as the 2027 base, with growth
    on top (no figure). Embedded is expected to exit 2026 at about $11M a quarter. Initial 2026
    guidance was $7-8M a quarter, ±$2M with milestones. Some lumpiness remains while partners move
    from research to commercialization, and deal terms are becoming more back-end weighted
    (2026-12-01). The 2027 guidance (about late Feb 2027) supersedes this.
  - **Apollo (next-generation chip):** engineers working on it were redirected to customer
    development (2026-12-01). No timeline given. That this slows Apollo is our inference; the
    write-up doesn't say so. Earlier: Apollo chips to Midjourney "by the end of 2027" (Q2 2026 call).
  - **Core:** the fourth-generation product launches "next quarter", so about Q1 2027 (2026-12-01).
  - **2030 target:** "at least $550 million", more than 40% a year from the 2026 midpoint guidance of
    $124.5M. Embedded about two-thirds, Core about one-third. "Midjourney alone could contribute about
    one-quarter of the 2030 revenue base" (2026-12-01).
  - **Disclosed deal sizes:**
    - Midjourney: $65M fixed over 5 years, plus up to $9M of milestones.
    - Forest: $20M over 5 years.
    - No others.
  - **Partner products:** Mendaera is the only partner with a product on sale (launched
    2026-10-01).
- **Significant:**
  - a new partner, with its field and how it is funded
  - any disclosed deal size or revenue-share rate
  - a partner product launch
  - a stealth partner being named
  - a partner leaving, or a new partner total
  - a partner moving up an exclusivity tier, above all a second Tier 3 (commercial) deal
  - the first non-healthcare deal signed, or its market named
  - news on the Apollo chip (the next-generation chip): a timeline, or engineers moved back to it.

### W2. Funding for the brain-interface partners

- **Tests:** whether partners can pay milestones and sign larger deals. This is the most direct
  link between AI and neurotech money and BFLY.
- **How often:** twice a day, news and SEC Form D filings (the free check).
- **Where:**
  - news searches for each company name plus "funding", "raises" or "Series"
  - the partners' own news pages, twice a day (no feeds; added 2026-11-23):
    [Mendaera press releases](https://www.mendaera.com/news-and-events) and the
    [Merge Labs blog](https://merge.io/blog). A headline naming Butterfly is filed under W1.
  - SEC Form D filings, which companies file when raising private money. The free check runs an
    EDGAR full-text search for each partner's name and reads the amounts from each Form D found;
    they arrive in the waiting items. Form D can be late, missing or leave the amount blank. None
    of the partners files under its own name (EDGAR company search, 2026-11-20). "Merge Labs, Inc."
    (CIK 1675206) is an unrelated 2016 San Antonio company. Investment vehicles named after a
    partner do file: "MERGE LABS Sep 2025 a Series of CGF2021 LLC" (CIK 2101077, Form D filed
    2025-12-16) and "Gaingels Sonic Incytes 2025 LLC" (below). A vehicle's Form D shows money
    raised by the vehicle, not the size of the partner's round.
- **Baseline** (other partners recorded 2026-11-20):

  | Partner | Latest known funding | Source |
  |---|---|---|
  | Merge Labs | $252M seed, 2026-01-15, led by OpenAI with Bain Capital and others, at a reported ~$850M valuation | [SiliconANGLE](https://siliconangle.com/?p=727965), [Tom's Hardware](https://www.tomshardware.com/peripherals/wearable-tech/sam-altman-raises-usd252-million-for-brain-computer-interface-venture-but-merge-labs-is-still-in-an-early-research-phase) (unverified) |
  | Bridge Neurotech | $13.5M, General Catalyst | [TheNextWeb](https://thenextweb.com/news/bridge-neurotech-13-5m-ultrasound-brain-computer-interface) (unverified) |
  | Forest Neurotech | Research organization under Convergent Research; UK safety trial funded by ARIA from March 2025, running about 3.5 years | [Convergent Research](https://www.convergentresearch.org/ecosystem/forest), [Digital Health](https://www.digitalhealth.net/2025/01/brain-implant-will-be-trialled-by-nhs-to-help-treat-neural-conditions) |
  | Mendaera | $73M Series B, 2024-09-26, led by Threshold Ventures with Lux Capital, PFM Health Sciences and Fred Moll. Earlier: $24M Series A (Lux, about Aug 2023, unverified) | [Business Wire release](https://www.businesswire.com/news/home/20240926902349/en) |
  | Sonic Incytes | US$7.3M Series A, Dec 2021, led by Nimbus Synergies. CB Insights lists a later Series B; not confirmed. An investment vehicle, Gaingels Sonic Incytes 2025 LLC, sold $109,844 to 15 investors, first sale 2025-09-30 (recorded 2026-11-23) | [company release via MedTech Innovator](https://medtechinnovator.org/sonic-incytes-successfully-completes-series-a-raise-of-us7-3m-to-accelerate-velacurtm-commercialization/); CB Insights (unverified); [SEC Form D, filed 2025-10-07](https://www.sec.gov/Archives/edgar/data/2087109/000208710925000001/) |
  | Sonic Incytes, commercial | Multi-year partnership with Madrigal Pharmaceuticals (maker of Rezdiffra, a MASH drug) for Velacur ONE liver assessment, 2026-11-19. No financial terms. Velacur ONE got FDA 510(k) clearance K251728 (letter 2025-06-26). **Open:** no source says whether Velacur ONE uses Butterfly's chip. If it does, this is a W1 partner product on sale | [Business Wire via BioSpace](https://www.biospace.com/press-releases/sonic-incytes-announces-multi-year-partnership-with-madrigal-pharmaceuticals-to-advance-non-invasive-liver-assessment-in-mash), [FDA summary](https://fda.innolitics.com/device/K251728) |
  | Aleph Neuro | No funding, investors or valuation disclosed, as of 2026-11-20. Launched publicly 2026-06-25 as a brain-interface research lab | [RuntimeWire](https://runtimewire.com/article/aleph-neuro-ultrasound-brain-imaging-launch) (unverified) |

- **Significant:**
  - any new round, and its size against the last one
  - a down round or layoffs
  - a partner shutting down or pivoting away from ultrasound
  - a new strategic investor.

### W3. Midjourney: scanner, finances and the copyright lawsuit

- **Tests:** BFLY's biggest partner. Its fixed fees ($10M a year to 2030) stop only on breach or
  insolvency, and the upside depends on the scanner shipping.
- **How often:** weekly.
- **Where:**
  - [Midjourney Medical blog](https://www.midjourney.com/medical/blogpost), which promises regular
    updates. Not checked automatically: Cloudflare refuses automated reads (HTTP 403 from GitHub
    and from the owner's PC, 2026-11-23). The owner checks it by hand; a new post would also reach
    the news. Midjourney's updates blog (updates.midjourney.com) is password-protected, so it
    can't be watched either.
  - news searches for "Midjourney Medical", "Midjourney scanner" and "Midjourney revenue"
  - for the lawsuit, the two dockets through the CourtListener API, with the court's description
    of each entry ([Disney](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/),
    [EVOX](https://www.courtlistener.com/docket/73698332/evox-productions-llc-v-midjourney-inc/)),
    and news. Rulings arrive in a normal run; routine filings wait for Saturday.
- **Baseline:**
  - **The scanner:**
    - Announced 2026-06-18.
    - The prototype is a ring of 40 Butterfly chip modules; later versions are to use
      "substantially more".
    - It will be marketed first as a wellness product (body composition), with FDA approval sought
      later.
    - The first spa, in San Francisco, is planned for the end of 2027. The owner expects nearer
      2029.
  - **Finances:**
    - self-funded from subscriptions, with no outside investors
    - revenue "well above $200 million" in 2023, per its CEO; later estimates of $500-600M are
      third-party guesses
    - from [WinBuzzer, 2026-03-31](https://winbuzzer.com/2026/03/31/midjourney-revenue-above-200-million-hardware-push-xcxwbn/)
      (unverified).
  - **The lawsuit:**
    - Disney and Universal sued in June 2025 in federal court in Los Angeles (C.D. Cal.), alleging
      copyright infringement.
    - Warner Bros. Discovery's suit was consolidated with it.
    - The studios seek an injunction, damages and a jury trial.
    - As of mid-2026, it was in discovery disputes.
    - No settlement or trial date found as of 2026-11-18
      ([Art Newspaper, 2026-07-09](https://www.theartnewspaper.com/2026/07/09/midjourney-demands-hollywood-AI-secrets),
      [Graphic Policy](https://graphicpolicy.com/2025/11/14/court-suggests-disney-v-midjourney-go-to-mediation/);
      unverified).
    - The Disney docket to 2026-12-21 ([CourtListener](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/),
      recorded 2026-11-23, updated 2026-11-26, 2026-12-10 and 2026-12-22):
      - Midjourney's motion for judgment on the pleadings (#139, filed 2026-07-21), hearing moved
        to 2026-11-23, 9:00 am (#267). The hearing appears to have gone ahead: transcript order
        forms followed on 2026-11-23 and 2026-11-24 (#276, #278).
      - **Entry #282, 2026-11-25:** the minutes of that hearing. The motion "was heard on November
        23, 2026, and taken under submission" ([joint stipulation, Dkt. 317](https://storage.courtlistener.com/recap/gov.uscourts.cacd.973999/gov.uscourts.cacd.973999.317.0.pdf), p. 5, filed
        2026-12-15). **No ruling yet.** A grant or a denial meets W3's "any ruling" test.
      - What #139 asks: citing the Supreme Court's Cox decision, it targets only the studios'
        contributory infringement claim; Disney answered that it also pleads inducement, and the
        direct infringement claims go on either way
        ([ChatGPT Is Eating the World, 2026-07-22](https://chatgptiseatingtheworld.com/2026/07/22/citing-supreme-courts-decision-in-cox-midjourney-asks-for-judgment-on-the-pleadings-that-disneys-contributory-infringement-claim-fails-as-a-matter-of-law/)
        and its [case page](https://chatgptiseatingtheworld.com/category/disney-v-midjourney/); unverified).
      - A joint report of mediation was filed on 2026-11-20 (#269). Its contents are not on
        CourtListener.
      - On 2026-11-21 the studios moved to compel Midjourney's compliance with "its prior agreement
        and the Court's orders" regarding the v8 and "torch-aesthetic-redux" source code (#274).
      - Everything else in the weeks to 2026-11-25 was routine (sealing, transcripts, proofs of
        service, and text-only scheduling notices on 2026-11-20 and 2026-11-25 with no public text).
      - **2026-11-25 to 2026-12-04** (recorded 2026-12-10, from the 2026-12-05 weekend report;
        entry titles from the CourtListener API):
        - The court moved the hearing on Midjourney's second motion for review of a magistrate
          judge's discovery order from 2026-12-28 to **2027-01-25** ([#281](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc#entry-281),
          2026-11-25; the day from Dkt. 317, p. 4). That motion, filed 2026-11-12, concerns its
          communications on licensing and settlements with other AI companies.
        - The informal discovery conference was moved to 2026-12-09, 9:30 am, by Zoom
          ([#289](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc#entry-289), 2026-12-01). Its outcome is not public.
        - The transcript of the 2026-11-23 hearing was filed (#284, #285, 2026-11-30), confirming
          the hearing took place. Its text is not on CourtListener.
        - A sealed motion (#287) and an entry labelled only "Review" (#288), both 2026-11-30.
          Oppositions to a motion, with sealed declarations: #296 (2026-12-03) and #300
          (2026-12-04). What they oppose is not public; the v8 source-code motion (#274) and the
          Dkt. 255 review are the likely ones.
        - The rest was routine: sealing, proofs of service, and text-only scheduling notices on
          2026-12-01 and 2026-12-03.
      - **2026-12-05 to 2026-12-21** (recorded 2026-12-22):
        - **Both sides asked to move the schedule** ([Dkt. 317](https://storage.courtlistener.com/recap/gov.uscourts.cacd.973999/gov.uscourts.cacd.973999.317.0.pdf), "Second Stipulation for
          Order Modifying Pretrial Deadlines", filed 2026-12-15). No order granting it was on the
          docket as of 2026-12-21. Every pretrial deadline moves about 2.5 months (current date in
          brackets):
          - non-expert discovery cut-off 2027-04-12 (2027-01-25)
          - expert discovery cut-off 2027-06-16 (2027-04-05)
          - last day to file motions 2027-07-12 (2027-04-26)
          - summary judgment reply 2027-08-23 (2027-05-17).

          The parties asked for 77 more days of fact discovery. No trial date is set.
        - **Other pending matters** (Dkt. 317, p. 4): Midjourney's first motion for review of a
          discovery ruling (filed 2026-06-29) has been under submission since its 2026-08-17 hearing.
        - **Discovery so far** (Dkt. 317, p. 2, as of the 2026-11-06 joint status update; both sides
          dispute the figures): Midjourney produced more than 33,799 documents plus source code and
          training data, and the studios more than 5,000. Depositions sought include founder David
          Holz.
        - **Informal discovery conference held 2026-12-15** (moved there by #295): the minutes
          ([#322](https://www.courtlistener.com/docket/70513159/disney-enterprises-inc-v-midjourney-inc/?order_by=desc#entry-322), entered 2026-12-17) show directions on deposition scheduling,
          Midjourney's compliance with the order to produce training data (Dkt. 212), its document
          collection and search, and an exchange deadline. The text of the directions is cut off
          in the API, so what the court decided is not public.
        - **Briefing on pending motions:** a sealed opposition (#309, 2026-12-10); replies on the
          studios' v8 source-code motion (#314, 2026-12-11) and on Midjourney's motion for review
          (#321, 2026-12-17). A reply usually completes the briefing, so rulings may follow.
        - The rest was routine sealing and service.
    - EVOX v. Midjourney: an initial order setting the Rule 26 scheduling conference (#35,
      2026-11-20), an order setting deadlines (#34, 2026-11-20) and the joint Rule 26(f) discovery
      plan (#36, 2026-11-27). Routine early scheduling; no trial date set (recorded 2026-12-10).
      A hearing on a motion to dismiss was held 2026-12-10 ([#39](https://www.courtlistener.com/docket/73698332/evox-productions-llc-v-midjourney-inc/?order_by=desc#entry-39); transcript filed
      2026-12-11, #42). The outcome is not public (recorded 2026-12-22).
- **Significant:**
  - **The scanner:** a change to the spa date, a scanner or module count, an FDA submission, or
    research trial results.
  - **The lawsuit:** any ruling, injunction, settlement or damages figure.
  - **Finances:** outside fundraising (it would mean Midjourney is no longer self-funded), layoffs,
    or a drop in subscriptions.

### W4. Venture funding for AI applications and neurotech (the sector)

- **Tests:** the pool future partners draw from.
- **How often:** quarterly, when the reports come out, plus any major headline.
- **Where:**
  - PitchBook-NVCA Venture Monitor, free summary, quarterly, about a month after quarter end
    (search "PitchBook NVCA Venture Monitor")
  - [Crunchbase News](https://news.crunchbase.com/), for its AI and health funding roundups
  - neurotech or brain-computer-interface funding roundups in trade press.
- **Baseline** (recorded 2026-11-20; secondary summaries, as the report PDF was not opened):
  - **US venture, Q3 2026 (PitchBook-NVCA Venture Monitor):**
    - $98.4B of deal value across about 5,012 deals in the quarter
    - $515.8B so far in 2026
    - AI's share of deal value: 82.7% for 2026 to date, and 65.9% in Q3 alone.

    Sources: [NVCA report PDF](https://nvca.org/wp-content/uploads/2026/10/Q3-2026-PitchBook-NVCA-Venture-Monitor.pdf),
    [Relve summary](https://relvehq.com/blog/noise/pitchbook-venture-monitor-515b-exits-lag) (unverified).
    The Q4 report is due about late January 2027.
  - **Global, Q3 2026 (Crunchbase):** $159B, of which AI was 64% (search summary; unverified).
  - **Brain interfaces:** no authoritative total. Two trackers:
    - PitchBook, as reported by the FT on 2026-09-17: BCI funding passed $1B in 2026
      ([remio summary](https://www.remio.ai/post/pitchbook-bci-funding-tops-1-billion-but-clinical-proof-still-lags))
    - NewMarketPitch: about $933M in the first half of 2026
      ([NewMarketPitch](https://newmarketpitch.com/blogs/news/brain-computer-interface-funding-deals)).

    Both unverified, with different scopes, so don't compare them with each other. Chinese
    start-ups closed at least 28 rounds from January to September 2026, against 4 for US ones
    (same tracker).
- **Significant:**
  - AI or neurotech funding falling noticeably from the previous quarter
  - large AI raises failing or being cut
  - AI IPOs pulled
  - the reverse of any of these.

### W5. Brain-interface peers and competing ultrasound chips

- **Tests:** whether brain-interface money keeps flowing, and whether BFLY's chip keeps its edge.
- **How often:** monthly.
- **Where:** news searches for the companies listed below.
- **Baseline:**
  - **Brain-interface peers** (recorded 2026-11-20; all secondary, so unverified):

    | Peer | Latest known | Source |
    |---|---|---|
    | Neuralink | $650M Series E, June 2025, at about $9B. Aggregators claim 2026 rounds and $22-48B valuations; none confirmed. **Reported 2026-11-25:** FDA cleared "LINK", called the first US pivotal trial of an implanted brain-computer interface (N1 implant and R1 surgical robot, ALS patients; "more than 30" people already use the device). Electrodes, not ultrasound. **2026-12-10:** a $5,842,037 Texas Semiconductor Innovation Fund grant for a manufacturing and semiconductor research facility in Del Valle, Texas (more than $100M of capital investment planned) | [Longevity.Technology](https://longevity.technology/news/neuralink-raises-600-million-to-advance-brain-computer-interface-tech/), [Investing.com via Yahoo](https://finance.yahoo.com/healthcare/articles/neuralink-secures-fda-approval-first-214923714.html), [Texas Governor](https://gov.texas.gov/news/post/governor-abbott-announces-texas-semiconductor-innovation-fund-grant-to-neuralink) |
    | Synchron | $200M Series D, 2025-11-06, led by Double Point Ventures. **2026-11-12:** paused enrollment in its second-generation Stentrode trials after a performance problem with the device's lead. The company says it is not a safety issue and the FDA did not order it. A claimed June 2026 Series E is not confirmed | [Fierce Biotech](https://www.fiercebiotech.com/medtech/synchron-raises-200m-advance-its-brain-computer-interface-paralysis), [MD+DI](https://www.mddionline.com/neurological/synchron-s-bci-trial-pause-what-went-wrong-with-stentrode) |
    | Precision Neuroscience | $250M Series D, 2026-09-25, co-led by Pershing Square and the Ackman Oxman Institute. $430M raised in total; about $1B valuation (NYT) | [MassDevice](https://www.massdevice.com/precision-neuroscience-raises-250m-in-series-d-for-its-bci/), [TheNextWeb](https://thenextweb.com/news/precision-neuroscience-250m-series-d-1bn-valuation-ackman) |
    | Kaon (added 2026-12-10) | Came out of stealth 2026-12-09 with $265M raised to date (no round type or valuation). Leads a16z and UC Investments; also Cerberus, Radical Ventures, Blue Owl Healthcare Opportunities, Lip-Bu Tan. Co-founders Eddie Chang (UCSF neurosurgeon) and Peng Cong (ex-Verily, Medtronic). AI models of brain activity; first product a speech interface, clinical studies "expected in 2027". **Interface type and chip supplier not disclosed by the company**, and no mention of Butterfly. The signs point to an implanted, recording, electrode-based device: a16z cites a background in "electrode technology" and "continuous, 24/7 recording" ([a16z](https://a16z.com/announcement/investing-in-kaon/)), and press calls it a fully implantable, wireless interface (Crypto Briefing, unverified). Report it if the type or a supplier is confirmed | [Business Wire release via Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/kaon-emerges-stealth-265-million-140900533.html) (paid release: the company's own claims) |
| Science Corp (added 2026-11-20) | $400M Series D, 2026-11-17/18. Investors: Khosla, Ackman Oxman Institute, Tenet Healthcare and others. More than $900M raised since 2021; a $3.5B valuation from one unnamed source. Its implant (PRIMA, retinal) uses light, not ultrasound. Previous round: $230M Series C, March 2026. **2026-12-15:** a "biohybrid" Parkinson's implant (engineered dopamine neurons triggered by LEDs on a thin mesh; light, not ultrasound), with human tests of the neurons planned for 2028. The article says PRIMA won European approval in summer 2026 (WIRED via dnyuz, unverified) | [MedTech Dive](https://www.medtechdive.com/news/science-corporation-raises-400m-to-commercialize-bci-device/875009/) |
  - **Ultrasound brain-interface companies:** Nudge (focused-ultrasound stimulation), and Gestala
    and Sisun Tech in China. These are unlikely to buy from a US supplier
    ([InsideBCI](https://insidebci.com/news/2026-09-01-merge-labs-butterfly-network-poseidon-ultrasound-chip-bci-licensing-deal/)).
    - **Gestala** (recorded 2026-12-10): $21M in March 2026 and $58M in July 2026
      ([Dealroom](https://dealroom.co/companies/gestala/)); about $84M (RMB 570M) across the two per
      its release ([TechNode / PR Newswire, 2026-08-26](https://technode.global/prnasia/chinas-bci-race-accelerates-gestala-raises-us84-million-in-six-months/)).
      A Dealroom headline, "China's Gestala raises $45M for ultrasound brain interface" (dated
      2026-12-04 by the feed), is **unconfirmed**: no article found, and Dealroom's own table ends
      in July. All unverified. A confirmed new $45M round would be a large round at a peer.
    - **BCI SONICS** (Shanghai; recorded 2026-12-10): cumulative funding near RMB 300M (about
      US$42M), including a RMB 200M round led by HongShan and Yunqi Partners. Transcranial
      focused-ultrasound stimulation (FUS Neuro, a phased array); a type-testing report on the way
      to a Class III device in China, which is not an approval. No chip supplier named
      ([PR Newswire, 2026-12-02](https://www.prnewswire.com/news-releases/bci-sonics-announces-nearly-us42-million-in-cumulative-funding-outlines-neuroai-strategy-302955059.html)).
      It also opened FUSLab, a focused-ultrasound research platform, about 2026-12-02 (search
      summaries of briefs.co and TechNode Global, unverified).
  - **Smaller rounds, for context:** Alljoined (non-invasive, EEG, not ultrasound) filed a Form D
    on 2026-11-23: $16.2M sold of an $18.7M offering, 45 investors
    ([FourWeekMBA](https://fourweekmba.com/ai-brainwave-reading-start-up-alljoined-has-raised-16-2m/),
    unverified). Not a peer; rounds this size are not significant.
  - **China** (recorded 2026-12-22, all unverified):
    - Frost & Sullivan counts 21 brain-interface deals in 2024, 46 in 2025 and 73 in the first
      seven months of 2026. Named rounds: NeuroXess RMB 700M, StairMed RMB 500M (led by Alibaba),
      BrainCo RMB 2B. An analyst warns of "a bubble and its bursting"
      ([City News Service, 2026-12-14](https://www.citynewsservice.cn/articles/china-biz-buzz/biopharma/brain-computer-interface-developers-get-funding-but-can-they-produce-earnings-bmebw6gm)).
    - CoreVision (Beijing; visual-cortex electrodes driven by its own 28nm chip): an angel round of
      "several hundred million yuan", 2026-12-10, led by China Life Capital
      ([Dealroom](https://dealroom.co/news/180771-corevision-raises-hundreds-of-millions-of-yuan-for-visual-brain-implant/)).
    - RunYoung Tech: "over RMB 300 million" early-stage round led by Ant Group, 2026-12-22 (about
      $42-44M in later headlines: Crowdfund Insider, 2026-12-27; Citeline, 2026-12-23). Headlines
      only, technology unknown. It matters only if it turns out to be
      an ultrasound company.
    - None of these is known to use ultrasound.
  - **Korea:** the 2027 economic policy plan reportedly puts 405.6 billion won into a "Korean
    Neuralink" brain-interface program (Maeil Business headline, 2026-12-22, unconfirmed). A
    national BCI R&D strategy was announced 2026-03-18, implant-based.
  - **SonoSilicon** (荷声科技, Hangzhou, with a Delft subsidiary; recorded 2026-12-28, all unverified).
    The closest rival to Embedded found so far, because it sells ultrasound-on-chip modules to other
    device makers.
    - **Funding:** Series A1 (led by Qiming) and A2 (led by Geely Capital), announced 2026-12-23,
      "several hundred million yuan" in total; no exact figure. Also a SMIC-linked fund and an unnamed
      "global consumer electronics and semiconductor" giant ([PEdaily](https://news.pedaily.cn/202612/573566.shtml)).
      Other investors named: SMIC Puyuan, Danlu, Shuimu, Jiacheng and Zhuopu (A1); Delian and Aix Guanggu
      (A2) ([36Kr, 2026-12-23](https://eu.36kr.com/de/newsflashes/4124172258021376)). Roundups of this round are not new. Earlier: a Pre-A led by the
      AstraZeneca-CICC fund ([g-medtech, 2025-12-19](https://g-medtech.com/news/nl/sonosilicon-secures-pre-a-funding-to-advance-high-end-ultrasound-chip-and-system-development/)).
    - **Product:** eMUTrix, piezoelectric transducers built with the electronics on one wafer
      (PMUT-on-CMOS), sold as standard "shelf-type" modules. Targets: medical devices, wearables, brain
      interfaces.
    - **The company's own claims** ([36Kr](https://eu.36kr.com/de/p/4124211596333057)): it serves several leading medical device makers in China and
      abroad, over 50% of revenue is from overseas, and revenue has at least doubled each year. No
      revenue figure and no chip customer named. One named brain-interface partner: Maipu Medical (China).
    - **Brain-interface chip:** its first was released in 2026 (month not given) and shipped to
      universities and institutes in China and abroad. Named research partners outside China: Erasmus MC
      and ETH Zurich ([VBData, 2026-12-23](https://www.vbdata.cn/1519110647)). These two are already
      known, so they are not new findings.
    - **Butterfly link:** founder and CEO Chao Chen was a senior chip designer at Butterfly from 2017, and
      a consultant from 2021 ([TU Delft profile](https://ei.tudelft.nl/People/bio.php?id=455); its end date is not known).
    - **Not mentioned in the coverage read:** any regulatory clearance, performance figures, or a
      Butterfly partner using it.
  - **Exo Imaging:** a piezoelectric ultrasound chip with 4,096 elements, over $300M raised, and a
    Samsung Medison investment in May 2025 ([Pulse 2.0](https://pulse2.com/exo-imaging-35-million/);
    unverified).
    - **Gates Foundation grant** (recorded 2026-11-21): $11,594,471 committed in September 2026,
      over 28 months, announced 2026-11-19. It is for a low-cost, AI-enabled point-of-care
      ultrasound platform for non-expert health workers in low- and middle-income countries
      ([grant record](https://www.gatesfoundation.org/about/committed-grants/2026/10/inv-100015)).
      The release says the platform is being developed for handheld ultrasound and
      "OEM-integrated systems", but names no licensee or OEM partner and mentions no brain-interface
      use ([Business Wire via FinancialContent](https://www.financialcontent.com/article/bizwire-2026-11-19-exo-receives-116-million-grant-to-expand-access-to-ai-powered-ultrasound)).
      Its earlier Gates grant was $1,000,000 in April 2025, over 12 months
      ([grant record](https://www.gatesfoundation.org/about/committed-grants/2025/04/inv-084044)).
- **Significant:**
  - a brain-interface or imaging company choosing SonoSilicon, Exo or another chip over Butterfly's
  - SonoSilicon naming a chip customer or partner outside China, or getting FDA or CE clearance (more
    unnamed customers, or another round of similar size, are not significant)
  - Exo licensing its chip to third parties
  - a large round or shutdown at a peer
  - results showing ultrasound brain interfaces working through an intact skull, which would be
    good for the thesis.

### W6. The AI spending cycle (early warning)

- **Tests:** the mood that funds W2 and W4. It is not a direct driver; it can boom while neurotech
  funding dries up.
- **How often:** in earnings weeks, and monthly otherwise.
- **Where:** each company's quarterly earnings release and call coverage: Microsoft, Alphabet,
  Amazon, Meta, Oracle, and Nvidia for data-center revenue.
- **Baseline** (recorded 2026-11-20). Actual capex is from each earnings release (8-K exhibit
  99.1). Guidance is often given only on the call; call figures are secondary, so unverified.
  Nobody has guided 2027 yet; Q4 calls in late January and early February 2027 should.

  | Company | Latest quarter's capex (release) | Guidance |
  |---|---|---|
  | Meta | $34.91B in Q3 2026, including principal payments on finance leases | 2026: $135-145B, narrowed from $130-145B (release, [8-K filed 2026-10-21](https://www.sec.gov/Archives/edgar/data/1326801/000162828026066700/meta-09302026xexhibit991.htm)). No 2027 figure |
  | Alphabet | $51.4B of property and equipment purchases in Q3 2026, against $24.0B a year earlier ([8-K filed 2026-10-28](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm)) | 2026: $195-205B, kept on the 2026-10-28 call (unverified). Earlier it said 2027 would rise "significantly" |
  | Microsoft | $39.4B of additions to property and equipment in the September 2026 quarter, against $19.4B a year earlier ([8-K filed 2026-10-28](https://www.sec.gov/Archives/edgar/data/789019/000119312526436122/msft-ex99_1.htm)) | not recorded (given on the call) |
  | Amazon | $77.3B of property and equipment purchases in Q3 2026, against $35.1B a year earlier; $210.7B over four quarters, net of proceeds ([8-K filed 2026-10-29](https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm)) | not recorded (given on the call) |
  | Oracle | Q2 FY2027 (ended 2026-11-30): revenue +38% to $22.1B; cloud +80% to $14.3B, of which infrastructure +146% to $10.0B; RPO $638B; free cash flow −$24.4B "reflecting the accelerated capital expenditures". Quarterly capex not read ([release](https://www.sec.gov/Archives/edgar/data/1341439/000119312526495937/orcl-ex99_1.htm), 8-K filed 2026-12-14) | FY2027 (ending May 2027) capex $90-95B, "reaffirmed" in the 2026-12-14 release; second-half free cash flow about −$5B. Earlier: about $70B self-funded and $20-25B repaid by customers, and about $40B of debt and equity raising planned (2026-09-10 call; [Outlook Business](https://www.outlookbusiness.com/corporate/oracle-forecasts-95-bn-in-capex-for-fy27-plans-to-raise-40-bn-in-debt-and-equity), unverified) |
  | Nvidia | Data-center revenue of $107.6B in Q3 FY2027 (ended 2026-10-25): up 110% on a year earlier and 21% on the quarter before ([CFO commentary, 8-K filed 2026-11-17](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm)) | Q4 FY2027 revenue: $130.0B ±3%, assuming no data-center compute revenue from China ([release](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm)) |
- **Significant:**
  - a capex guidance cut, or wording such as "moderating" or "digesting"
  - a widening gap between capex and cloud revenue growth
  - Nvidia guiding data-center revenue down.

  Q4 results arrive in late January and early February 2027, close to BFLY's 2027 guidance.

### W7. Is BFLY trading on AI sentiment or its own news? (optional)

- **Tests:** which of the items above to weight.
- **How often:** monthly.
- **Measure:** the 60-day correlation of daily returns, BFLY against ARKK, from any free price
  source.
- **Baseline:**
  - +0.72 from 2026-09-22 to 2026-11-16
  - +0.38 from April 2026 to 2026-09-22 (computed in the repo from yfinance).
  - +0.62 over the 60 trading days from 2026-08-27 to 2026-11-19 (yfinance, computed 2026-11-20).
  - +0.71 over the 60 trading days from 2026-09-11 to 2026-12-04 (computed 2026-12-05).
  - **Latest: +0.78 over the 60 trading days from 2026-09-25 to 2026-12-18** (yfinance, computed by
    the free check, in `research/BFLY/watch/BFLY_watch_state.json`; recorded 2026-12-22). This is
    the window the Saturday run uses, so compare later values with this one, not with the ones above.
- **If you can't compute it,** say so and skip it.
- **Significant:**
  - **Falling toward 0.2-0.3:** BFLY is trading on its own news.
  - **Staying high:** weight W4 and W6 more.

## Calendar

| When | What | Why it matters |
|---|---|---|
| 2027-01-13, 1:30 pm PT | BFLY presents at the J.P. Morgan Healthcare Conference (webcast, replay to 2027-02-12; [release, 2026-12-16](https://ir.butterflynetwork.com/News/press-releases/news-details/2026/Butterfly-Network-to-Present-at-the-45th-Annual-J-P--Morgan-Healthcare-Conference/default.aspx)) | W1: a possible update on the non-healthcare deal, the partner count and 2027 Embedded (our guess) |
| 2027-01-25 | Disney v. Midjourney: hearing on Midjourney's second motion for review of a discovery order (Dkt. 317, p. 4) | W3 |
| Q1 2027 (stated "next quarter", 2026-12-01) | Fourth-generation Core product launch | Core growth; the thesis values Core at about $1.22 a share |
| Late Jan to early Feb 2027 | Big tech Q4 results and capex guidance | W6 early warning |
| About late Feb 2027 | BFLY Q4 2026 results, 2027 guidance, and the 2026 10-K (the 2025 10-K was filed 2026-02-27) | Guidance against the $150.2M consensus; Midjourney's remaining contracted revenue; ATM shares sold |
| 2027-04-12 to 2027-08-23 (proposed in Dkt. 317, not yet ordered) | Disney v. Midjourney: fact discovery ends 04-12, last motions 07-12, summary judgment briefing ends 08-23; no trial date | W3 |
| End of 2027 (stated) | Midjourney's first spa, San Francisco | W3 |
| About Sep 2028 | Forest's UK trial ends | W2, W5 |
| About Oct 2028 | Forest's 5-year Butterfly agreement ends | W1 |
| 2030 | Midjourney's fixed license fees end | W1, W3 |

## Report format

```
BFLY: <n> significant, <n> new, <n> nothing new, <n> skipped   (one line, for the notification)

BFLY watch report, <date checked>
Baselines read from BFLY_watch.md as of <baseline date in the file>

New findings
- [W#] SIGNIFICANT (only if it meets the item's "Significant" list) <what happened>,
  <date of the event>. Source: <link> (unverified if secondary)
  Thesis: supports / weakens / neutral, because <one line>
  Suggested new baseline: <value, date>

Nothing new
- W#, W#: checked, nothing newer than the baseline

Skipped (not relevant to the thesis, judged from the title)
- <title>, <publisher>

Not read (page limit reached)
- [W#] <title>: <link>

Could not check
- W#: <reason>

Coming up in the next 30 days (from the calendar or news; weekend runs)
- <date>: <event>
```

Leave out a section that would be empty, except "Nothing new" and "Could not check". Write
"none" there.

When the owner brings a report back to the stock-analysis project:

- the findings are checked and added to the research notes
- the baselines in this file are updated, and so is the owner's status page, `BFLY_status.md`
- the matching rows in `watch/BFLY_seen.csv` are set to `baselined` or `dismissed`
- the `watch` issue is closed.
