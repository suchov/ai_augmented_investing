---
schema_version: 1
ticker_id: "WSE"
symbol: "WISE.L"
eodhd_symbol: "WISE.LSE"
name: "Wise plc"
currency: "GBP"
status: "passed"
archetype: "compounder"
source_channel: "manual"
mispricing_category: "other"
added: "2026-09-28"
updated: "2026-09-28"

fair_value:
  bear: null
  base: null
  bull: null
  weighted: null
  weights: { bear: 0.25, base: 0.50, bull: 0.25 }
  method: "dcf"
  hurdle_rate: 0.09
  as_of: "2026-09-28"

triggers:
  action_price: null               # deliberate PASS by governance rule (no price overrides governance failure)
  historical_multiple_metric: null
  historical_percentile_max: null

next_catalyst:
  date: "2027-02-01"
  event: "Scheduled PASS calibration review (revisit only on management change + clean disclosure cycle)"

kill_criteria:
  - id: "governance_disclosure_fail"
    description: "Governance/reputation risk & license revocation overhang — triggered PASS"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    status: "triggered"
---

# WSE — Wise plc

- **status:** passed
- **added:** 2026-09-28
- **source:** conversation in claude.ai (breakdown of the business and governance) → PASS entry in `decisions.md` 2026-09-28

## Why it's interesting

Cross-border payments on its own licensed infrastructure instead of correspondent banks. Economies of scale are passed on to the customer through lower transfer prices — a rare case where price-cutting reinforces the moat rather than eroding it. The business is high quality; the rejection came not from the business but from management.

- **mispricing_category:** — **not qualified as mispricing.** The price decline is explained by legal risks and the risk of license revocation, i.e. the market is reacting to a real fact, not being wrong. Regulatory_fear doesn't fit here: the fear is justified.
- **quality_check:** unit economics and moat — strong; governance — fails the filter. Concealing information during the listing is disqualifying regardless of the multiple.

## Decision

**PASS, 2026-09-28** — full entry in `decisions.md`.
Wording from the journal: *"maybe a good business but too much reputation risks and hiding information during IPO listings"* / *"a shame — it's a good business, but I need to be consistent"*.

This is a pass by rule, not by price. Price is not an argument in this case.

## Triggers

- **action_price:** — **none.** Deliberately: no price removes the governance problem. If I catch myself thinking "well, now it's cheap" — that's a rule violation, not a new thesis.
- **next_catalyst:** — (not actively tracking; a re-rating is not an event for me)
- **kill_criteria:** already triggered → status `passed`
- **revisit_if:** a change in management **plus** a documented change in disclosure practices (not statements, but facts: a new CEO/CFO, a regulatory resolution in the company's favor, a clean reporting cycle). Artem himself assessed the probability as low: *"difficult task"*.
- **review_date:** 2027-02-01

## Comparison with BRK.B (required field)

Doesn't pass. Confidence from the journal: I don't trust management → forward return < BRK.B by definition, because the foundation of trust in the capital allocator is missing. Buying more BRK.B is the better choice at any WSE price.

## Observation log

<!-- append-only, newest on top; one sentence per entry -->
- 2026-09-28: file was created by mistake as a byte-for-byte copy of `KSPI.md` — rewritten from `_TEMPLATE.md`.
- 2026-09-28: PASS. Good business, but reputational risks + license revocation risk + concealing information during the listing.

## Open questions

<!-- things to research in the next hyperfocus window -->
<!-- FILL IN from the claude.ai conversation — I don't have access to chat history -->
- [ ] Which exact episode is "hiding information during IPO listings" — date, source, wording of the allegation?
- [ ] Which regulator and which specific license is at risk of revocation? Is it an investigation, a warning, or already a sanction?
- [ ] Price at the time of the PASS and how far it has already fallen — so I can check the "market is right" calibration a year from now.
- [ ] Exchange/ticker: which listing is WSE? (it appears ambiguously in several places; pin it down)
- [ ] Do I have a written rule "governance fail = automatic pass"? If not, write it into `investment_policy.md`, because this case just applied it de facto.
