---
schema_version: 1
ticker_id: "BRKB"
symbol: "BRK.B"
eodhd_symbol: "BRK-B.US"
name: "Berkshire Hathaway Inc. Class B"
currency: "USD"
status: "owned"
archetype: "compounder"
bought: "2024-01-01"
buy_record: null
analysis_history: "research/analysis/BRKB_analysis.md"

fair_value:
  bear: 464.0
  base: 508.0
  bull: 559.0
  weighted: 510.0
  as_of: "2026-11-01"
trim_above: 559.0

next_catalyst:
  date: "2027-02-28"
  event: "FY2026 Annual Report & Greg Abel Shareholder Letter (plus Q4 operating earnings & buyback pace)"

metrics_to_watch:
  - "pb_ratio"
  - "operating_earnings_yoy"
  - "buyback_volume_usd"
  - "insurance_combined_ratio"

kill_criteria:
  - id: "pb_valuation_stretch"
    description: "BRK.B P/B exceeds ~1.7x (valuation stretch — review trimming into qualified candidates)"
    type: "numeric"
    metric: "pb_ratio"
    operator: "gt"
    threshold: 1.70
    consecutive_periods: 1
    current_value: 1.60
    last_checked: "2026-11-03"
    status: "warning"
  - id: "buybacks_halted"
    description: "Share repurchases stop for 2+ consecutive quarters while cash grows (management signals overvaluation)"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    consecutive_periods: 2
    current_value: null
    last_checked: "2026-11-03"
    status: "ok"
  - id: "allocator_drift"
    description: "Greg Abel makes a major capital allocation decision that cannot be rationalized under Berkshire principles"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    consecutive_periods: 1
    current_value: null
    last_checked: "2026-11-03"
    status: "ok"
  - id: "behavioral_concentration_stress"
    description: "Single-stock concentration causes decision paralysis or sleep loss (behavioral signal outranks valuation)"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    consecutive_periods: 1
    current_value: null
    last_checked: "2026-11-05"
    status: "warning"
action_if_triggered: "open_review_48h"
---

# BRKB — Berkshire Hathaway Inc. Class B (NYSE: BRK.B)

<!-- Owned position: thesis, valuation, and kill criteria ONLY.
     Exact share counts, cost basis, broker splits, and P&L live strictly in my_portfolio/ (git-ignored). -->

## Thesis & Dual Role

BRK.B serves a dual role defined in [`journal/investment_policy.md`](../investment_policy.md):
1. **The Mandatory Baseline Benchmark:** Every active investment must beat BRK.B's forward implied return plus the reallocation hurdle (`max(9.0%, BRK.B Implied Return + Δ_hurdle)`) after taxes and friction.
2. **The Core Capital Anchor:** A diversified collection of recession-tested operating businesses (insurance float, BNSF, BHE, MSR), unmatched balance sheet strength (~$365B cash/T-bills as of Q2 2026), and tax-efficient zero-dividend compounding. Idle capital resides here rather than in low-yield cash.

**Key ongoing underwriting question (post-Buffett transition):** Concentration was originally underwritten on Buffett's capital allocation record. With Greg Abel deploying capital aggressively (Alphabet, Taylor Morrison, Lennar, OxyChem, Bending Spoons) and Howard Buffett as chair (Sept 2026), position weight is a *concentration / allocator* question managed via orderly tranches into qualified candidates — never an emotional exit into cash.

## Valuation Summary (as of Nov 2026)

Full DCF and Morningstar cross-check live in [`journal/2026-11-01-brkb-dcf-addendum.md`](../2026-11-01-brkb-dcf-addendum.md):
- **Three-Scenario FCFE + Investments IV (9% hurdle, 25/50/25 weights):**
  - Bear: **$464** | Base: **$508** | Bull: **$559** | **Weighted IV: $510** (matches Morningstar's $510 central fair value estimate).
- **30% Margin of Safety (Add zone):** **$357** (25% MoS: $382; June buyback support zone ≈ $488 / ~1.4x book).
- **Implied Annual Return:** ~8.2% at $542.49; ~7.9% at $556.11; ~7.6% at $574.50 (still well above ~2.8% after-tax cash, though trading in the Trim / Reallocate zone above Bull IV $559).

## Reallocation & Trim Rules (IPS Section 7)

- Trim in planned tranches (~25% of position per tranche) **only** to fund concrete active candidates that clear all 7 IPS entry criteria, Pre-Buy Gate, and 48-hour cool-off — or to manage concentration along predefined GTC thresholds ($575 / $590 / $605 / $620).
- Account for tax timing: 19% Polish Belka tax today vs. potential future Cyprus non-dom 0% CGT window.
- Never buy BRK.B back above the last trim price without a refreshed valuation model.

## Revisit Triggers

- Price ≥ **$559** (Bull IV) or P/B > **1.7x** (~$592) → review trimming into qualified candidates.
- Price ≤ **$488** (~1.4x book, buyback support) → hold/add review; ≤ **$357** (30% MoS) → strong add.
- Buybacks stop for 2+ consecutive quarters while cash accumulates.
- Major capital allocation move by Abel outside Berkshire principles.
- Residency / tax status change confirmed (Cyprus non-dom realization window).

## Review log
<!-- append-only, newest on top; full records in decisions/BRKB_review_YYYY-MM-DD.md -->
- 2026-11-05: HOLD_CONFIRMED — Formalized BRK.B as official IPS baseline benchmark & core anchor; small eToro lot closed at ~$560 on 2026-11-04 (details in `my_portfolio/transactions.yaml`); remaining core held for orderly tranche reallocation into qualified candidates.
- 2026-11-03: VALUATION_CHECK — Morningstar cross-check confirmed $510 central FVE (matches independent $510 weighted IV); price $556.11 (~1.60x book, ~7.9% implied return).
- 2026-11-01: TRIM_PLAN — Completed 3-scenario DCF ($464/$508/$559, weighted $510) in `journal/2026-11-01-brkb-dcf-addendum.md`; set $559+ trim review zone to address concentration.
- 2026-08-15: HOLD_CONFIRMED — Reviewed urge to reallocate at $504.03 (`journal/decisions.md`); no named alternative cleared the benchmark; defined `revisit_if` triggers around P/B, buybacks, and Abel's capital allocation.
