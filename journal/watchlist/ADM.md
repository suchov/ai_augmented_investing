---
schema_version: 1
ticker_id: "ADM"
symbol: "ADM.L"
eodhd_symbol: "ADM.LSE"
name: "Admiral Group plc"
currency: "GBP"
status: "parked"
archetype: "special_situation"
source_channel: "manual"
mispricing_category: "temporary_problem"
added: "2026-10-05"
updated: "2026-10-05"

fair_value:
  bear: 25.01
  base: 36.01
  bull: 46.53
  weighted: 35.89
  weights: { bear: 0.25, base: 0.50, bull: 0.25 }
  method: "fcfe_dcf"
  hurdle_rate: 0.09
  as_of: "2026-10-05"

triggers:
  action_price: 25.12              # GBP (2,512p — 30% MoS to weighted IV)
  historical_multiple_metric: "pe_ttm"
  historical_percentile_max: 25

next_catalyst:
  date: "2027-03-05"
  event: "FY2026 full-year results (H2 UK motor recovery & COR check)"

kill_criteria:
  - id: "insurance_margin_erosion"
    description: "Further structural compression of insurance service margin below 15% or adverse FCA/Ogden intervention"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    status: "ok"
---

# ADM — Admiral Group plc (LSE: ADM)

**Status:** WATCH — do not buy. Price ≈ base-case IV, no margin of safety (MoS).
**Date of entry:** 2026-10-05
**Price at time of entry:** 3,588p (close on Oct 2, 2026); 52-week range 2,624–4,128p
**Sources:** FY2025 results (Mar 5, 2026); H1 2026 interim (Aug 6, 2026); Yahoo / Morningstar / MarketBeat (quotes, consensus); my own IV model (below)

---

## One-sentence thesis

The strongest underwriter in UK motor, which has weathered the soft pricing cycle better than the market (COR 78.5%, ROE 45%), but the market is already paying full price for that quality: this is a quality company at a fair price, not a fear-driven mispricing.

## Category

My reference Admiral case (fear applied to the whole business) worked when the stock traded at 2,600–2,900p. The low of 2,626p came on January 27, 2026, right after RBC cut to sector perform (target 3,100p instead of 3,600p). From that low the stock rose ~57% to 4,128p (August), and is now ~37% above the low. Most of the "fear discount" has already closed.

## Facts (primary sources)

- FY2025: PBT £957.9m (+16%), EPS 247.4p, DPS 205p, ROE 53%, solvency 193%
- H1 2026: PBT £429.2m (−18%), EPS 109.0p (−18%), COR 78.5%, insurance service margin 15.7% (was 18.8%), ROE 45%, solvency 190% after Flock (−8pp), excess capital ~£870m
- H1 distribution: dividend 70.5p (65% of post-tax profit) + £45m buyback; total ≈79% of profit (≈94% with the employee share plan)
- Guidance: FY2026 profit "broadly in line" with 2025, stronger H2 (rate increases earning through, lower reinsurance charges)
- H1 report: EPS 3% below consensus, but COR roughly 500bps better than expected; stock +3.8% on the day of the report
- Reason for the profit decline: soft UK motor market (2025 price cuts, 2026 competition), not a company-specific problem

## Valuation at 3,588p

P/E TTM ~16.5x; forward ~15x (my arithmetic from Yahoo's forward P/E); P/B ~7.3x; dividend yield ~4%. Morningstar: narrow moat, but the stock trades at a premium to their fair value (figure behind a paywall). MarketBeat consensus 3,814p (+6%; range 2,902–4,516p).

## IV: three scenarios

Method: PV of dividends + buyback, hurdle 9%. H2 2026 + 2027–2030 explicit, then terminal value (Gordon). Inputs I derived: tax ~24%, ~301m shares. The 25/50/25 weights are subjective.

| | Bear | Base | Bull |
|---|---|---|---|
| Story | Soft market drags on; loss inflation outpaces pricing | Rate increases earn through; margin ≈ flat; risks +5%/year | Harder market; margin grows; Europe and Admiral Money scale |
| EPS FY26 | 215p | 238p | 245p |
| EPS growth 2027–30 | −3%, 0%, +2%, +2% | +4%/year | +10%, +7%, +5%, +5% |
| Terminal growth | 2% | 3% | 3.5% |
| Payout | 85% | 85% | 90% |
| **IV per share** | **2,501p** | **3,601p** | **4,653p** |
| vs 3,588p | −30% | 0% | +30% |
| Impl. P/E on FY26 EPS | 11.6x | 15.1x | 19.0x |

**Weighted IV: 3,589p** (≈ the 3,588p price).

## Margin of safety

- MoS 25%: **2,692p**
- **MoS 30% (my checklist): 2,512p** — this ≈ the bear scenario (2,501p); at this price base and bull come for free
- Current price is ~43% above the MoS 30% price
- The January low of 2,626p was roughly in the MoS 25% zone

## Sensitivity

| Hurdle | Weighted IV | MoS 30% price |
|---|---|---|
| 8% | 4,307p | 3,015p |
| 9% | 3,589p | 2,512p |
| 10% | 3,078p | 2,155p |

Terminal value = 74–80% of the valuation, so the discount rate and terminal growth matter more than the choice of scenario.

## Model limitations

- Bear is not the worst case: I don't model FCA intervention, a harsh Ogden rate change, or a reserving surprise
- Excess capital (~£870m) is not added separately: the payout already distributes it
- Share count held constant; buyback treated as a distribution
- Scenario weights are my judgment, not data

## Comparison with BRK.B (required field)

BRK.B's IV is not calculated here with the same model, so it's not proven that ADM is better than buying more BRK.B. Rule: consider ADM only when the expected return from the MoS price exceeds BRK.B.

## Revisit_if

- Price ≤ 2,700p → resume the analysis (MoS ≥25%)
- Price ≤ 2,500p → buy zone (MoS 30%), but only after the checklist
- FY2026 results (~early March 2027, based on the Mar 5, 2026 timing): did H2 recover to the 2025 profit level → recalculate the scenario weights. Warning signs: further compression of the insurance service margin (now 15.7%), regulatory pressure
- UK motor turns from a soft market to a hard one (earn-through of rate increases visible in COR)

## Checklist

- [x] Thesis in one sentence
- [x] I understand how the company makes money
- [x] I know why the market is wrong: here it isn't wrong (price ≈ IV)
- [x] IV, 3 scenarios (model built together with Claude; assumptions need my review)
- [ ] **Margin of safety ≥30%: NOT met (need ≤2,512p)**
- [ ] **Pre-mortem: not written**
- [x] Exit/entry triggers defined (revisit_if)
- [ ] 48 hours between "interesting" and the order: not started (decision = WATCH)
