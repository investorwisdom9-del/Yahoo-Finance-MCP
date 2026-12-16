# KI Capital Weekly India Pulse: report spec as finalised in Edition #1 (16 Dec 2026)

Read this together with protocols/india-mcap-to-gdp.md before every `Report` run.

## Deck (7 slides, 16:9, KI Capital design; user asked for the 7th, spec cap is otherwise 6)
1. Verdict + Market Cap/GDP gauge (bands <75, 75-100, 100-120, >120 are KI judgement) + KPI strip + six signal gauge cards + weekly timeline.
2. Breadth engine: four pass/fail tests (thrust 2:1, washout <35% above 20D, base >45% above 200D, 52W regime flip +30%) + 20D/200D line chart + up/down 4% bars.
3. Cap-tier heatmap 1W to 5Y with micro-minus-Nifty spread, industry status bar, RS risers/fallers, index RS change.
4. Rotation quadrant + 3-filter gate grid. Gate 2 uses StockScans Market Scans 12Q industry earnings rank of 251 (user sends screenshots; rank only).
5. Stock ideas: bullish stealth, bearish distribution, mean-reversion (market cap >= Rs 3,000-5,000 cr; profit YoY and 3Y CAGR as 12Q proxy).
6. Management tone by sector from StockScans Concall Scans (Result Quality, Mgmt Sentiment) for all companies above Rs 1.09 lakh cr market cap (about 94 of top 100).
7. Flows (FII vs DII weekly), leverage/macro table, connected dots, THE INVERSION.

## Style rules
- Reader speed over data volume: gauges, PASS/FAIL chips, colour heat, one-line reads.
- Never name MCP sources in the deck. Name websites (TipSheet, StockScans web pages). Footer: "Data: exchange and market-data feeds, official national accounts, StockScans web pages (Concall Scans, Market Scans), TipSheet (tipsheet.markets)".
- Deliver PDF and HTML both, plus artifact; commit ledger + reports/ (no AI trailer per AGENTS.md).

## Data recipes
- Breadth/regime: StockScans getMarketBreadth (13 weekly rows only). 52W highs/lows and A/D history beyond 13 weeks: not available from MCPs; dashboard website needs login (parked by user). NSE bhavcopy get_market_breadth(date) gives all-stock A/D back 2+ years.
- Cap-tier 3Y/5Y: StockScans getPriceReturns. Industry RS: getSectorStrength.
- Stock screens: StockScans screenStocks / Mcapital screen_stocks.
- Concall ratings: Browser pane on stockscans.in/concall-scans; Filters > Market Capitalization >= 109000 > Run > Load More; parse text. Do not call the site API directly; do not load the unfiltered list (caps at 1000 rows, rate limits).
- Mcap/GDP: see protocols/india-mcap-to-gdp.md (Mcapital numerator fallback).
- Flows: Tapetide get_fii_dii_flows, get_india_vix; macro via TipSheet.

## Parked / open
- Peer-country mcap/GDP (MacroMicro blocked by Cloudflare): dropped.
- 52W high/low and A/D 52/104-week charts: parked.
- Industry 6Q earnings, delivery %: N/A.
