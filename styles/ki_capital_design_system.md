# KI Capital Visual Design System (A4 Landscape Edition)

Reusable spec for every `global flows` HTML report. Reference implementation: `reports/2026-12-16-ki-capital-global-flows.html`.

## Page
- `@page { size: A4 landscape; margin: 8mm; }`, page max-width 1400px, one `<section class="page">` per A4 page (3 pages), `page-break-after: always`.
- Canvas `#FFFFFF` on backdrop `#F3F4F6`; border `1px solid #D1D5DB`; subtle shadow `0 1px 4px rgba(15,23,42,.10)`.
- On screen, page buttons (Page 1 / 2 / 3 / All) toggle sections; `beforeprint` shows all pages.

## Palette
- Navy `#0B1F3A` (headings, table headers, masthead rule); amber `#B45309` (brand mark, module numbers, mega-theme rule).
- Positive `#047857`, negative `#B91C1C`; diverging heatmap uses these at up to 55% alpha, scaled per period (1D 2%, 1W 6%, 1M 10%, 3M/6M 25%, 1Y 30%).
- Slate `#64748B` / `#F1F5F9` for data-coverage notes; warm amber `#FFFBEB` with `#F59E0B` border and `#B45309` left rule for THE INVERSION.
- Inflow box `#ECFDF5`/`#6EE7B7`; outflow box `#FEF2F2`/`#FCA5A5`.

## Type and layout
- System sans stack, 11px body, 10px tables, 9px footers. Module headings: uppercase 12.5px navy with 4px amber left rule.
- Page 1: 4-tile KPI strip, 3-column executive synthesis, `2.35fr : 1fr` scoreboard + anchors, cohort flow table, inflow/outflow boxes.
- Page 2: Module 4 five-column table, forward-bets callout, source-coverage callout, Module 5 three-column lifecycle radar.
- Page 3: Module 6 `1fr : 1fr` banks vs investors, Module 7 `2.35fr : 1fr` synthesis + range rails vs Inversion + coverage notes.

## Charts
- Inline return bars: 90x9 SVG, centre line, scale +/-30%.
- Range rails: SVG 0-100 track with shaded zones and an amber marker. Every rail states its scale and the sourced threshold it uses; never present a rail as a historical percentile unless a history series was pulled.

## Tags
`HARD FLOW` (verified ETF/13F/FII/EPFR flow), `VIEW` (manager or house opinion), `N/A` (not verified). Hard flows and opinions are never mixed in one cell without a tag.

## Visual-first rules (added 16 Dec 2026, v2 edition)
- Target: a complete read in about 10 minutes. Prefer a chart, bar, heat cell or tag over a sentence; module prose is capped at short headline bullets.
- Scoreboard columns: Last, all-time high (with date), vs-ATH gap (text plus red bar, scale 0 to 50%), trend word with arrow (rule printed under the table), 1D to 1Y heat cells, one-line catalyst. Unverified ATHs show N/A; derived values are starred.
- Module 3 charts: US ETF flow diverging bars; Trackinsight 1W and 1M panels (asset class, theme, sector, commodity, fixed income) with global stats; India FII vs DII weekly and monthly grouped bars; small cohort table.
- Module 4 table carries Flow / Price / Manager conviction dots (0 to 3, analyst judgement). Module 5 adds crowded-trade bars. Module 6 uses target bar charts against the current index level.
- Module 5B "Movers & News Radar": 12 to 14 cards (move size, one-line cause, source and date), colour-coded up, down or policy and macro.


## Format update (16 Dec 2026, v3): 16:9 landscape slides, no tabs
- Output is a deck of fixed 1600 x 900 px (16:9) landscape slides stacked vertically, like a PDF. **No page tabs or "All pages" button.** The page scales to fit the window; `@page { size: 1600px 900px; margin: 0 }` with one slide per printed page and a PDF export alongside the HTML (`reports/YYYY-MM-DD-ki-capital-global-flows.pdf`).
- Seven slides: (1) Module 1 + continent scoreboard with ATH, trend word and arrow; (2) emerging and Asia-Pacific table with COMMENT boxes; (3) Module 3 flow map (US ETF bars, Trackinsight 1W and 1M, India FII/DII bars, cohort table, in/out boxes); (4) Module 4 themes; (5) Module 5 radar plus Movers & News cards; (6) Module 6 verdicts; (7) Module 7 synthesis, range rails, The Inversion, coverage notes.
- Fonts: base 12.5px, tables 11.5px; each slide has a masthead, a "Page n of 7" meta and a footer; content must stay above the footer (check overflow at 872px).
- **Nifty 500 is dropped** everywhere; Nifty 50 is the India index.
- **Emerging and Asia-Pacific table (Module 2B):** country ETFs in USD (1D, 1W, 1M, 3M, 6M, YTD, 1Y) with trend word; rows grouped Asia-Pacific, EMEA, Latin America, Aggregates. Abnormal rule: |1W| >= 8% or |3M| >= 20% gets a row highlight, a "COMMENT" flag and an amber comment box on the right (verified cause, or "cause not verified"). A large positive divergence (for example India) gets a green box.

## Update 17 Dec 2026: slide cap and portability
- Maximum 7 slides per report (fewer on thin days); the library scorecard slide counts toward the cap.
- Deliverables: one self-contained HTML (inline CSS/SVG, system fonts only, no external resources) plus the PDF. No horizontal broking report.
- The HTML is meant to be pasted into a GitHub website: keep it a single complete document that renders identically standalone; verify via `file://` render of every slide.
