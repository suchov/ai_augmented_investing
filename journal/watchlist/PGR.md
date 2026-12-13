---
schema_version: 1
ticker_id: "PGR"
symbol: "PGR"
eodhd_symbol: "PGR.US"
name: "The Progressive Corporation"
currency: "USD"
status: "active"
archetype: "compounder"
source_channel: "manual"
mispricing_category: "temporary_problem"
added: "2026-08-01"
updated: "2026-08-01"

fair_value:
  bear: null
  base: null
  bull: null
  weighted: null
  weights: { bear: 0.25, base: 0.50, bull: 0.25 }
  method: "fcfe_dcf"
  hurdle_rate: 0.09
  as_of: "2026-08-01"

triggers:
  action_price: null               # fill in after valuation update (or panic drawdown > 20%)
  historical_multiple_metric: "p_b"
  historical_percentile_max: 25

next_catalyst:
  date: "2027-01-15"
  event: "Monthly underwriting release & FY2026 full-year combined ratio"

kill_criteria:
  - id: "telematics_moat_loss"
    description: "Structural loss of telematics advantage (OEM / Tesla insurance) or combined ratio > 100% for four consecutive quarters"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    status: "ok"
---

# PGR — Progressive Corp (example of a completed entry)

- **status:** active
- **added:** 2026-08-01
- **source:** my own analysis, compared against the Admiral Group framework

## Why it's interesting
The best underwriter in US auto (combined ratio consistently < 96 through the cycle),
with a compounding telematics advantage. The question isn't quality, it's the entry price:
the market periodically panics over quarterly catastrophe losses — and that's the window.

- **mispricing_category:** temporary_problem (cat losses / hard market rotation)
- **quality_check:** decades of underwriting discipline; the direct model is a structural cost advantage

## Triggers
- **action_price:** fill in after the valuation update: P/B < X or a panic drawdown > 20% with no change in underwriting quality
- **next_catalyst:** monthly results (PGR reports monthly!) + Q3 hurricane season → calendar: October 1 "open watchlist/PGR.md"
- **kill_criteria:** structural loss of the telematics advantage (Tesla insurance / OEM data), or combined ratio > 100 for four quarters in a row

## Observation log
- 2026-08-01: file created; compare the position against the alternative "just add BRK.B" before taking any action

## Open questions
- [ ] how much of current EPS comes from float income at these rates — sensitivity to falling rates?
- [ ] compare 5-year reserve development vs Kinsale, Admiral
