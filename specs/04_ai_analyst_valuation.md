# 04 — AI Deep-Read & Valuation Analyst Specification

- **Status:** Draft v1.0
- **Date:** 2026-12-13
- **Depends on:** [`specs/00_overview.md`](00_overview.md), [`specs/01_data_state.md`](01_data_state.md), Module 02 (EODHD + Web Scrapers)
- **Consumed by:** Module 06 (Daily Digest), Module 07 (Decision Governance), `research/analysis/<TICKER_ID>_analysis.md`

---

## 1. Purpose

Replace 8 hours of initial manual reading with a **10-minute, source-cited, owner-minded research dossier** combining:
1. **Deterministic Python financial & valuation computation** (zero LLM math hallucinations).
2. **Source-cited AI qualitative deep-read** of scraped web filings (SEC EDGAR 10-K/10-Q/20-F HTML/XBRL, company IR reports, Chairman's Letters, earnings call transcripts — **no PDF pipeline**).
3. **Adversarial AI Investment Committee (Bear Case)** that attacks the thesis before the human ever reaches the Pre-Buy Gate.

---

## 2. Strict Separation: Code vs. AI

| Layer | Owned By | Responsibilities |
|---|---|---|
| **Financial & Valuation Engine** (`src/analyst/metrics.py`, `src/analyst/valuation.py`) | **Deterministic Python** | 10-yr financials, CAGRs, ROIC, Owner Earnings, ROIIC, Gross Margin inflation test, leverage, historical valuation percentiles, 3-scenario DCF/FCFE, Reverse DCF, `BRK.B` hurdle spread comparison. |
| **Qualitative Deep-Read & Red-Teaming** (`src/analyst/deep_read.py`, `src/analyst/candor.py`, `src/analyst/committee.py`) | **Pluggable LLM Adapter** (`src/llm.py`) | Business model, moat classification & durability, **why the stock dropped** (temporary vs. structural), management candor score (1–10), capital allocation commentary, regulatory/AI/concentration risks, and adversarial Bear Case. |

**Rule:** The LLM receives the pre-computed `data/computed/<TICKER_ID>_metrics.json` summary as read-only facts and is forbidden from inventing or recalculating financial figures. Every qualitative claim must include an inline citation `[<source_type>:<section_id>]` or be explicitly tagged `[UNVERIFIED]`.

---

## 3. Pluggable LLM Adapter (`src/llm.py`)

Replaces the temporary `call_llm()` placeholder in `analyze_reports.py` and `analyze_chairmans_letter.py` with one clean provider interface:

```python
class LLMRequest(TypedDict):
    system_prompt: str
    user_prompt: str
    context_docs: list[str]   # serialized computed metrics + scraped section excerpts
    tier: Literal["fast", "reasoning"]
    max_tokens: int
    temperature: float

class LLMResponse(TypedDict):
    text: str
    model_id: str
    provider: str
    input_tokens: int | None
    output_tokens: int | None
```

### Supported Backends (Configured via `config/llm.yaml` or env vars)
- **`antigravity`** (primary default — Antigravity agent/SDK runner)
- **`gemini`** (Google GenAI SDK — e.g., Flash for fast triage/digests, Pro/reasoning tier for deep reads and Bear Committee)
- **`mock`** (deterministic canned fixture responses for offline unit tests and CI)

No other module may shell out to a vendor CLI or import a vendor SDK directly.

---

## 4. Deterministic Metrics & Valuation Engine

### 4.1 Late-Buffett Deep Metrics (`src/analyst/metrics.py`)
Computed from EODHD 10-year annual/quarterly financials (and normalized via `TickerRef.quote_unit_multiplier`):

1. **Owner Earnings:**
   - Formula: `Owner Earnings = Net Income + D&A - Maintenance CapEx + ΔWorking Capital`
   - Default deterministic proxy: `Maintenance CapEx = min(Total CapEx, D&A)` unless an explicit user/scraped override (`maintenance_capex_ratio`) is supplied in company metadata; assumption is always logged explicitly.
   - Outputs: `owner_earnings_ttm`, `owner_earnings_yield` (`OE / Market Cap`), and `oe_vs_fcf_divergence_pct`.
2. **Return on Incremental Invested Capital (ROIIC):**
   - Formula: `ROIIC_N = (NOPAT_t - NOPAT_{t-N}) / (InvestedCapital_t - InvestedCapital_{t-N})` for `N = 3` and `N = 5` years.
   - Edge cases: if `ΔInvestedCapital <= 0` (asset-light or shrinking capital base with growing NOPAT), flag `"capital_light_infinite_roiic"` rather than dividing by zero or printing negative noise.
   - Automatic flag if `ROIIC_5y < 0.15` or `ROIIC_5y < ROIC_base - 0.05` (signals value-destroying reinvestment).
3. **Pricing Power & Inflation Pass-Through Test:**
   - Computes 5-year and 10-year `gross_margin_min`, `gross_margin_max`, `gross_margin_current`, `gross_margin_std_bps`, and inflation-window delta (e.g., 2021–2023 COGS spike or trailing 3-yr trend).
   - Deterministic band classification: `PRICING_POWER` (held/expanded, std ≤ 200 bps), `PARTIAL_PASS_THROUGH`, or `COMMODITY_PRESSURE` (compressed > 300 bps).
4. **Capital Allocation Deployment Breakdown (5-Year Cash Waterfall):**
   - Sums 5-year Operating Cash Flow and breaks down % deployed into: CapEx, Acquisitions, Buybacks (plus net share count CAGR), Dividends (payout ratio vs. OE/FCF), and Net Debt Change.
5. **Financial Companies Path:**
   - When `sector == "Financial Services"` (insurers, banks, payment processors like `ADM`, `AXP`, `PGR`, `BRKB`), skip `Net Debt / EBITDA` and compute ROE, tangible book value CAGR, combined ratio (if scraped), and FCFE payout metrics instead.

### 4.2 Valuation Engine (`src/analyst/valuation.py`)
Supports the exact IPS framework (`config/ips.yaml`):
- **Human-First Mode (anti-anchoring):** `python3 -m src.analyst.valuation <TICKER> --user-inputs` records the human's own Bear/Base/Bull assumptions *before* displaying market consensus or AI commentary.
- **3-Scenario DCF / FCFE Model:** Bear (25%), Base (50%), Bull (25%) at `9.0%` base hurdle rate + sensitivity table across `8% / 9% / 10% / 11%`.
- **Target Buy Price (30% MoS):** `target_buy_price = 0.70 * weighted_iv`.
- **Reverse DCF:** solves numerically (bisection) for the 10-year implied FCF/Owner Earnings growth rate embedded in the current market price at the 9% hurdle rate.
- **BRK.B Benchmark Test:** computes `candidate_implied_cagr` vs. `max(9.0%, brkb_implied_return + hurdle_spread)` from `config/ips.yaml` and emits `PASS_HURDLE` or `FAIL_HURDLE`.

---

## 5. AI Qualitative Workflows

All four workflows take `data/computed/<TICKER_ID>_metrics.json` + relevant scraped sections from `data/scraped/<TICKER_ID>/` and output structured Markdown validated for required headings and citations.

### 5.1 Deep Read (`deep_read.py`)
Inputs: Computed metrics + scraped SEC 10-K/20-F (`Item 1 Business`, `Item 1A Risk Factors`, `Item 7 MD&A`) or international IR annual report web text + latest quarterly earnings release/transcript.
Required output sections:
1. **Business & Unit Economics** (how it makes money, customer lock-in, competitors)
2. **Moat Assessment** (switching costs, network effects, brand, regulatory, cost, data — rated *Wide / Narrow / None* with primary-source citations)
3. **Why the Stock Dropped** (explicit separation of *temporary/fixable* vs. *structural* causes)
4. **Late-Buffett Commentary** (interprets the deterministic Owner Earnings, ROIIC, Pricing Power, and Capital Allocation numbers — assigns **Excellent / Good / Mediocre / Poor** allocator grade)
5. **Key Risks** (regulatory, AI/tech disruption, customer/supplier concentration, accounting/SBC flags)
6. **Single Most Important Question to Verify Next**

### 5.2 Management Candor Analyzer (`candor.py`)
Inputs: Scraped Chairman's/CEO Letter HTML/web text (or 10-K shareholder letter / earnings call Q&A transcripts) cross-referenced against deterministic financials.
Required output sections (preserved from existing `analyze_chairmans_letter.py` prompt):
1. **Management Candor Score (1–10)** — admitting mistakes vs. macro excuses, promise tracking, tone, numerical specificity (with direct quotes).
2. **Capital Allocation Track Record** — narrative vs. actual 5-yr cash waterfall.
3. **Moat Signals in Management's Own Words** (strengthening vs. weakening).
4. **Insider Alignment & Red Flags** (related-party deals, serial "adjusted" earnings, strategy pivots).

### 5.3 AI Investment Committee — Adversarial Bear Prompt (`committee.py`)
Triggered on demand (and mandatory before Pre-Buy Gate):
- Prompt mandate: *"Present the strongest thesis why this company will permanently lose capital. What is the market seeing correctly that the bull thesis is missing?"*
- Required output:
  1. Strongest 3 bear arguments (each cited to data/filings).
  2. Permanent capital loss mechanisms (balance sheet, moat decay, capital destruction).
  3. Base-rate reality check for the claimed `mispricing_category`.
  4. Specific falsifiable questions the human must answer in the Pre-Buy Gate.

### 5.4 Citation & Structural Validator (`validator.py`)
Before saving any AI output to `research/analysis/<TICKER_ID>_analysis.md`:
- Verify all required Markdown sections exist.
- Verify every `[source:section]` citation resolves to an actual document in `data/scraped/<TICKER_ID>/` or `data/computed/<TICKER_ID>_metrics.json`.
- Count and surface `[UNVERIFIED]` tags at the top of the entry so the human immediately sees data gaps.
- Reject/retry if the output tries to overwrite deterministic metrics with conflicting numbers.

---

## 6. Persistence & History Rules

- Every run appends a new dated section (`## YYYY-MM-DD — <Entry Type>: <Title>`) **at the top** of `research/analysis/<TICKER_ID>_analysis.md` via `src/state/store.append_analysis_entry()`.
- Never deletes or rewrites older historical sections (including legacy ProResearch analyses already in `research/analysis/`).
- Legacy scripts `analyze_reports.py` and `analyze_chairmans_letter.py` are deprecated/removed once `src/analyst/` is implemented.

---

## 7. CLI Entrypoints

```bash
python3 -m src.analyst.metrics BSX                # compute deterministic metrics JSON
python3 -m src.analyst.valuation BSX --user-inputs# interactive human-first 3-scenario + reverse DCF
python3 -m src.analyst.deep_read BSX              # source-cited AI deep read -> appends to analysis md
python3 -m src.analyst.candor BSX                 # management candor analysis -> appends to analysis md
python3 -m src.analyst.committee BSX              # adversarial bear-case critique -> appends to analysis md
```

---

## 8. Acceptance Criteria

- [ ] `src/analyst/metrics.py` computes Owner Earnings, ROIIC (3y/5y), Gross Margin inflation test, and 5-yr cash waterfall identically on repeated offline runs (100% deterministic unit tests).
- [ ] `src/analyst/valuation.py` accurately reproduces the `BRK.B` 3-scenario sensitivity math and Reverse DCF implied growth within `±0.1%`.
- [ ] `src/llm.py` supports swapping between `antigravity`, `gemini`, and `mock` via config without changing any analyst code.
- [ ] Citation validator flags unreferenced claims and rejects invented section IDs.
- [ ] Running `deep_read` or `committee` prepends cleanly to `research/analysis/<TICKER_ID>_analysis.md` without modifying prior entries.
- [ ] Zero PDF parsing dependencies (`pypdf` not required by `src/analyst/`).
