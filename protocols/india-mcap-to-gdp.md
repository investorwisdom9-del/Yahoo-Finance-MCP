> **Implementation note (added 16 Dec 2026):** The NSE tools connected so far expose no total-market-cap field (only index levels and breadth). Until one does, use the Mcapital total listed market cap (all NSE and BSE listed companies, in Rs crore) as the numerator and label it so. The MoSPI NAS denominator works as written (base 2022-23, current prices, quarterly). 16 Dec 2026 result: 4,44,82,811 / 3,63,61,056 = 122.34%.

# INDIA MARKET CAP-TO-GDP (BUFFETT INDICATOR) — NSE MCP + MOSPI MCP PROTOCOL

## 1. TRIGGER & OBJECTIVE
- **Trigger Phrase:** `Buffett Indicator`, `India Mcap to GDP`, or `Macro Valuation`
- **Objective:** Calculate India's institutional Market Cap-to-GDP ratio strictly in domestic currency (**INR / ₹ Crore**) by combining live/latest NSE total market capitalization from **NSE MCP** with trailing 4-quarter (or latest FY) Nominal GDP at Current Prices from **MoSPI MCP**.

---

## 2. MCP TOOL ROUTING & EXTRACTION RULES

### Step A: Numerator — NSE Total Market Capitalisation (`NSE MCP`)
1. Call the **NSE MCP** tool for market turnover / market capitalization / equity market snapshot (e.g., `get_market_turnover`, `get_market_status`, or `get_index_quote` / market cap summary endpoint).
2. Extract **Total NSE Market Capitalisation** (all listed equities on NSE Capital Market segment).
3. **Unit Normalization:** Convert the extracted figure strictly into **₹ Crore** (`1 Lakh Crore = 100,000 Crore`). Record the exact date and timestamp of the NSE snapshot.
4. *Fallback Rule:* If NSE MCP returns market cap in `₹ Lakhs` or `₹ Rupees`, divide by `100` or `10,000,000` respectively before computing. Never mix USD and INR figures.

### Step B: Denominator — Nominal GDP (`MoSPI MCP`)
1. Call the **MoSPI MCP** tool (National Accounts Statistics / NAS / Quarterly GDP dataset).
2. Filter strictly for:
   - **Metric:** `GDP at Current Prices` (**Nominal GDP** — *strictly exclude* "GDP at Constant Prices" / Real GDP).
   - **Frequency:** `Quarterly` (preferred for trailing 4-quarter TTM sum) or `Annual` (latest Full Financial Year / Second Advance Estimate / Provisional Estimate).
3. **Trailing 4-Quarter (TTM) Aggregation:**
   - Retrieve the **4 most recent reported quarters** (e.g., Q3 FY26, Q4 FY26, Q1 FY27, Q2 FY27).
   - Sum the 4 quarterly Nominal GDP values in **₹ Crore** to build the **TTM Nominal GDP Denominator**.
   - *Fallback Rule:* If quarterly series is unavailable in the active MoSPI tool call, use the latest reported Annual Nominal GDP (in ₹ Crore) and explicitly label the denominator as `Annual FY` instead of `TTM 4Q`.

---

## 3. CALCULATION & REGIME CLASSIFICATION

### Formula
India Mcap-to-GDP Ratio (%) = (NSE Total Market Cap (₹ Cr) / MoSPI TTM Nominal GDP (₹ Cr)) × 100

### Valuation Regime Tiers (India Domestic Equity Benchmarks)
- 🟢 **Undervalued / Attractive (`< 85%`):** Below India's 15-year structural median (~85%–90%). High margin of safety.
- 🟡 **Fair Value / Neutral (`85% – 105%`):** Aligned with post-2015 formalization and financialization baseline.
- 🟠 **Moderately Overvalued (`105% – 130%`):** Above historical mean; requires strong corporate earnings growth (PAT/GDP expansion) to sustain.
- 🔴 **Stretched / Frothy (`> 130%`):** Historically elevated territory; vulnerable to multiple compression if earnings or liquidity slow.

---

## 4. REQUIRED OUTPUT FORMAT

### 📊 India Market Cap-to-GDP Snapshot (`[DD-MMM-YYYY]`)
> **Verdict:** **[XX.XX]%** — **[Regime Emoji + Tier Label]** *(e.g., 🔴 Stretched / Frothy)*

| Component | Source MCP | Exact Value (₹ Cr) | Value (₹ Lakh Cr) | Reference Period / As-Of Date |
| :--- | :--- | :--- | :--- | :--- |
| **NSE Total Market Cap** | `NSE MCP` | ₹ [X,XX,XX,XXX] Cr | ₹ [XXX.XX] L Cr | [DD-MMM-YYYY EOD/Live] |
| **Nominal GDP (TTM 4Q)** | `MoSPI MCP` | ₹ [X,XX,XX,XXX] Cr | ₹ [XXX.XX] L Cr | [Q_ FY__ to Q_ FY__] |
| **Mcap / GDP Ratio** | **Computed** | **[XX.XX]%** | — | **INR / INR Basis** |

### 🧮 Quarterly Nominal GDP Breakdown (MoSPI Denominator Audit)
- **Q1 (`[Quarter/FY]`):** ₹ [XX,XX,XXX] Cr
- **Q2 (`[Quarter/FY]`):** ₹ [XX,XX,XXX] Cr
- **Q3 (`[Quarter/FY]`):** ₹ [XX,XX,XXX] Cr
- **Q4 (`[Quarter/FY]`):** ₹ [XX,XX,XXX] Cr
- **Sum (TTM Nominal GDP):** **₹ [X,XX,XX,XXX] Cr**

### 💡 Institutional Context & Caveats
1. **NSE vs. BSE Coverage:** NSE covers ~2,500+ actively traded companies (~97%+ of India's free-float/traded market cap), whereas BSE-based ratios include ~4,000+ listed entities and typically read ~1%–2% higher.
2. **Denominator Lag:** Market cap updates daily while MoSPI releases quarterly GDP with a ~2-month lag; rapid mid-quarter equity rallies temporarily inflate the ratio until the next quarterly GDP print catches up.
3. **Structural Shift:** Higher domestic SIP flows, formalization of the economy, and new-age/PSU listings have shifted India's structural median upward compared to pre-2014 averages (~75%–80%).

---

## 5. STRICT EXECUTION GUARDRAILS
- **Never guess or hardcode** either NSE Market Cap or MoSPI GDP; always fetch live via the two MCP connectors.
- **Never use Real GDP** (Constant Prices); verify the MoSPI series explicitly states **Current Prices**.
- **Show exact unit conversions** in the audit table so any discrepancy between `₹ Crore` and `₹ Lakh Crore` is immediately visible.
