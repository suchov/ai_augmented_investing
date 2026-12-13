# 03 — Sourcing & Screening Specification

- **Status:** Draft v1.0
- **Date:** 2026-12-13
- **Depends on:** [`specs/00_overview.md`](00_overview.md), [`specs/01_data_state.md`](01_data_state.md), Module 02 (EODHD + Web Scrapers)
- **Feeds into:** Module 04 (AI Deep-Read & Valuation), Module 06 (Daily Digest), `journal/inbox.md`

---

## 1. Purpose

Build a multi-channel, source-tagged idea generation funnel that systematically scans global small/mid-cap equities ($50M–$5B across US, Canada/TSXV, UK/LSE/AIM, EU/Warsaw GPW) and surfaces **20–50 high-probability candidates**, then ranks the **top ~5 per day** for deeper review—without ever filtering out high-reinvestment compounders or letting previously rejected tickers waste time.

### Core Rules
1. **Every candidate carries a `source_channel` tag** (`screener_a`, `screener_b`, `fast_grower`, `13f`, `event`, `fund_letter`, `vic`, `manual`) so Module 08 can measure which channel actually produces winners.
2. **All screening math runs deterministically in Python** over EODHD fundamentals/prices and scraped web feeds (no PDF parsing, no LLM guessing numbers).
3. **Rule #0 Pre-Filter:** Before proposing any candidate, cross-check `journal/portfolio/`, `journal/watchlist/`, and `journal/decisions.md`:
   - Already owned → suppress from "new candidates" (route changes to Module 05 Monitoring).
   - Previously `PASS` with an unmet `revisit_if` condition → suppress and log reason.
   - Previously `PASS` whose numeric `revisit_if` condition *now fires* → promote with flag `REVISIT_TRIGGERED`.

---

## 2. Four Sourcing Channels

### Channel 1 — Quantitative Market Screeners (EODHD Primary)
Configured declaratively in `config/screeners.yaml` (never hardcoded in Python).

#### Universe Filter (Applied First)
- Exchanges: `US` (NYSE/NASDAQ), `TO`/`V` (Canada TSX/TSXV), `LSE` (UK Main/AIM), `AS`/`PA`/`XETRA`/`WAR` (EU + Warsaw GPW).
- Market cap: `$50M – $5B` (converted to USD via EODHD FX rates; configurable override to allow large-cap dislocations on watchlist/event channels).
- Exclusions: blank-check/SPACs, ETFs, closed-end funds, illiquid shells (e.g., 30-day average daily dollar volume `< $100k`).

#### Screener A — Cash-Cow Quality
Targets mature, cash-generative compounders trading at reasonable FCF yields:
- `roic_ltm > 15%`
- `gross_margin_ltm > 40%`
- `fcf_yield > 6%` (FCF / Market Cap)
- `net_debt_to_ebitda < 2.5` (skipped for financials; replaced by ROE > 12% & equity/assets floor)
- `insider_ownership > 10%` (soft bonus or hard filter per config, since non-US EODHD insider fields can be sparse — missing field flagged as `unverified`, not silently zeroed)
- Positive net share reduction (buybacks: `shares_3y_change < 0%`) as ranking boost or filter.

#### Screener B — Reinvestment Machine
Ensures high-reinvestment compounders (low current FCF yield due to Growth CapEx) are not dropped:
- `roic_ltm > 18%`
- `revenue_cagr_3y > 12%`
- `gross_margin_trend` stable or expanding (`gm_ltm >= gm_3y_avg - 150 bps`)
- `pe_ttm < 22` (positive earnings required; ignores low FCF yield)
- `insider_ownership > 10%` (same sparse-data handling as Screener A).

#### Screener C — Fast Growers (10-Year Durability Overlay)
Secondary quality screen applied to the merged pool from Screeners A & B (and optional full-market weekly run):
- `revenue_cagr_5y > 10%` and `fcf_cagr_5y > 10%` (or Owner Earnings CAGR > 10% for reinvestors)
- `roic_10y_median >= 15%` with `roic_10y_min >= 10%` (proves durable economics, not one-year peak)
- `gross_margin_10y_std <= 300 bps` (margin stability / pricing power proxy)
- `fcf_conversion_5y >= 0.80` (`FCF / Net Income`, or `Owner Earnings / Net Income >= 0.80` for reinvestors)
- Reasonable leverage (`net_debt_to_ebitda < 2.5`, interest coverage `> 5x`).

### Channel 2 — Trusted Investors (13F / Dataroma Web Scraper)
- Scrapes curated superinvestor portfolios (configurable list of fund managers in `config/screeners.yaml`, e.g., Dataroma HTML pages and SEC EDGAR 13F-HR XML/HTML tables).
- Signals tracked: **new positions**, **adds ≥ 25%**, and **cluster buys** (≥ 2 tracked investors buying the same ticker in the same quarter).
- **Mandatory caveat tag:** automatically attaches `caveat: "US longs only; ~45-day filing lag — idea source only, never a buy signal"`.

