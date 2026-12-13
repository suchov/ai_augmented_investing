---
schema_version: 1
ticker_id: "TICKER"
symbol: "TICKER"
eodhd_symbol: "TICKER.US"
name: "Company Name"
currency: "USD"
status: "parked"                  # parked | active | passed | promoted
archetype: "special_situation"    # special_situation | compounder
source_channel: "manual"          # screener_a | screener_b | fast_grower | 13f | event | fund_letter | vic | manual
mispricing_category: "temporary_problem" # regulatory_fear | temporary_problem | complexity_overreaction | spin_off | forced_selling | other
added: "YYYY-MM-DD"
updated: "YYYY-MM-DD"

fair_value:
  bear: null
  base: null
  bull: null
  weighted: null
  weights: { bear: 0.25, base: 0.50, bull: 0.25 }
  method: "dcf"                   # dcf | fcfe_dcf | scenario_multiple | owner_earnings
  hurdle_rate: 0.09
  as_of: "YYYY-MM-DD"

triggers:
  action_price: null              # target buy price (<= 0.70 * weighted IV) in normalized currency
  historical_multiple_metric: null # optional: ev_ebitda | pe_ttm | p_fcf | p_b
  historical_percentile_max: 25   # optional: flag if below Nth pct of 5-10yr range

next_catalyst:
  date: "YYYY-MM-DD"              # set calendar reminder: "open journal/watchlist/TICKER.md"
  event: "Next earnings / catalyst"

kill_criteria:
  - id: "criterion_1"
    description: "What kills the thesis for good (then status -> passed + entry in decisions.md)"
    type: "qualitative"           # numeric | qualitative
    metric: null                  # e.g. net_debt_to_ebitda | roic_ltm | gross_margin_ltm | revenue_yoy_growth
    operator: null                # lt | lte | gt | gte
    threshold: null
    status: "unverified"          # ok | warning | triggered | unverified
---

# TICKER — Company Name

## Why it's interesting
2–3 sentences. Enough that in 6 months, coming in "cold," you understand the moat, business quality, and why it might be mispriced.

## Valuation Notes
- Independent 3-scenario DCF / Reverse DCF assumptions and sensitivity notes.
- Comparison vs. `BRK.B` hurdle (`max(9.0%, BRK.B Implied Return + Δ_hurdle)`).

## Observation log
<!-- append-only, newest on top; one sentence per entry -->
- YYYY-MM-DD: ...

## Open questions
<!-- things to research in the next hyperfocus window -->
- [ ] ...
