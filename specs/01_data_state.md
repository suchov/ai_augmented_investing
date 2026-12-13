# 01 — Core Data & State Schema Specification

- **Status:** Draft v1.0
- **Date:** 2026-12-13
- **Depends on:** [`specs/00_overview.md`](00_overview.md)
- **Consumed by:** All downstream modules (`02`–`08`)

---

## 1. Purpose & Design Rules

This module defines the **canonical file layout, data schemas, ticker identity rules, caching layout, and Python access interface** for the entire repository. Every other module reads and writes state exclusively through these contracts.

### Core Rules
1. **No PDF Pipeline.** Live modules do **not** ingest, parse, or depend on PDF files. All external data originates from:
   - **EODHD API** (primary structured source for prices, financials, fundamentals, corporate actions, insiders, and news).
   - **Web Scraping / Structured Web Endpoints** (HTML/JSON/XBRL filings such as SEC EDGAR, company IR pages, earnings transcripts, 13F/Dataroma, and special-situation feeds).
   - *Note:* Existing files in `research/reports/` are treated as a frozen historical archive and are ignored by live automation.
2. **YAML Frontmatter + Markdown Body.** Every machine-read Markdown record (`watchlist`, `portfolio`, `decisions/` protocols) stores structured fields in YAML frontmatter for deterministic Python parsing, while keeping human-readable prose in the Markdown body.
3. **Git-Tracked Public State vs. Git-Ignored Private/Cache State.**
   - Thesis, valuation models, kill criteria, analyses, and decision logic are **Git-tracked**.
   - Raw API responses, scraped web snapshots, and computed intermediates live in **`data/` (Git-ignored)**.
   - Share counts, cost basis, account balances, broker details, and P&L live strictly in **`my_portfolio/` (Git-ignored)**.
4. **Atomic Writes & Append-Only Histories.** Writes use write-to-temp-then-rename to avoid corrupted files. Analysis and observation logs are append-only (newest dated entry on top).

---

## 2. Repository Directory Layout

```text
ai_augmented_investing/
├── .agents/skills/journal/SKILL.md     # Git-tracked: Antigravity interactive journal skill
├── config/                             # Git-tracked: machine-readable configuration
│   ├── ips.yaml                        # IPS parameters, hurdle rates, BRK.B benchmark config
│   ├── tickers.yaml                    # Canonical ticker registry & alias/exchange mapping
│   ├── pre_buy_checklist.yaml          # Pre-buy gate questions & cooling-off rules
│   ├── review_checklist.yaml           # Sell/hold review questions & statuses
│   └── screeners.yaml                  # Screener A / B / 10-yr thresholds (Module 03)
├── journal/                            # Git-tracked: human decision brain (NO dollar/share amounts)
│   ├── investment_policy.md            # Human-readable Investment Policy Statement
│   ├── inbox.md                        # Fast raw idea capture (one line per idea)
│   ├── decisions.md                    # Master decision log (buy / sell / trim / pass / hold_review)
│   ├── watchlist/
│   │   ├── _TEMPLATE.md
│   │   └── <TICKER_ID>.md              # Candidates waiting for price/catalyst
│   └── portfolio/
│       ├── _TEMPLATE.md
│       └── <TICKER_ID>.md              # Owned positions (thesis + kill criteria ONLY)
├── research/
│   └── analysis/
│       └── <TICKER_ID>_analysis.md     # Git-tracked: dated research & AI deep-read history
├── decisions/                          # Git-tracked: formal gate & review protocols
│   ├── <TICKER_ID>_YYYY-MM-DD.md       # Pre-buy gate record
│   └── <TICKER_ID>_review_YYYY-MM-DD.md# Sell/hold review record
├── digest/                             # Git-tracked: daily digest outputs
│   ├── _TEMPLATE.md
│   └── YYYY-MM-DD.md
├── specs/                              # Git-tracked: module specifications
├── src/                                # Git-tracked: Python packages (state, data, screener, etc.)
├── tests/                              # Git-tracked: unit & schema validation tests
├── data/                               # GIT-IGNORED: local API & scraped data store
│   ├── eodhd/<EODHD_SYMBOL>/           # Raw EODHD JSON snapshots + TTL metadata
│   ├── scraped/<TICKER_ID>/            # Normalized scraped web/HTML/XBRL documents
│   └── computed/<TICKER_ID>_metrics.json # Deterministic Python-computed financial metrics
└── my_portfolio/                       # GIT-IGNORED: private holdings, trades, FX, P&L
    ├── holdings.yaml
    ├── transactions.yaml
    └── reports/
```

