# 08 — Calibration & Benchmarking Specification

- **Status:** Draft v1.0
- **Date:** 2026-12-13
- **Depends on:** [`specs/00_overview.md`](00_overview.md), [`specs/01_data_state.md`](01_data_state.md), Module 02 (EODHD Prices & FX), [`specs/07_decision_governance.md`](07_decision_governance.md)
- **Consumed by:** Human investor (quarterly review), `.agents/skills/journal/SKILL.md` (`calibration review`), `my_portfolio/reports/`

---

## 1. Purpose

Close the feedback loop of the investing system by objectively answering two questions every quarter:

1. **Judgment Calibration (Process Quality):** *Are my theses actually working, or am I getting lucky? Which sourcing channels and mispricing categories produce edge, and where am I systematically over- or under-confident?*
2. **Economic Reality (The `BRK.B` Test):** *Am I beating a 100% Berkshire Hathaway (`BRK.B`) baseline over a 3–5 year cycle, **net of taxes, brokerage fees, FX friction, and single-stock risk**?*

---

## 2. Strict Public vs. Private Boundary

This module explicitly splits outputs into two isolated tracks so private financials can never leak into Git:

| Track | Inputs | Outputs | Git Status |
|---|---|---|---|
| **A. Decision Calibration** | `journal/decisions.md`, `decisions/*.md`, EODHD market prices (public) | Quarterly calibration reports (`journal/calibration/YYYY-QN.md`) & `review:` blocks in `journal/decisions.md` | **Git-tracked** (contains % returns, hit rates, counts — **ZERO share counts, account balances, or currency totals**) |
| **B. Portfolio Benchmarking** | `my_portfolio/holdings.yaml`, `my_portfolio/transactions.yaml`, EODHD prices & FX | Private performance reports (`my_portfolio/reports/benchmark_YYYY-MM-DD.md`) | **Git-ignored** (`my_portfolio/*`) |

**Hard Guardrail:** Code in Track A (`src/calibration/decisions.py`) must **never** read from `my_portfolio/`. Code in Track B (`src/calibration/benchmark.py`) must **never** write outside `my_portfolio/`.

---

## 3. Part A — Decision Calibration Engine (`src/calibration/decisions.py`)

