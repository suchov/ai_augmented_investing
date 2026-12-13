---
schema_version: 1
ticker_id: "TICKER"
symbol: "TICKER"
eodhd_symbol: "TICKER.US"
name: "Company Name"
currency: "USD"
status: "owned"                   # owned | exited
archetype: "compounder"           # special_situation | compounder
bought: "YYYY-MM-DD"
buy_record: "decisions/TICKER_YYYY-MM-DD.md"
analysis_history: "research/analysis/TICKER_analysis.md"

fair_value:
  bear: null
  base: null
  bull: null
  weighted: null
  as_of: "YYYY-MM-DD"
trim_above: null                  # typically 1.10 * weighted IV or thesis target (in normalized currency)

next_catalyst:
  date: "YYYY-MM-DD"
  event: "Next earnings / review catalyst"

metrics_to_watch:
  - "revenue_yoy_growth"
  - "gross_margin_ltm"
  - "roic_ltm"
  - "fcf_conversion"

kill_criteria:
  - id: "criterion_1"
    description: "Measurable trigger copied from the Pre-Buy Gate (e.g. ROIIC < 10% two years in a row)"
    type: "numeric"               # numeric | qualitative
    metric: "roiic_5y"
    operator: "lt"                # lt | lte | gt | gte
    threshold: 0.10
    consecutive_periods: 2
    current_value: null
    last_checked: null
    status: "unverified"          # ok | warning | triggered | unverified
action_if_triggered: "open_review_48h" # full_exit | open_review_48h
---

# TICKER — Company Name

<!-- Owned position: thesis, valuation, and kill criteria ONLY.
     Share counts, cost basis, broker details, and P&L live strictly in my_portfolio/ (git-ignored).
     NEVER put dollar/PLN amounts or share counts in this file. -->

## Thesis
2–3 sentences. Enough that in 6 months, coming in "cold," you understand why we own this, who was selling, and the moat.

## Review log
<!-- append-only, newest on top; full protocols live in decisions/TICKER_review_YYYY-MM-DD.md -->
- YYYY-MM-DD: INITIAL_BUY — ...