### Required `.gitignore` Entries
```gitignore
/my_portfolio/*
/data/*
.env
.env.*
venv/
.venv/
__pycache__/
*.pyc
.DS_Store
.~lock.*#
```

---

## 3. Ticker Identity & Currency Normalization

Because the target universe spans US, Canada (TSXV/TSX), UK (LSE/AIM), and EU (Euronext, Warsaw GPW), ticker ambiguity (e.g., `BRK.B` vs. `BRKB`, `KSPI` vs. `KASPI`, `ADM` LSE vs. `ADM` NYSE, UK pence `GBX` vs. pounds `GBP`) must be solved centrally.

### 3.1 Canonical Identifiers
Every tracked company has a single `TickerRef` record:

| Field | Type | Example | Purpose |
|---|---|---|---|
| `ticker_id` | `str` (uppercase `[A-Z0-9]+`) | `BRKB`, `ADM`, `ADYEN`, `KSPI` | Canonical filename stem across `watchlist/`, `portfolio/`, `research/analysis/`, `decisions/`. |
| `symbol` | `str` | `BRK.B`, `ADM.L`, `ADYEN`, `KSPI` | Human-friendly display ticker. |
| `eodhd_symbol` | `str` (`<CODE>.<EXCHANGE>`) | `BRK-B.US`, `ADM.LSE`, `ADYEN.AS`, `KSPI.US` | Exact symbol passed to EODHD API endpoints. |
| `exchange` | `str` | `NYSE`, `LSE`, `XAMS`, `NASDAQ`, `GPW` | Primary listing exchange. |
| `currency` | `str` (ISO 4217 + `GBX`) | `USD`, `GBP`, `EUR`, `PLN` | **Reporting & valuation currency** (all prices normalized out of `GBX` pence into major units `GBP` before valuation/comparison). |
| `quote_unit_multiplier` | `float` | `0.01` for `GBX` quotes, `1.0` otherwise | Deterministic conversion from raw market quote to `currency`. |
| `cik` | `str \| null` | `0001067983` | SEC EDGAR CIK (for US issuers / 20-F filers). |
| `ir_urls` | `list[str]` | `["https://..."]` | Company investor-relations / annual-report web URLs for scraping. |
| `aliases` | `list[str]` | `["BRK.B", "BRK-B"]`, `["KASPI"]`, `["ADML"]` | Legacy or alternate identifiers resolved to `ticker_id`. |

### 3.2 Registry File: `config/tickers.yaml`
```yaml
version: 1
tickers:
  BRKB:
    symbol: "BRK.B"
    eodhd_symbol: "BRK-B.US"
    name: "Berkshire Hathaway Inc. Class B"
    exchange: "NYSE"
    currency: "USD"
    quote_unit_multiplier: 1.0
    cik: "0001067983"
    aliases: ["BRK.B", "BRK-B", "BRK/B"]
    ir_urls:
      - "https://www.berkshirehathaway.com/reports.html"

  ADM:
    symbol: "ADM.L"
    eodhd_symbol: "ADM.LSE"
    name: "Admiral Group plc"
    exchange: "LSE"
    currency: "GBP"
    quote_unit_multiplier: 0.01   # LSE quotes in GBX (pence) -> convert to GBP
    cik: null
    aliases: ["ADML", "ADM.L", "ADM.LSE"]
    ir_urls:
      - "https://www.admiralgroup.co.uk/investor-relations"
```

### 3.3 Resolution Rules
1. Lookup checks `ticker_id` exact match → `eodhd_symbol` match → `aliases` match (case-insensitive).
2. Unregistered tickers (e.g., fresh screener candidates) auto-derive `ticker_id = re.sub(r"[^A-Z0-9]", "", code.upper())` and require `eodhd_symbol` whenever persisted to watchlist/portfolio.
3. All numeric prices stored in Markdown/YAML (`fair_value`, `action_price`, `trim_above`) MUST be in the ticker's normalized major `currency` (never mixed pence and pounds).

---

## 4. Machine-Readable Configuration Schemas

### 4.1 `config/ips.yaml` (Mirror of `journal/investment_policy.md`)
Stores the numeric policy constants consumed by Modules `03`–`08` so code never scrapes prose from `investment_policy.md`:

