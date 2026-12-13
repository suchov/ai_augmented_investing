# 05 — Monitoring & Price Triggers Specification

- **Status:** Draft v1.0
- **Date:** 2026-12-13
- **Depends on:** [`specs/00_overview.md`](00_overview.md), [`specs/01_data_state.md`](01_data_state.md), Module 02 (EODHD + Web Scrapers), Module 04 (Computed Metrics)
- **Consumed by:** Module 06 (Daily Digest), Module 07 (Pre-Buy Gate / Sell-Hold Review)

---

## 1. Purpose

Continuously watch every company in **`journal/watchlist/`** (candidates) and **`journal/portfolio/`** (owned positions) so the human never has to check stock tickers manually or rely on willpower. Silent when nothing matters; loud and specific when a price trigger, valuation band, kill criterion, catalyst, filing, or insider signal fires.

### Core Rules
1. **Explicit Silence:** Every monitored ticker is checked and classified as either `ALERT` or `NO_CHANGE` (so the Daily Digest explicitly lists checked tickers with nothing to report).
2. **Dual Price Trigger Discipline (Anti-Value-Trap):** A watchlist buy trigger should show **both**:
   - Current price vs. our fixed `action_price` / `0.70 × weighted_iv` (fundamental anchor), **and**
   - Current valuation multiple vs. the stock's own 5–10 year historical range (historical context). History alone never triggers a buy if fundamentals deteriorated.
3. **Kill Criteria Are First-Class:** For owned positions, every structured numeric kill criterion in `journal/portfolio/<TICKER_ID>.md` is evaluated automatically against fresh EODHD/computed metrics; any fired trigger queues a mandatory **Sell / Hold Review** in the Daily Digest.
4. **No Noise:** Deduplicate news and filing alerts using a local seen-state log (`data/computed/monitor_state.json`) so the same headline or 10-Q is never re-alerted on consecutive days.

---

## 2. Monitored Scope & Alert Types

### 2.1 Watchlist Candidates (`journal/watchlist/*.md` where `status in ["active", "parked"]`)

| Alert Type | Trigger Condition | Severity | Digest Action |
|---|---|---|---|
| `ACTION_PRICE_HIT` | `price <= action_price` | **HIGH** | Add to Digest Section 1 (`Needs your decision`: Pre-Buy Gate) |
| `ACTION_PRICE_APPROACHING` | `action_price < price <= action_price * 1.05` (within 5%) | **MEDIUM** | Digest Section 3 (Watchlist) |
| `HISTORICAL_VALUATION_LOW` | Configured multiple (e.g. `ev_ebitda`, `pe_ttm`) ≤ `historical_percentile_max` (default 20th pct) **AND** price ≤ `weighted_iv` | **MEDIUM** | Digest Section 3 |
| `BIG_PRICE_MOVE` | 1-day move `|Δ| >= 7%` or 5-day move `|Δ| >= 12%` | **MEDIUM** | Digest Section 3 + link recent news/filings |
| `CATALYST_UPCOMING` | `next_catalyst.date` within 14 days (or overdue) | **INFO / MEDIUM** | Digest Section 3 (overdue catalyst flagged to update note) |
| `NEW_FILING` | New 10-K / 10-Q / 8-K / 20-F / IR earnings release detected by scraper | **MEDIUM** | Digest Section 3 + optional trigger for Module 04 update |
| `INSIDER_ACTIVITY` | Open-market cluster buying (≥ 2 insiders) or heavy selling (`> $1M` or ≥ 3 insiders in 30d) | **MEDIUM** | Digest Section 3 |
| `WATCHLIST_KILL_HIT` | Numeric `kill_criteria` breached on a watchlist name | **MEDIUM** | Digest Section 3 (suggest moving status → `passed` + `decisions.md`) |

### 2.2 Owned Positions (`journal/portfolio/*.md` where `status == "owned"`)

| Alert Type | Trigger Condition | Severity | Digest Action |
|---|---|---|---|
| `KILL_CRITERION_FIRED` | Any numeric `kill_criteria` breached for `consecutive_periods` | **CRITICAL** | Digest Section 1 (`Needs your decision`: Sell/Hold Review, default `EXIT`) |
| `KILL_CRITERION_WARNING` | Metric within 10% of kill threshold (warning buffer) | **HIGH** | Digest Section 4 (Owned alerts) |
| `TRIM_PRICE_HIT` | `price >= trim_above` (or `price > fair_value.bull`) | **HIGH** | Digest Section 1 (`Needs your decision`: Sell/Hold Review — `TRIM` check) |
| `DEEP_DISCOUNT_ADD` | `price <= 0.70 * fair_value.weighted` AND no kill criterion fired | **MEDIUM** | Digest Section 4 (potential add opportunity if thesis intact) |
| `MATERIAL_EVENT` | New earnings release, 8-K (guidance/M&A/exec departure), or `|1d move| >= 7%` | **HIGH** | Digest Section 1 or 4 |
| `SCHEDULED_REVIEW_DUE` | Last review in `Review log` > 90 days ago OR `next_catalyst.date` passed | **MEDIUM** | Digest Section 1 (`Needs your decision`: quarterly Sell/Hold Review) |
| `SHORT_INTEREST_SPIKE` | Short interest % of float jumped ≥ 30% MoM (where EODHD provides it) | **MEDIUM** | Digest Section 4 |

