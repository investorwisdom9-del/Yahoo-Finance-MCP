# Longitudinal Learning Library

Purpose: every dated `global flows` report must differ from the last and build on history, so that after about 3 months the library gives ideas and recommendations.

## Run procedure (every run, including the scheduled Tue-Sat run)
1. Read `theme_ledger.md`, `library/call_log.md` and the latest monthly roll-up before pulling new data.
2. Score every open call whose check date has passed: Right, Wrong, Early, Too early to say, or Missed (a move we did not call). Say why in one line.
3. Add a "Changes vs prior report" block (what moved, which themes migrated, which flows reversed).
4. Add "Connected patterns" (links across flows, price, managers, macro) and "Mistakes logged" (what we got wrong and the lesson).
5. Add today's new calls to `library/call_log.md` with date, claim, evidence, falsifier and check date.
6. Add an "Ideas & Recommendations" block (labelled view, not advice), built only from the scored history.
7. On the first run of each month, write `library/monthly/YYYY-MM.md` rolling up hit rate, best and worst calls, theme lifecycle changes.
8. Commit library files with the report. No AI co-author trailer.

Grounding rules still apply: no invented numbers, N/A where unverified.

## Standing rules added 17 Dec 2026 (Priyank feedback)
1. **Max 7 slides**, fewer on thin days (merge or drop slides with little new content; do not pad). The scorecard/library slide counts toward the 7.
2. **Self-learn every run.** Go past the first layer: look for hidden links, divergences and correlations (flows vs price, FX vs equities, credit vs equity, breadth, positioning). Add at least one new data source or analytical angle per run and log it as a `Method upgrades` line in `library/call_log.md` (what was added, what it revealed, what is still missing). Over time surface patterns, emerging trends and correlations.
3. **Outputs are only the `global flows` HTML and PDF.** Do not build the separate Horizontal Broking Report.
4. **The HTML must be one self-contained file** (inline CSS, SVG and minimal JS; no external fonts, scripts, images or CDN) that Priyank can paste into his GitHub website and see render exactly as in the artifact. Verify a standalone render (open the committed file with `file://` in headless Chromium and screenshot every slide) before publishing.

## Standing rule added 21 Dec 2026 (Priyank): Trackinsight refresh is a mandatory step
1. Every run, BEFORE building slide 4, pull the live Trackinsight global ETF flows panel (www.trackinsight.com, home "Global ETF flows") for BOTH the 1W and 1M views and, where reachable, the inflow and outflow tabs. Never reuse an earlier run's panel without saying so.
2. Put the panel's own "as of" date on the slide. If that date is older than the last trading day, state it in the slide and in the chat summary ("Trackinsight not refreshed: <reason>").
3. If the page cannot be reached or the numbers do not change after toggling, say so in the first line of the reply and ask Priyank for what is needed (for example allowing the host in the environment network settings). Do not silently carry old numbers.
4. Do not answer the site's investor-type pop-up on Priyank's behalf; read the panel behind it or report that it blocks.
5. Log the panel date used in `theme_ledger.md` under "As of".