```yaml
version: 1
updated: "2026-12-13"

benchmark:
  ticker_id: "BRKB"
  eodhd_symbol: "BRK-B.US"
  fair_value_bear: 464.0
  fair_value_base: 508.0
  fair_value_bull: 559.0
  fair_value_weighted: 510.0
  implied_annual_return: 0.076     # updated on quarterly BRK.B review
  hurdle_spread: 0.035             # [DECIDE: 0.03 - 0.04] Δ_hurdle above BRK.B

valuation:
  base_discount_rate: 0.09
  sensitivity_rates: [0.08, 0.09, 0.10, 0.11]
  scenario_weights:
    bear: 0.25
    base: 0.50
    bull: 0.25
  min_margin_of_safety: 0.30       # target buy price <= 0.70 * weighted IV

action_matrix:                     # price / weighted_iv bands
  strong_buy_max: 0.70
  accumulate_max: 0.95
  hold_max: 1.10
  # > 1.10 up to bull_iv = trim; > bull_iv = exit

portfolio_limits:
  max_single_active_position: 0.25 # [DECIDE: 0.20 - 0.30]
  min_initial_position: 0.03
  target_active_positions_min: 3
  target_active_positions_max: 6
  max_industry_weight: 0.25

governance:
  pre_buy_cooling_off_hours: 48
  discretionary_exit_cooling_off_hours: 24
  time_stop_months: 24
  default_review_quarters: 2

tax:
  jurisdiction: "PL"
  capital_gains_rate: 0.19
  after_tax_cash_yield: 0.028
```

---

## 5. Git-Tracked Record Schemas

### 5.1 Watchlist Candidate: `journal/watchlist/<TICKER_ID>.md`

```markdown
---
schema_version: 1
ticker_id: "BSX"
symbol: "BSX"
eodhd_symbol: "BSX.US"
name: "Boston Scientific Corporation"
currency: "USD"
status: "parked"                  # parked | active | passed | promoted
archetype: "special_situation"    # special_situation | compounder
source_channel: "manual"          # screener_a | screener_b | 13f | event | fund_letter | manual
mispricing_category: "temporary_problem" # regulatory_fear | temporary_problem | complexity_overreaction | spin_off | forced_selling | other
added: "2026-12-09"
updated: "2026-12-09"

fair_value:
  bear: 40.0
  base: 55.0
  bull: 75.0
  weighted: 54.5
  weights: { bear: 0.30, base: 0.50, bull: 0.20 }
  method: "scenario_multiple"     # dcf | fcfe_dcf | scenario_multiple | owner_earnings
  hurdle_rate: 0.09
  as_of: "2026-12-09"

triggers:
  action_price: 41.0
  historical_multiple_metric: "ev_ebitda"  # optional relative-to-history trigger
  historical_percentile_max: 25            # optional: flag if below 25th pct of 5-10yr range

next_catalyst:
  date: "2027-02-01"
  event: "Q4 2026 earnings + FY27 guidance"

kill_criteria:
  - id: "organic_growth_collapse"
    description: "FY27 organic revenue growth guided below 5%"
    type: "qualitative"           # numeric | qualitative
    metric: null
    operator: null                # lt | lte | gt | gte
    threshold: null
    status: "ok"                  # ok | warning | triggered | unverified
  - id: "leverage_breach"
    description: "Net Debt / EBITDA exceeds 3.0x post-Penumbra"
    type: "numeric"
    metric: "net_debt_to_ebitda"
    operator: "gt"
    threshold: 3.0
    status: "ok"
---

# BSX — Boston Scientific

## Why it's interesting
...

## Valuation Notes
...

## Observation log
<!-- newest on top -->
- 2026-12-09: ...

## Open questions
- [ ] ...
```

### 5.2 Owned Position: `journal/portfolio/<TICKER_ID>.md`

**Strict Privacy Invariant:** Must NEVER contain share counts, cost basis, total value, or P&L.

