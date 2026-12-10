# Hand-off: where work stands (2026-12-10)

Written at the end of the long session on the owner's home PC (2026-11-20 to 2026-11-26), for the
next Claude session on any machine. Read this, then `TODO.md`, then the open
[`watch` issues](https://github.com/tenacioustuna22/small-cap-analysis/issues?q=is%3Aissue+is%3Aopen+label%3Awatch).
Update or trim this file as items are done.

## Resume on a new machine

- `git pull` first: the watch workflow commits to `main` several times a day.
- `.env` (git-ignored) needs `SEC_USER_AGENT` and `COURTLISTENER_TOKEN`. Never print or commit them.
- Run `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`, because `markdown` was
  added 2026-11-24. Then run `pytest -q`; 180 tests pass.
- On Windows, gh is at `C:\Program Files\GitHub CLI\gh.exe` and may not be on PATH.

## What happened where

- **Home PC, 2026-11-20 to 11-26:**
  - built the watch automation and moved its scheduling to cron-job.org
  - fixed duplicate slots and the byline duplicates
  - built the daily page (below)
  - fixed CourtListener links, which lacked the case name and gave 404s (e34e2ef)
  - baselined W3 through Disney docket #282 (19f66a4)
- **Another session, 2026-12-01:** the owner's notes from BFLY's Evercore fireside chat went
  into `BFLY.md`, `BFLY_detail.md` ("Evercore fireside chat"), and W1's baselines and the status
  page. Its open checks are under "Parked" in `TODO.md`.
- **By hand, 11-30 and 12-04:** the owner closed watch issues #16 to #40 without baselining them
  (see the backlog below).

## Do first

1. **Confirm the cron-job.org "Watch fast" fix held (fixed 2026-12-10).**
   - Until then the job sent `now`, so the full check ran every 15 minutes. That caused the `am-2`
     to `am-6` issues carrying copies of one story, extra Opus use, and CourtListener HTTP 429s
     (the free account allows 125 requests a day).
   - The owner set its body to `{"ref":"main","inputs":{"mode":"fast"}}` (America/New_York). The
     am, pm and weekend jobs' bodies were checked and are correct.
   - Test run 48599850751 (17:00 UTC) logged `mode="fast"` and "BFLY: 0 new, 0 waiting for Claude
     (fast run)", and skipped the issue and Claude steps.
   - Still to check: one full weekday of runs (`gh run list --workflow watch-check.yml`). Only the
     am and pm runs should log `mode="now"`, there should be no more `am-N` duplicate issues, and
     the docket checks should stop reporting HTTP 429.
2. **Review backlog.** Baselines stop at the 2026-11-25 reports plus the 12-01 fireside notes.
   On GitHub the seen-log had 92 `reported` and 8 `new` rows (2026-12-10). Follow CLAUDE.md
   "Workflow per company", step 3: check, baseline with the status page in the same edit, set the
   seen rows, close the issues. Start with:
   - **Significant:**
     - #29: W1 tier definitions, and Apollo slowed
     - #43: W7 correlation +0.71; W3 hearing dates moved; a new sealed motion
     - #50: W5, Kaon's $265M brain-interface launch.
   - **New:**
     - #31: Neuralink's FDA pivotal trial clearance
     - #41: Alljoined's Form D
     - #43: Gestala's $45M, unconfirmed.
   - **Closed by hand but not baselined:**
     - #30: Disney status conference vacated
     - #32 and #34: the BFLY board appointment, and its 8-K
     - #18: EVOX scheduling order and discovery plan.
   - **Cleared 2026-12-10 (cf6a41d):** #42, #44–#49 and #51–#56 were closed as duplicates or not
     relevant to the thesis. 55 seen rows were dismissed (noise, opinion pieces, Form 144s, copies,
     routine sealing and service entries), and the Disney docket to 11-25 was baselined. 30
     `reported` rows remain, all behind the open issues above, plus EVOX #34–#36 and #38 and the
     Disney orders, transcripts, oppositions and scheduling notices since 11-26.
   - When baselining #29, add BCI SONICS's FUSLab research platform (about 2026-12-02) with the W5
     entry (from #45, now closed).
   - Once the 429s stop, check that the next court check covers the missed entries.

## Daily report redesign: steps 1–3 done, 4–5 to do

The owner's answers (2026-11-24):
- **Where and when:** a GitHub Pages site, after the close on weekdays, with a notice.
- **Notice:** one pinned issue labelled `daily`, with a comment each day.
- **Flags:** price ±5% on the day, volume 2× its 50-day average, short interest ±10%, a new
  52-week high or low.
- **Tickers:** BFLY only for now.
- **Full analysis:** rebuilt weekly.
- **Old dated files:** deleted.
- **Notes:** ARKK only as the benchmark (not the S&P). Notes come from replies on the daily issue.

**Done** (see CLAUDE.md, "What exists so far"):
- `scripts/daily.py` writes `reports/index.html`, `reports/daily_state.json` and
  `research/BFLY/BFLY_flags.csv`. `--notice` writes the issue comment, with a hidden session mark;
  `--comments FILE` turns the owner's replies into notes.
- `scripts/report.py` writes `reports/<T>/full.html` and `reports/summary.html`.
- The state file was removed so the first GitHub run starts empty.

**Step 4: `.github/workflows/daily-report.yml`.**
- **Triggers:** `workflow_dispatch` with input `kind: daily | weekly`. Backup crons: weekdays
  21:45 UTC, Saturday 16:13 UTC.
- **Settings:** concurrency group `daily-report`; `actions/cache` for `data/`; secret
  `SEC_USER_AGENT`.
- **Daily run:**
  - Find the open issue labelled `daily`, or create and pin it ("BFLY daily").
  - Fetch its comments: `gh api --paginate repos/$REPO/issues/$N/comments > out/comments.json`.
  - Run `python scripts/daily.py --refresh --notice out/notice.md --comments out/comments.json`.
  - Comment the notice on the issue, ending `cc @tenacioustuna22`.
- **Weekly run:** also `python scripts/report.py --refresh`.
- **Then, on both:**
  - Commit `reports/` and `research/*/*_flags.csv`, then `git pull --rebase` and push.
  - Deploy `reports/` to Pages with `actions/upload-pages-artifact` and `actions/deploy-pages`
    (permissions `pages: write` and `id-token: write`).
- **Turning on Pages:** `gh api -X POST repos/:owner/:repo/pages -f build_type=workflow`. **Ask
  the owner first**, because it publishes the site.
- **Testing:** run one manual `daily` and one `weekly`. The first run shows whether Yahoo answers
  GitHub's machines. If it doesn't, the page shows the price error and the run fails.

**Step 5, the owner:** two more cron-job.org jobs.
- They use the same token and headers as the watch jobs.
- The URL ends `.../actions/workflows/daily-report.yml/dispatches`.
- Times are Pacific:
  - **daily:** `45 13 * * 1-5`, body `{"ref":"main","inputs":{"kind":"daily"}}`
  - **weekly:** `0 8 * * 6`, body `{"ref":"main","inputs":{"kind":"weekly"}}`.
- Then check the first scheduled day.

## Other open items

- **W3, Disney docket #282 (2026-11-25):** likely the minutes of the 11-23 hearing on #139. Its
  text is on PACER only, so the outcome isn't known. The owner reads it on PACER, which is in
  practice free under the $30-a-quarter fee waiver, or waits for news.
- **Check the new CourtListener links open** in a browser:
  `.../docket/<id>/<slug>/?order_by=desc#entry-N`. Automated reads of the page get 403, so it
  can't be tested from code.
- **From the 12-01 session** ("Parked" in `TODO.md`): check the owner's fireside notes against
  the replay, and ask IR how 11 partners became 12.
- **Usage:** check the watch runs' Opus usage, especially once the fast-lane fix is in.
- **HYPR:**
  - Write its scenario assumptions with `scripts\evidence.py HYPR`.
  - Then write its watch files and its status page, on BFLY's model. With a status page, it joins
    the daily page automatically.
- **Open questions:** which chip Sonic Incytes' Velacur ONE uses, and who the unnamed
  brain-interface partner is.
- **Late Feb 2027:** revisit BFLY's scenarios after the 2026 10-K (see CLAUDE.md, "Next").
- **By 2027-11-24:** renew the cron-job.org GitHub token (fine-grained, this repo only, Actions
  read and write) in all its jobs.

## Working notes for Claude on this repo (Windows)

- **Edit scripts:** Bash heredocs on this setup collapse `\\` to `\`, which breaks Python escape
  sequences and Windows paths. Write edit scripts with the Write tool (into the scratchpad) and
  run them, or use the Edit tool.
- **Line endings:** some files are CRLF (`tests/test_news_watch.py`, among others), so match
  them when replacing multi-line text.
  - Change `BFLY_seen.csv` only through its status field or `news_watch.save_seen`, so the diff
    stays small.
- **Rendered output:**
  - The Windows console is cp1252: scripts that print ⚑ call `sys.stdout.reconfigure(encoding="utf-8")`.
  - PowerShell shows UTF-8 CSVs as mojibake unless read with `-Encoding utf8`.
- **CourtListener:** its pages return 403 to code. Use the API (docket-entries; token in `.env`)
  and never work around bot blocking.
- **Screenshots:** headless Edge's minimum window is 477px. For a 390px phone view, load the page
  in an iframe 390px wide. Use `--blink-settings=preferredColorScheme=1` for light, or `=0` with
  `--force-dark-mode` for dark.
- **Owner's notes:** in the flag log, notes are the owner's view. Check what can be checked
  before adding one (as was done for the 2026-11-23 Nvidia note) and label the rest as the owner's.