Runs deterministically in Python over all parsed entries in `journal/decisions.md` + EODHD historical prices (`BRK-B.US` and each ticker's `eodhd_symbol`, normalized via `quote_unit_multiplier`):

### 3.1 Counterfactual Outcome Tracking (Includes `PASS` Decisions)
For every logged decision (`BUY`, `ADD`, `TRIM`, `SELL`, `PASS`, `HOLD_REVIEW`):
- Computes **holding/observation elapsed time** (`as_of_date - decision_date`).
- Fetches EODHD total-return / dividend-adjusted close at `decision_date` (cross-checked against `price_at_decision`) and `as_of_date` (or exit date if closed).
- Computes:
  - `ticker_total_return` & `ticker_cagr`
  - `brkb_total_return` & `brkb_cagr` over the exact same date window
  - `excess_return_vs_brkb = ticker_total_return - brkb_total_return`
- **Errors of Omission (`PASS` Audit):** Evaluates whether `PASS`ed tickers subsequently beat or lagged `BRK.B` (and whether any numeric `revisit_if` condition triggered), proving whether discipline saved capital or caused missed compounders.

### 3.2 Calibration & Attribution Analytics
All computed strictly in Python:

1. **Confidence Calibration Table & Brier Score:**
   - Buckets entries by stated `confidence` (`0–50%`, `51–65%`, `66–80%`, `81–100%`) and compares predicted probability against realized hit rate (`outcome == thesis_right` and `excess_return_vs_brkb > 0`).
   - Computes Brier Score (`mean((confidence/100 - realized_binary)^2)`) once sample size `n >= 10`.
2. **Sourcing Channel Attribution (`source_channel`):**
   - Groups decisions by `screener_a`, `screener_b`, `fast_grower`, `13f`, `event`, `fund_letter`, `vic`, `manual`.
   - Reports: count evaluated, buy conversion rate, hit rate vs. `BRK.B`, and median excess return.
   - Directly answers which channel deserves more automation and which is noise.
3. **Mispricing Category & Archetype Base Rates:**
   - Groups by `mispricing_category` (`regulatory_fear`, `temporary_problem`, `complexity_overreaction`, `spin_off`, `forced_selling`) and `archetype` (`special_situation` vs. `compounder`).
   - Produces empirical personal base rates to feed back into future `base_rate_check` answers in Module 07.
4. **Behavioral & Process Audit:**
   - Cross-tabulates outcomes against `emotional_state` (e.g., `calm` vs. `excited`/`fear`/`fatigue`).
   - Tracks process compliance: % of buys with a completed `decisions/<TICKER>_YYYY-MM-DD.md` protocol and respected 48h cooling-off period.

### 3.3 Outcome Taxonomy (Separating Skill from Luck)
Every reviewed entry in `journal/decisions.md` is classified during the interactive calibration review using a 2×2 matrix:
- `thesis_right_good_outcome` — thesis played out as underwritten and beat hurdle.
- `thesis_right_bad_outcome` — business performed as expected, market multiple hasn't re-rated yet (check 24-month time stop).
- `thesis_wrong_good_outcome` (**Lucky**) — stock rose for reasons unrelated to the thesis; flag explicitly so luck isn't mistaken for skill.
- `thesis_wrong_bad_outcome` — fundamental thesis failed; capture root cause (`moat_misread`, `management_error`, `leverage`, `valuation_error`, `macro_structural`).
- `ongoing` — insufficient time elapsed; push `review_date` forward by +2 quarters.

---

## 4. Part B — Quarterly Interactive Calibration Workflow

Anchored to Berkshire's quarterly 10-Q releases and the annual Semper Augustus letter (per `journal/README.md` and `journal/investment_policy.md`):

1. **Prepare Packet (Python):**
   ```bash
   python3 -m src.calibration.decisions --due-only
   ```
   Lists every entry in `journal/decisions.md` with `review_date <= today` and `review: pending`, alongside deterministic price/return vs. `BRK.B` numbers.
2. **Interview Session (Antigravity + `.agents/skills/journal/SKILL.md` Mode 3):**
   - Walks through due entries **one entry at a time**:
     1. Shows the original thesis, `must_be_true`, `expected_cagr`, `confidence`, and code-computed return vs. `BRK.B`.
     2. Asks: *"What actually happened in the business vs. what you predicted?"*
     3. Classifies into the 2×2 outcome taxonomy and extracts a 1-sentence lesson.
   - Writes the `review:` block directly into `journal/decisions.md`.
3. **Generate Quarterly Calibration Report:**
   ```bash
   python3 -m src.calibration.decisions --quarter 2026-Q4 --write-report
   ```
   Writes `journal/calibration/2026-Q4.md` containing deterministic tables + a short 2–3 sentence AI pattern summary (over/underconfidence, strongest sourcing channel, recurring mistake).

---

## 5. Part C — Private Portfolio Benchmarking vs. `BRK.B` (`src/calibration/benchmark.py`)

Reads strictly from `my_portfolio/holdings.yaml` and `my_portfolio/transactions.yaml` (plus EODHD daily closes and FX rates) and writes strictly to `my_portfolio/reports/benchmark_YYYY-MM-DD.md`.

### 5.1 Core Calculations (All Deterministic Python)
1. **Portfolio Valuation & Weights:**
   - Values every open position in native currency, `USD`, and `PLN` (using EODHD FX or recorded NBP D-1 rates).
   - Computes actual weights: `BRK.B` anchor %, each active satellite %, industry concentration %, and uninvested cash % (strictly excluding the external emergency reserve).
   - Flags any IPS limit breaches from `config/ips.yaml` (e.g., single active position `> max_single_active_position`, industry weight `> 25%`).
2. **Cash-Flow-Matched `BRK.B` Benchmark Clone:**
   - Replays every external cash inflow/outflow in `my_portfolio/transactions.yaml` into a synthetic 100% `BRK.B` portfolio at exact trade-date closes.
   - Computes side-by-side:
     - **Money-Weighted Return (XIRR)** — Total Portfolio vs. 100% `BRK.B` Clone vs. Active Sleeve Alone (ex-`BRK.B`).
     - **Time-Weighted Return (TWR)** — removes deposit timing effects.
     - **Net Active Alpha (bps/yr):** `Active Sleeve After-Tax XIRR - BRK.B Clone XIRR` (and tests against `hurdle_spread` from `config/ips.yaml`).
3. **Tax & Transaction Friction Audit:**
   - Sums realized capital gains taxes paid (e.g., 19% Polish Belka on PLN-converted FIFO gains using NBP D-1 rates) + brokerage commissions + FX spread.
   - Estimates **embedded unrealized tax liability** under current PL residency (19%) vs. Cyprus non-dom scenario (0%) to inform reallocation timing decisions (per IPS Section 6 & 7).
4. **Risk & Drawdown Comparison:**
   - Peak-to-trough max drawdown of Total Portfolio vs. 100% `BRK.B` Clone over the tracked period.
   - Rolling 1-year, 3-year, and 5-year cumulative spread (tracking progress toward the IPS 5-year test).

---

## 6. Python Package Interface (`src/calibration/`)

| Module | Public Functions / CLI | Responsibility |
|---|---|---|
| `src/calibration/decisions.py` | `find_due_reviews()`, `compute_decision_metrics()`, `build_calibration_summary()`, `write_quarterly_report()` | Track A (public): counterfactual returns, Brier/confidence buckets, channel & category attribution, quarterly Markdown report. |
| `src/calibration/benchmark.py` | `load_private_ledger()`, `simulate_brkb_clone()`, `compute_xirr()`, `compute_twr()`, `compute_tax_drag()`, `write_benchmark_report()` | Track B (private): cash-flow-matched `BRK.B` clone, XIRR/TWR in USD & PLN, tax/friction audit, IPS concentration checks. |
| `src/calibration/fx.py` | `convert_to_base()`, `compute_pln_fifo_gain()` | Deterministic FIFO lot matching & PLN tax basis calculation using recorded NBP D-1 rates. |

### CLI Usage
```bash
# Track A — Public decision calibration (safe for Git)
python3 -m src.calibration.decisions --due-only
python3 -m src.calibration.decisions --quarter 2026-Q4 --write-report

# Track B — Private portfolio benchmark vs. BRK.B (writes only to my_portfolio/reports/)
python3 -m src.calibration.benchmark --as-of 2026-12-13
```

---

## 7. Acceptance Criteria

- [ ] `src/calibration/decisions.py` parses `journal/decisions.md`, identifies overdue `review_date <= today` entries, and computes counterfactual returns vs. `BRK.B` for both `BUY` and `PASS` entries using offline EODHD fixtures.
- [ ] `src/calibration/benchmark.py` computes exact XIRR and TWR for both the actual portfolio and a cash-flow-matched 100% `BRK.B` clone (verified against known analytical test cases within `±0.01%`).
- [ ] FIFO PLN tax calculation accurately reproduces Polish 19% Belka tax drag on multi-tranche buys/sells with NBP D-1 FX rates.
- [ ] Architectural privacy test verifies:
  - `src/calibration/decisions.py` raises an error or refuses to open any path under `my_portfolio/`.
  - `src/calibration/benchmark.py` refuses to write to any path outside `my_portfolio/`.
- [ ] Quarterly calibration report (`journal/calibration/YYYY-QN.md`) gracefully handles small initial sample sizes (`n < 10`) by marking statistical metrics as `insufficient_sample` rather than drawing misleading conclusions.