```markdown
---
schema_version: 1
ticker_id: "ADYEN"
symbol: "ADYEN"
eodhd_symbol: "ADYEN.AS"
name: "Adyen N.V."
currency: "EUR"
status: "owned"                   # owned | exited
archetype: "compounder"           # special_situation | compounder
bought: "2026-11-18"
buy_record: "decisions/ADYEN_2026-11-18.md"
analysis_history: "research/analysis/ADYEN_analysis.md"

fair_value:
  bear: 750.0
  base: 1009.0
  bull: 1350.0
  weighted: 1029.5
  as_of: "2026-11-18"
trim_above: 1130.0                # typically 1.10 * weighted IV or thesis target

next_catalyst:
  date: "2027-02-15"
  event: "FY2026 full-year earnings release"

metrics_to_watch:
  - "revenue_yoy_growth"
  - "ebitda_margin"
  - "take_rate_bps"
  - "fcf_conversion"

kill_criteria:
  - id: "net_rev_growth"
    description: "Net revenue growth falls below 15% for two consecutive halves"
    type: "numeric"
    metric: "revenue_yoy_growth"
    operator: "lt"
    threshold: 0.15
    consecutive_periods: 2
    current_value: null
    last_checked: null
    status: "unverified"          # ok | warning | triggered | unverified
  - id: "ebitda_margin_floor"
    description: "EBITDA margin drops below 45%"
    type: "numeric"
    metric: "ebitda_margin"
    operator: "lt"
    threshold: 0.45
    consecutive_periods: 1
    current_value: null
    last_checked: null
    status: "unverified"
action_if_triggered: "open_review_48h" # full_exit | open_review_48h
---

# ADYEN — Adyen N.V.

## Thesis
...

## Review log
<!-- newest on top; full records in decisions/<TICKER_ID>_review_YYYY-MM-DD.md -->
- 2026-11-18: INITIAL_BUY — ...
```

### 5.3 Raw Idea Capture: `journal/inbox.md`
Line-oriented, zero-friction capture format (parsed line by line):
```markdown
- YYYY-MM-DD | TICKER | one-sentence reason it caught my eye | source_channel [| later]
```
Valid `source_channel` tags: `screener_a`, `screener_b`, `13f`, `event`, `fund_letter`, `vic`, `manual`.

### 5.4 Master Decision Log: `journal/decisions.md`
Reverse-chronological (newest on top). Every decision entry starts with a standardized H2 heading so Module 08 (Calibration) and Rule #0 grep reliably:

```markdown
## YYYY-MM-DD · <DECISION> · <TICKER_ID>
<!-- DECISION in: BUY | SELL | ADD | TRIM | PASS | HOLD_REVIEW -->

- **ticker_id:** TICKER_ID
- **decision:** buy | sell | add | trim | pass | hold_review
- **archetype:** special_situation | compounder
- **source_channel:** screener_a | screener_b | 13f | event | fund_letter | manual
- **mispricing_category:** regulatory_fear | temporary_problem | complexity_overreaction | spin_off | forced_selling | none
- **price_at_decision:** 123.45 USD        # market price only; NO portfolio dollar amounts or share counts
- **gate_record:** decisions/TICKER_ID_YYYY-MM-DD.md
- **thesis:** ...
- **must_be_true:** ...
- **kill_criteria:** ...
- **expected_cagr:** 0.15                  # decimal or range + horizon
- **confidence:** 75                       # integer 0–100
- **vs_BRK:** ...
- **emotional_state:** ...
- **revisit_if:** ...                      # mandatory for PASS entries
- **review_date:** YYYY-MM-DD              # default +2 quarters
- **review:** pending                      # filled during quarterly calibration (Module 08)
```

### 5.5 Analysis History: `research/analysis/<TICKER_ID>_analysis.md`
One file per company, append-only with **newest dated section on top** directly below the H1 header:

```markdown
# <TICKER_ID> — Analysis History

<!-- newest entry on top -->

## YYYY-MM-DD — <Entry Type>: <Short Title>
<!-- Entry Type: Deep Read | Filing Update | Management Candor | Bear Committee | Valuation Update -->

- **Data sources:**
  - `eodhd:<EODHD_SYMBOL>` (fetched YYYY-MM-DDTHH:MMZ)
  - `<source_type>`: `<URL or SEC Accession ID>` (scraped YYYY-MM-DD)
- **Computed metrics snapshot:** `data/computed/<TICKER_ID>_metrics.json` (or inline summary table)

### Deterministic Metrics Summary
| Metric | Value | Period | Source |
|---|---|---|---|
| ROIC (10y median / LTM) | ... | ... | EODHD |
| Owner Earnings / Yield | ... | ... | Computed |
| ROIIC (5y) | ... | ... | Computed |
| Gross Margin (5y range / LTM) | ... | ... | EODHD |
| Net Debt / EBITDA | ... | ... | EODHD |

### Qualitative & Moat Assessment (Source-Cited)
... every claim cites [Source, Section] or is tagged [UNVERIFIED] ...

### Verdict
...
```

