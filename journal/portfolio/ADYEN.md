---
schema_version: 1
ticker_id: "ADYEN"
symbol: "ADYEN"
eodhd_symbol: "ADYEN.AS"
name: "Adyen N.V."
currency: "EUR"
status: "owned"
archetype: "compounder"
bought: "2026-11-18"
buy_record: null
analysis_history: null

fair_value:
  bear: 942.0
  base: 1422.0
  bull: 1978.0
  weighted: 1441.0
  as_of: "2026-10-31"
trim_above: 1585.0

next_catalyst:
  date: "2027-02-15"
  event: "FY2026 full-year earnings release & 2027 guidance"

metrics_to_watch:
  - "revenue_yoy_growth"
  - "ebitda_margin"
  - "take_rate_bps"
  - "fcf_conversion"

kill_criteria:
  - id: "organic_rev_growth_floor"
    description: "Organic constant-currency net revenue growth falls below 18% for two consecutive periods"
    type: "numeric"
    metric: "revenue_yoy_growth"
    operator: "lt"
    threshold: 0.18
    consecutive_periods: 2
    current_value: 0.20
    last_checked: "2026-10-31"
    status: "ok"
  - id: "ebitda_margin_floor"
    description: "2027 EBITDA margin guidance or realized margin falls below 50%"
    type: "numeric"
    metric: "ebitda_margin"
    operator: "lt"
    threshold: 0.50
    consecutive_periods: 1
    current_value: 0.50
    last_checked: "2026-10-31"
    status: "warning"
  - id: "fcf_conversion_floor"
    description: "FCF / EBITDA conversion drops below 75% as financial income declines"
    type: "numeric"
    metric: "fcf_conversion"
    operator: "lt"
    threshold: 0.75
    consecutive_periods: 1
    current_value: 0.86
    last_checked: "2026-10-31"
    status: "ok"
  - id: "regulatory_license_risk"
    description: "Material regulatory investigation or acquiring/AML license restriction in EU or US"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    consecutive_periods: 1
    current_value: null
    last_checked: "2026-10-31"
    status: "ok"
action_if_triggered: "open_review_48h"
---

# ADYEN — Adyen N.V. (Euronext Amsterdam: ADYEN)

<!-- Owned position: thesis, valuation, and kill criteria ONLY.
     Exact share counts, cost basis, and execution ledger live strictly in my_portfolio/ (git-ignored). -->

**Status:** POSITION OPEN (entered 2026-11-18, added 2026-11-20; private lot details in `my_portfolio/`). Entry prices sit below the 30% MoS price at a 9–10% hurdle (€1,009 / €860), but not at an 11% hurdle (€750) or harsh stress tests (€699–€719). Pre-mortem below is a draft requiring review. First checkpoint: FY2026 results (~February 2027).
**Initial research date:** 2026-10-31 (market price €827; market cap ~€26.1B; P/E TTM 23.3x; −45.6% YoY)
**Sources:** Q3 2026 business update (Oct 28, 2026); H1 2026 results and shareholder letter; Q3 earnings call; MarketScreener / Investing.com; independent 3-scenario IV model below.

---

## Thesis

Payments infrastructure with its own licenses, growing ~20% organically and gaining share among large merchants, marked down ~46% over the year after withdrawing its medium-term EBITDA margin target (>55% by 2028); the core question is whether operating leverage holds after the 2026 investment cycle.

**Mispricing category:** Serial selloff on guidance wording with fundamentals intact (August 2023, August 2025, February 2026, October 2026). The key nuance this time is a real guidance change (withdrawn >55% margin target).

## Facts (Primary Sources)

- Q3 2026: net revenue €738.1M (+23%, +22% cc); Talon.One and Orb added ~2pp → organic ≈ 20%; processed volume €451.1B (+30%).
- Segments: Digital €387.4M (+16%, +14% cc, volume +28%); Unified Commerce €250.5M (+29%, volume +22%); Platforms €100.2M (+46%, volume +55%); 46 platforms >€1B/yr volume (was 31).
- Active business customers: 312,000 (+48%).
- Guidance: 2026 growth 21–23% cc (unchanged); **2026 EBITDA margin = 50%; medium-term EBITDA target (>55% by 2028) withdrawn "for flexibility"**; capex 7% of revenue in 2026, then normalizing.
- H1 2026: net revenue €1,302.9M (+19%), EBITDA €641.5M (49%), FCF €553.4M (86% of EBITDA), capex 5% of revenue, net income €544.1M (+13%).
- FCF quality: H1 financial income €143.2M; net interest income fell ~75% (€8.6M vs ~€34.5M); take rate 16.2 bps vs 16.8 bps.
- Balance sheet: cash €12.4B (€4.9B net of merchant liabilities); no debt; management noted freely deployable cash for M&A/buybacks is small.
- FY2025: EBITDA margin 53%, FCF conversion 87%, capex 5%.

## Valuation — Three-Scenario IV & Stress Tests

Method: FCF to shareholders 2027–2036 + terminal value, 9% hurdle, 31.57M shares. FCF = EBITDA × conversion. 2026E revenue ≈ €2.84B. Net cash: conservative €2.0B added (each €1B ≈ €32/share). Weights 25/50/25.