---

## 3. Kill Criteria Evaluation Engine (`src/monitor/kill_criteria.py`)

Evaluates structured `kill_criteria` items from YAML frontmatter (`specs/01_data_state.md` Section 5.2):

- **Supported operators:** `lt`, `lte`, `gt`, `gte`.
- **Supported metric keys** (mapped directly to `data/computed/<TICKER_ID>_metrics.json`):
  - `roic_ltm`, `roiic_3y`, `roiic_5y`, `revenue_yoy_growth`, `gross_margin_ltm`, `gross_margin_yoy_bps`, `ebitda_margin`, `fcf_conversion`, `net_debt_to_ebitda`, `interest_coverage`, `pe_ttm`, `pb_ratio`.
- **Consecutive periods check:** inspects quarterly/annual series in `metrics.json` to verify whether the breach held for `consecutive_periods` (e.g., `ROIIC < 10%` two years in a row).
- **Warning band:** if not yet breached, checks whether the value is within `10%` of the threshold (relative) and marks `status: warning`.
- **Qualitative criteria:** never silently marked `ok` when a new filing/earnings event arrives — surfaced as `needs_human_check` whenever a new primary filing is scraped for that ticker.
- **State update:** updates `current_value`, `last_checked`, and `status` in memory for the digest; optionally writes updated `current_value` / `last_checked` back to `journal/portfolio/<TICKER_ID>.md` only when `--update-metrics` is enabled (never alters human prose or decision statuses).

---

## 4. Relative-to-History Valuation Tracker

To implement Step 3 of `README.md` (*"below own historical valuation range AND below our fair value"*):
- Using EODHD historical daily prices + historical quarterly/annual EPS, EBITDA, FCF, and Book Value, compute 5-year (and 10-year where available) trailing valuation series:
  - `P/E (TTM)`
  - `EV / EBITDA`
  - `P / FCF` (or `P / Owner Earnings`)
  - `P / B` (for financials)
- Calculate current percentile (`0–100`) within the ticker's own history.
- Output concise line for Digest: e.g., `EV/EBITDA 11.4x (12th pct of 5y range 10.2x–19.8x); price $40.50 vs action $41.00 (-1.2%)`.

---

## 5. Change-Detection & Deduplication State (`data/computed/monitor_state.json`)

Tracks last-seen artifacts per ticker to keep daily digests signal-dense:
```json
{
  "BSX": {
    "last_checked_utc": "2026-12-13T07:30:00Z",
    "last_price": 45.10,
    "seen_filing_ids": ["0000885725-26-000014"],
    "seen_news_hashes": ["sha256:..."],
    "seen_insider_tx_ids": ["..."],
    "last_alert_fingerprints": {
      "ACTION_PRICE_HIT": null
    }
  }
}
```
- **Cooldown rule:** An identical persistent price alert (e.g., `ACTION_PRICE_HIT` while still waiting for human review) repeats in Section 1 (`Needs your decision`) until resolved, while informational news/filing alerts fire **once** per unique `filing_id` / `news_hash`.

---

## 6. Python Package Interface (`src/monitor/`)

| Module | Public Functions | Responsibility |
|---|---|---|
| `src/monitor/prices.py` | `check_price_triggers(item, metrics)` | Normalized price vs. `action_price`, `trim_above`, `fair_value`, 1d/5d moves, and historical valuation percentile. |
| `src/monitor/kill_criteria.py` | `evaluate_kill_criteria(item, metrics)` | Evaluates numeric rules, consecutive periods, warning bands, and qualitative filing triggers. |
| `src/monitor/events.py` | `check_new_filings()`, `check_insiders()`, `check_catalysts()`, `check_material_news()` | Diffs fresh EODHD/scraped feeds against `monitor_state.json`. |
| `src/monitor/runner.py` | `run_monitor(as_of_date) -> MonitorReport` | Runs all checks across `journal/watchlist/` and `journal/portfolio/` with per-ticker error isolation (one broken API call never aborts the run). |

### Output Data Contract (`MonitorReport`)
```json
{
  "as_of_date": "2026-12-13",
  "generated_at_utc": "2026-12-13T07:35:00Z",
  "decision_queue": [
    { "ticker_id": "BSX", "action": "pre_buy_gate", "severity": "HIGH", "reason": "Price $40.50 <= action_price $41.00 (12th pct 5y EV/EBITDA)" }
  ],
  "watchlist_updates": [],
  "portfolio_alerts": [],
  "no_change_tickers": ["ADM", "AXP", "HRMY", "KSPI", "PGR"],
  "errors": []
}
```

---

## 7. Acceptance Criteria

- [ ] UK pence (`GBX`) quotes like `ADM.LSE` (`3588.0`) are normalized via `quote_unit_multiplier: 0.01` → `35.88 GBP` before comparing to `action_price` and `fair_value`.
- [ ] A fired numeric kill criterion on an owned ticker automatically emits a `CRITICAL` decision-queue item recommending a Sell/Hold Review.
- [ ] Re-running `python3 -m src.monitor.runner` twice on the same day with unchanged data does not emit duplicate news or filing alerts.
- [ ] If EODHD fails for one ticker, the other tickers still finish cleanly and the failure is captured in `MonitorReport.errors`.
- [ ] Unit tests cover every alert type, consecutive-period kill criteria, warning bands, and explicit `no_change_tickers`.