### 5.6 Gate & Review Protocols: `decisions/`
- **Pre-Buy Gate:** `decisions/<TICKER_ID>_YYYY-MM-DD.md`
- **Sell/Hold Review:** `decisions/<TICKER_ID>_review_YYYY-MM-DD.md`
- Both include YAML frontmatter (`record_type`, `ticker_id`, `created_utc`, `cooling_off_until_utc`, `status`, `contradictions_found`, `detected_sources`) followed by the structured interview Q&A and verdict blocks.

---

## 6. Local Non-Git Data Schemas (`data/` and `my_portfolio/`)

### 6.1 EODHD Cache (`data/eodhd/<EODHD_SYMBOL>/`)
```text
data/eodhd/<EODHD_SYMBOL>/
├── meta.json               # fetch timestamps & TTL per endpoint
├── fundamentals.json       # raw EODHD /fundamentals response
├── eod_prices.json         # daily OHLCV history (10+ years)
├── insiders.json           # insider transactions
└── news.json               # recent ticker news / sentiment
```
`meta.json` contract:
```json
{
  "eodhd_symbol": "BSX.US",
  "endpoints": {
    "fundamentals": { "fetched_at_utc": "2026-12-13T08:00:00Z", "ttl_hours": 168, "http_status": 200 },
    "eod_prices":   { "fetched_at_utc": "2026-12-13T08:00:00Z", "ttl_hours": 12,  "http_status": 200 },
    "insiders":     { "fetched_at_utc": "2026-12-13T08:00:00Z", "ttl_hours": 24,  "http_status": 200 },
    "news":         { "fetched_at_utc": "2026-12-13T08:00:00Z", "ttl_hours": 6,   "http_status": 200 }
  }
}
```