### Channel 3 — Temporary-Cheapness Events (Web + EODHD Event Scanner)
Detects situations where forced selling or temporary fear may create mispricing around an intact business:
- **Drawdown-on-Quality Trigger:** stock down `≥ 30%` from 52-week high **AND** passes minimum quality floor (`roic_5y_median >= 15%`, `gross_margin >= 35%`, `net_debt_to_ebitda < 2.5`).
- **Corporate Events (scraped from EODHD news/splits/events + SEC EDGAR 8-K / Form 10 / Schedule 13D web feeds):**
  - Spin-offs (`Form 10` / `10-12B` filings)
  - Activist stakes (`SC 13D` filings)
  - Cluster insider buying (≥ 2 distinct insiders open-market buys in 30 days via EODHD insiders / SEC Form 4)
  - Massive buybacks (announced authorization `≥ 10%` of market cap)
  - Index deletions, regulatory headlines, litigation, post-bankruptcy exits.

### Channel 4 — Manual & Qualitative Idea Sources
- `journal/inbox.md` entries captured in <30 seconds during reading/research.
- Optional web scrapers/RSS feeds for public Value Investors Club (VIC) writeup titles/tickers and quarterly fund letters (HTML/web posts, no PDF requirement).

---

## 3. Funnel Deduplication, Quality Scoring & Ranking

1. **Merge & Deduplicate:** Resolve all raw hits through `TickerRegistry` (`src/state/registry.py`) into canonical `ticker_id`s. If a ticker appears in multiple channels (e.g., `screener_a` + `13f` + `drawdown`), keep **all** `source_channels` and boost priority.
2. **Deterministic Composite Score (0–100):**
   - **Durability (35 pts):** 10-yr median ROIC, ROIC floor stability, 10-yr gross margin stability.
   - **Capital Efficiency & Growth (25 pts):** 3–5 yr Revenue/Owner Earnings CAGR, ROIIC vs. base ROIC, buyback yield / share count reduction.
   - **Balance Sheet & Alignment (15 pts):** Net Debt / EBITDA headroom, interest coverage, insider ownership / recent open-market buying.
   - **Valuation Dislocation (25 pts):** Discount to own 5–10 yr median EV/EBITDA & P/E (percentile rank) + FCF/Owner Earnings yield vs. `BRK.B` implied return hurdle.
3. **Output Pool:**
   - Full deduplicated shortlist (target **20–50 names**) saved to `data/computed/screener_YYYY-MM-DD.json`.
   - **Top N (default 5)** newly surfaced or newly triggered candidates queued for Module 04 AI Deep-Read and Module 06 Daily Digest Section 2.

---

## 4. Configuration Schema (`config/screeners.yaml`)

```yaml
version: 1
universe:
  exchanges: ["US", "TO", "V", "LSE", "AS", "PA", "XETRA", "WAR"]
  market_cap_usd_min: 50_000_000
  market_cap_usd_max: 5_000_000_000
  min_avg_daily_volume_usd: 100_000

screener_a_cash_cow:
  roic_min: 0.15
  gross_margin_min: 0.40
  fcf_yield_min: 0.06
  net_debt_to_ebitda_max: 2.5
  insider_ownership_min: 0.10
  require_buybacks: false   # false = ranking boost; true = hard filter

screener_b_reinvestor:
  roic_min: 0.18
  revenue_cagr_3y_min: 0.12
  gross_margin_max_drop_bps: 150
  pe_max: 22.0
  insider_ownership_min: 0.10

quality_10y_overlay:
  roic_median_min: 0.15
  roic_min_floor: 0.10
  gross_margin_std_max_bps: 300
  fcf_or_oe_conversion_min: 0.80

events:
  drawdown_from_52w_high_min: 0.30
  cluster_insider_buys_min_count: 2
  cluster_insider_window_days: 30
  buyback_pct_mcap_min: 0.10

superinvestors_13f:
  tracked_managers: []      # populate CIKs / Dataroma manager slugs

output:
  shortlist_max: 50
  daily_digest_top_n: 5
```

---

## 5. Python Package Interface (`src/screener/`)

| Module | Public Functions | Responsibility |
|---|---|---|
| `src/screener/quant.py` | `run_screener_a()`, `run_screener_b()`, `apply_quality_10y_filter()` | EODHD Screener API + local deterministic multi-year filtering. |
| `src/screener/investors_13f.py` | `fetch_13f_signals()` | Scrapes Dataroma / SEC EDGAR 13F-HR XML tables for tracked managers. |
| `src/screener/events.py` | `scan_drawdowns()`, `scan_edgar_events()`, `scan_insider_clusters()` | Special-situation & temporary-cheapness detection. |
| `src/screener/funnel.py` | `run_sourcing_funnel(as_of_date) -> FunnelResult` | Merges channels, applies Rule #0 journal filtering, computes composite scores, writes `data/computed/screener_YYYY-MM-DD.json`. |

---

## 6. Acceptance Criteria

- [ ] Running `python3 -m src.screener.funnel --dry-run` on offline EODHD + scraped fixtures returns deduplicated candidates with `source_channels`, deterministic scores, and zero API/LLM calls.
- [ ] A high-reinvestment compounder with `2%` FCF yield, `22%` ROIC, `16%` 3-yr revenue CAGR, and `18x` P/E passes **Screener B** even though it fails Screener A.
- [ ] A previously `PASS`ed ticker in `journal/decisions.md` is suppressed unless its `revisit_if` condition is met (in which case it is surfaced with `REVISIT_TRIGGERED`).
- [ ] Owned tickers in `journal/portfolio/` never appear in "New candidates proposed."
- [ ] Missing non-US insider ownership data does not silently crash or falsely score as 0%; it is tagged `insider_data_missing: true`.
