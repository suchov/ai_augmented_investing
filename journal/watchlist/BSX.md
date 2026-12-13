---
schema_version: 1
ticker_id: "BSX"
symbol: "BSX"
eodhd_symbol: "BSX.US"
name: "Boston Scientific Corporation"
currency: "USD"
status: "parked"
archetype: "special_situation"
source_channel: "manual"
mispricing_category: "temporary_problem"
added: "2026-12-09"
updated: "2026-12-09"

fair_value:
  bear: 40.0
  base: 55.0
  bull: 75.0
  weighted: 54.5
  weights: { bear: 0.30, base: 0.50, bull: 0.20 }
  method: "scenario_multiple"
  hurdle_rate: 0.09
  as_of: "2026-12-09"

triggers:
  action_price: 41.0
  historical_multiple_metric: "ev_ebitda"
  historical_percentile_max: 25

next_catalyst:
  date: "2027-02-01"
  event: "Q4 2026 earnings + FY27 guidance (plus WATCHMAN FDA label / CMS NCD)"

kill_criteria:
  - id: "organic_growth_collapse"
    description: "WATCHMAN decline proves structural (label/NCD denied or delayed past 2027) AND FY27 organic revenue growth guided below 5%"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    status: "ok"
  - id: "leverage_breach"
    description: "Net Debt / EBITDA exceeds 3.0x post-Penumbra deal"
    type: "numeric"
    metric: "net_debt_to_ebitda"
    operator: "gt"
    threshold: 3.0
    status: "ok"
---

# BSX — Boston Scientific

- **status:** parked
- **added:** 2026-12-09
- **source:** July 12 ProResearch screen (`research/analysis/BSX_analysis.md`) + FDA approval of SEISMIQ 4CE (Dec 2, 2026)

## Why it's interesting
A high-quality medical device franchise (~69% gross margin, 1.8x gross leverage) whose stock is down ~55% from its January 2026 high (~$100.90) after repeated guidance cuts. The market is pricing a permanent growth reset. The open question is how much of the damage is temporary (Q3 cyber incident, tariffs) versus structural (WATCHMAN reimbursement and CLOSURE-AF, Farapulse share loss in electrophysiology).

- **mispricing_category:** temporary_problem (partly) — but the WATCHMAN / EP share part may be structural, not yet proven either way
- **quality_check:** wide-portfolio, regulatory and physician-relationship moat; ROE ~14.8% is good, not elite; moat visibly under pressure in EP

## Triggers
- **action_price:** below ~$41 (≈25% margin of safety to the $54.50 probability-weighted fair value below)
- **next_catalyst:** Q4 2026 earnings + FY27 guidance (late Jan / early Feb 2027, exact date TBC) → ⚠️ set a calendar reminder "open watchlist/BSX.md". Also: WATCHMAN FDA label change and CMS NCD update, SEISMIQ launch (early 2027), Penumbra deal close
- **kill_criteria:** WATCHMAN decline proves structural (label/NCD denied or delayed beyond 2027) AND FY27 organic growth guided below ~5%; or Penumbra deal destroys value (dilution, leverage > 3x)

## Fair value recalculation (2026-12-09)

*These are my own scenario estimates, not company guidance. Multiples and probabilities are judgment calls.*

**Inputs (verified):** price ~$45 (early Dec 2026; 52-week low ~$39.57). FY26 adjusted EPS guide cut to $3.16–3.18 (was $3.43–3.49 earlier in the year; the July report assumed $3.36). Q3: revenue +1.5% organic, adjusted EPS $0.73 vs $0.80–0.82 guided; cyber incident cost ~300 bps of growth and $0.07 of EPS; ~$80M product-liability charge. Q4 guide: organic −1% to −3%. Management says it will be challenged to grow sales and EPS in 2027 ex-Penumbra.

| Scenario | FY27 EPS | P/E | Value | Probability |
|---|---|---|---|---|
| Bear: WATCHMAN/EP erosion is structural, flat-to-down EPS | $3.10 | 13x | ~$40 | 30% |
| Base: cyber and tariff effects fade, high-single-digit EPS growth, plus ~$0.02 from SEISMIQ | $3.42 | 16x | ~$55 | 50% |
| Bull: growth reaccelerates (WATCHMAN label), July-style FY27 EPS | $3.75 | 20x | ~$75 | 20% |

**Probability-weighted fair value: ~$54.50** (0.3×40 + 0.5×55 + 0.2×75), about **+21% vs $45**. Bear case is about −11%.

**Versus the July report:** $63.2 → ~$54.50 (−14%). Not an exact comparison: the July figure came from the InvestingPro report, while this one is my own multiple-based scenario set. It lands near the analyst consensus of roughly $50–61.

**SEISMIQ's contribution:** coronary IVL is a ~$1–1.5B market led by J&J's Shockwave. A 10–20% share is ~$150–300M of revenue, or ~$0.02–0.05 of EPS at maturity, worth ~$0.30–0.80 per share at 16x. That is ~1% of fair value. It helps defend the cath-lab franchise but does not fix the WATCHMAN and EP questions.

**Not included:** the pending Penumbra acquisition (excluded from guidance; its dilution, financing and leverage effects are unknown) and the $2B buyback.

## Observation log
- 2026-12-09: FDA approved SEISMIQ 4CE (Dec 2); sized at ~1% of fair value. Fair value recalculated to ~$54.50 (was $63.2 in July) after Q3 miss and guidance cut. Stock ~$45, still above action price ~$41
- 2026-10-28: Q3 miss (cyber incident, product-liability charge); FY26 EPS guide $3.16–3.18; stock fell ~8% to ~$41.50

## Open questions
- [ ] WATCHMAN: do the FDA label change and the CMS NCD update arrive on the guided 9–12 month timeline? Does concomitant-procedure growth outrun the standalone volume decline?
- [ ] How much of the Q3 miss is truly one-off (cyber, ~$80M liability charge) versus a lower run-rate?
- [ ] Penumbra: purchase price, financing, dilution, and the effect on leverage
- [ ] FCF: the July report had blank FCF lines. Confirm the ~$4B FY26 FCF guide survived the cuts
- [ ] Pull the primary Q3 8-K and the Q4 guidance in January to replace the secondary-source numbers above
- [ ] Compare against the alternative "just add BRK.B" before any action (per the pre-buy gate)