### 6.2 Scraped Web Documents (`data/scraped/<TICKER_ID>/`)
Normalized JSON envelope produced by all web scrapers (SEC EDGAR HTML/XBRL, company IR pages, Chairman's letters on web, Dataroma/13F, earnings call transcripts):

```json
{
  "schema_version": 1,
  "ticker_id": "BSX",
  "source_type": "sec_10k",
  "url": "https://www.sec.gov/Archives/edgar/data/...",
  "accession_id": "0000885725-26-000014",
  "published_date": "2026-02-20",
  "fetched_at_utc": "2026-12-13T08:15:00Z",
  "title": "FY2025 Form 10-K",
  "content_hash": "sha256:...",
  "sections": [
    {
      "section_id": "item_1a",
      "heading": "Item 1A. Risk Factors",
      "text": "..."
    }
  ]
}
```
Keeping scraped documents structured into `sections[]` with `section_id`, `heading`, and `url` directly enables Module 04's **mandatory inline citation** rule without ever touching PDFs.

### 6.3 Deterministic Computed Metrics (`data/computed/<TICKER_ID>_metrics.json`)
Written exclusively by Python code (never by an LLM). Contains:
- Normalized latest price (converted via `quote_unit_multiplier`), market cap, enterprise value.
- 10-year and 5-year series + CAGRs for revenue, gross margin, operating margin, net income, FCF, shares outstanding.
- Late-Buffett calculated fields: `owner_earnings`, `owner_earnings_yield`, `roic_ltm`, `roic_10y_median`, `roiic_3y`, `roiic_5y`, `net_debt_to_ebitda`, `gross_margin_5y_min/max/current`.
- Historical valuation percentiles (5y/10y P/E, EV/EBITDA, P/FCF, P/B) for relative-to-history triggers.
- `computed_at_utc` and input snapshot hashes for full reproducibility.

### 6.4 Private Portfolio Store (`my_portfolio/`, Git-Ignored)
- `my_portfolio/holdings.yaml`: current positions (`ticker_id`, `shares`, `avg_cost`, `currency`, `broker`, `tax_jurisdiction`), cash reserves (emergency buffer vs. investable cash).
- `my_portfolio/transactions.yaml`: append-only trade ledger (`date`, `ticker_id`, `action`, `shares`, `price`, `currency`, `fees`, `nbp_d1_fx_rate`, `amount_pln`, `broker`, `decision_ref`).

---

## 7. Python State Layer Interface (`src/state/`)

All modules (`02`–`08`) access repository state through a single package `src/state/`:

| Module | Public Functions / Classes | Responsibility |
|---|---|---|
| `src/state/models.py` | `TickerRef`, `FairValue`, `KillCriterion`, `WatchlistItem`, `PortfolioItem`, `DecisionRecord`, `ScrapedDoc`, `IpsConfig` | Typed dataclasses + strict schema validation. |
| `src/state/registry.py` | `TickerRegistry.load()`, `.resolve(raw_ticker)`, `.register(ref)` | Canonical ticker lookup, alias resolution, currency/unit normalization. |
| `src/state/store.py` | `load_ips()`, `list_watchlist()`, `list_portfolio()`, `load_watchlist_item()`, `save_watchlist_item()`, `load_portfolio_item()`, `save_portfolio_item()`, `append_analysis_entry()`, `read_inbox()`, `parse_decisions()` | Frontmatter-aware Markdown read/write with atomic saves (preserving human-written prose bodies intact). |
| `src/state/cache.py` | `read_eodhd_cache()`, `write_eodhd_cache()`, `is_fresh()`, `save_scraped_doc()`, `list_scraped_docs()`, `save_computed_metrics()` | Local `data/` storage, TTL checks, and SHA-256 deduplication. |
| `src/state/validate.py` | `validate_repo_state() -> ValidationReport` (also runnable via `python3 -m src.state.validate`) | Validates all frontmatter schemas, broken cross-references (`buy_record`, `analysis_history`), duplicate aliases, and **privacy violations** (flags share counts / currency totals accidentally written into `journal/portfolio/`). |

---

## 8. Migration Plan (Current Repo → Spec 01)

To bring existing files in line with this spec without losing any historical work:

1. **Update `.gitignore`**: add `/data/*`, `.env`, `.env.*`, `venv/`, `.venv/`, `.DS_Store`.
2. **Create `config/tickers.yaml`** and **`config/ips.yaml`**: seed with existing tracked tickers (`BRKB`, `ADYEN`, `ADM`, `AXP`, `BSX`, `HRMY`, `KSPI`, `PGR`, `WSE`) and values from `journal/investment_policy.md`.
3. **Add YAML frontmatter to existing `journal/watchlist/*.md`** files (preserving all existing Markdown sections underneath).
4. **Separate Owned Positions cleanly**:
   - Move `ADYEN` open thesis from `journal/watchlist/ADYEN.md` to `journal/portfolio/ADYEN.md` (remove share count & cost basis from Git-tracked file; record `9 shares @ €822.61` in `my_portfolio/holdings.yaml` and `transactions.yaml`).
   - Create `journal/portfolio/BRKB.md` from `journal/decisions.md` + `journal/2026-11-01-brkb-dcf-addendum.md` (thesis, fair value, `revisit_if` / kill criteria; keep `~330–335 shares` and cost basis strictly in `my_portfolio/`).
5. **Update `src/pre_buy_gate.py`** (covered in Module 07) to use `src/state/registry.py` and `src/state/store.py` instead of ad-hoc `KSPI`/`KASPI` string checks and keyword scraping.
6. **Freeze `research/reports/`**: do not add new PDFs; keep existing `research/analysis/*.md` files untouched as historical entries, with all new entries prepended using the Spec 01 Section 5.5 format.

---

## 9. Acceptance Criteria

Module 01 is complete when:
- [ ] `config/ips.yaml` and `config/tickers.yaml` exist and load cleanly via `src/state/`.
- [ ] `TickerRegistry.resolve()` resolves `BRK.B`, `BRK-B`, `BRKB` → `BRKB` (`BRK-B.US`), `KASPI`/`KSPI` → `KSPI`, and `ADML`/`ADM.L` → `ADM` (`ADM.LSE`, `quote_unit_multiplier: 0.01`).
- [ ] Round-trip `load_*` → `save_*` on every file in `journal/watchlist/` and `journal/portfolio/` preserves the Markdown body byte-for-byte.
- [ ] `append_analysis_entry()` prepends a new dated entry directly below `# <TICKER_ID> — Analysis History` without altering prior entries.
- [ ] `python3 -m src.state.validate` passes with zero schema errors and actively fails if a test fixture puts share counts or dollar balances in `journal/portfolio/`.
- [ ] Zero references to PDF ingestion exist anywhere in `src/state/` or `data/` schemas.
- [ ] Unit tests in `tests/test_state.py` run offline with 100% pass rate.
