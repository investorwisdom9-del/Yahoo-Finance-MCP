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