| | Bear | Base | Bull |
|---|---|---|---|
| Revenue growth 2027 → 2036 | 15% → 4% | 19% → 5% | 22% → 6% |
| Revenue 2036 (CAGR) | €6.2B (8.1%) | €8.1B (11.0%) | €9.8B (13.2%) |
| EBITDA margin | 49–50% | 51% → 54% | 52% → 58% |
| FCF / EBITDA | 75% | 82% | 86% |
| Terminal growth | 2.5% | 3% | 3.5% |
| **IV per share** | **€942** | **€1,422** | **€1,978** |
| vs €827 | +14% | +72% | +139% |

- **Weighted IV: €1,441** (terminal value 58–66% of valuation).
- **What's priced in (at €827):** Base IV equals price only if annual revenue growth is ~7.8pp lower (CAGR ~3%, later negative) or hurdle ≈ 13%.
- **Margin of safety:** MoS 25% = **€1,081** | **MoS 30% = €1,009**.

| Hurdle | Weighted IV | MoS 30% price |
|---|---|---|
| 8% | €1,741 | €1,219 |
| 9% | €1,441 | €1,009 |
| 10% | €1,229 | €860 |
| 11% | €1,071 | €750 |

### Base Case Stress Tests (9%)

| Test | IV per share |
|---|---|
| FCF/EBITDA 70% (strip out financial income) | €1,224 |
| EBITDA margin 50% with no expansion | €1,326 |
| Growth 3pp lower each year | €1,150 |
| All three together | €928 |
| Growth −5pp, margin 48%, conversion 70%, terminal 2% | €719 |
| Separate stress (growth 12% → 3%, margin 45%, conversion 72%) | €699 |

### Model Limitations
- FCF includes financial income; lower interest rates compress conversion.
- Margin target was withdrawn; 54% in Base is an assumption, not guidance.
- Not modeled: SBC/dilution, FX; Bear is not worst case.

## Buffett Test ("Money-Making Machine" Check)

A compounder with machine-like economics, but not yet a confirmed See's Candies-style pricing-power machine: take rate falls by design as large merchants scale (16.8 → 16.2 bps), and Stripe proved in 2023 that pricing must be defended. What confirms full machine status: take-rate stabilization relative to volume, reinstatement of the >55% EBITDA margin target, lower reliance on financial income in FCF, and demonstrated returns on Orb / Talon.One acquisitions.

## Pre-Mortem (Draft — Needs Personal Review)

| # | What went wrong | Early signal | Action |
|---|---|---|---|
| 1 | **Take rate** falls faster than volume (large merchant renegotiation, Stripe competition) | Revenue growth lags volume more than now (Digital: rev +16% vs vol +28%) | Recalculate bear/base; reduce base weight |
| 2 | **Margin** fails to return to 54–55% (Orb/Talon.One don't pay back, investment stays elevated) | 2027 EBITDA margin guidance < 50% or another withdrawn target | Recalculate model at 48–50% margin |
| 3 | **Organic growth** slows below ~18% cc ex-acquisitions | Organic growth < 18% two periods in a row | Lower base growth by 3pp; review |
| 4 | **Financial income** drops with interest rates | FCF conversion < 75% | Use 70% conversion in base case |
| 5 | **Multiple de-rating** on guidance wording without fundamental change | Repeated sentiment selloffs | Don't sell on price alone; hold on thesis |
| 6 | **Regulation/licenses** (acquiring, AML, EU) | Regulatory investigation or license restriction | Review within 48h–7 days |

**Exit rule:** Two signals at once (items 1–4) or one regulatory signal → open Sell/Hold Review within 48h; if a pre-mortem scenario materializes → exit in tranches. Price decline alone without thesis impairment is not a sell trigger.

## Comparison with BRK.B

At entry prices (~€810–€848), Base case implies ≈ 13% annualized return vs. BRK.B's ~7.6% implied return (clearing the `BRK.B + 3–4%` hurdle at a 9–10% discount rate, though failing strict 30% MoS at an 11% hurdle / harsh stress tests).

## Add-On Discipline & Revisit Triggers

- **Deviation note (2026-11-20):** The second add happened below the initial tranche price but earlier than the proposed rule (wait for FY2026 results or ≤ €750). Going forward: add only with a written reason and zero fired pre-mortem signals.
- **FY2026 results (~February 2027):** Verify organic growth ex-Talon.One/Orb (~20% cc), 2027 revenue & EBITDA margin guidance, capex normalization to ~5%, take-rate trend, and Orb/Talon.One integration.

## Review log
<!-- append-only, newest on top; full records in decisions/ADYEN_review_YYYY-MM-DD.md -->
- 2026-11-20: ADD — Second tranche added at lower market price (€809.92) with no new news or pre-mortem triggers; exact lot logged in `my_portfolio/transactions.yaml`.
- 2026-11-18: INITIAL_BUY — Opened satellite position (~4% portfolio weight, below €1,009 MoS 30% @ 9% hurdle; exact lot logged in `my_portfolio/transactions.yaml`).
