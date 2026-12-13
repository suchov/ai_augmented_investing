---
schema_version: 1
ticker_id: "AXP"
symbol: "AXP"
eodhd_symbol: "AXP.US"
name: "American Express Company"
currency: "USD"
status: "parked"
archetype: "compounder"
source_channel: "manual"
mispricing_category: "temporary_problem"
added: "2026-10-05"
updated: "2026-10-05"

fair_value:
  bear: 242.0
  base: 345.0
  bull: 420.0
  weighted: 338.0
  weights: { bear: 0.25, base: 0.50, bull: 0.25 }
  method: "fcfe_dcf"
  hurdle_rate: 0.09
  as_of: "2026-10-05"

triggers:
  action_price: 237.0              # 30% MoS to weighted IV at 9% hurdle
  historical_multiple_metric: "pe_ttm"
  historical_percentile_max: 25

next_catalyst:
  date: "2026-10-23"
  event: "Q3 2026 results (EPS guidance, credit quality, card fee growth)"

kill_criteria:
  - id: "premium_franchise_erosion"
    description: "Sustained deceleration in billed business / card fees or severe credit-loss deterioration"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    status: "ok"
---

# AXP — American Express Company (NYSE: AXP)

**Status:** WATCH — do not buy. At a 9% hurdle the price is below weighted IV, but there is no 30% MoS; at a 10% hurdle the price ≈ fair value.
**Date of entry:** 2026-10-05
**Price at time of entry:** $301.51 (Oct 5, 2026); market cap ~$204B; 52-week range $290.97–$387.49; −18% YTD (was $370.04 on Jan 1)
**Sources:** Q1 2026 and Q2 2026 8-K (SEC); Q2 earnings call; Yahoo / Robinhood / MarketBeat (quotes); TheFly / Investing.com / TipRanks (analyst actions); my own IV model (below)

---

## One-sentence thesis

A premium card franchise with 36% ROE and double-digit revenue growth, which the market has marked down ~20% from its July peak on concerns about premium and white-collar customers (AI scare, credit normalization), even though the reported numbers don't yet confirm those concerns.

## Category

Multiple compression on sector fears (consumer lending, AI), with no delivered deterioration in the numbers. Closer to Broadridge/Adyen in structure than to Fiserv: guidance wasn't cut. But a difference: EPS guidance wasn't raised either, and the excess revenue is being reinvested in marketing and technology.

## Facts (primary sources)

- Q2 2026: revenue $19.64B (+10%, fourth consecutive double-digit quarter), EPS $4.53 (+11%, consensus $4.40), net income $3.1B, ROE 36%, billed business +9% FX-adj (fastest in three years)
- Q1 2026: EPS $4.28 (+18%)
- H1 EPS = $8.81. FY2026 guidance: EPS $17.30–17.90 (unchanged), revenue growth raised to ~10%
- Capital in Q2: $2.9B returned ($0.6B dividends + $2.2B buyback), ≈94% of net income; average share count −3% y/y
- H2: marketing +~10%, operating expenses +mid-single-digit for the year, VCE ratio 44–45%; card fee growth to accelerate in Q3 and reach high-teens
- Fitch upgraded the rating to A+ (Oct 1, 2026); Sep 30: launch of the updated Amex Corporate with AI (a response to fintech competitors)
- Dividend $0.95/quarter ($3.80/year, ~1.26%); ex-dividend Oct 9

## Why the market is cautious

- BTIG (Sell, target $285 since March): erosion of the premium base through competition, weakness in super-prime (young white-collar), "AI Scare," commercial product weaker than fintech
- Premium consumer debate (BofA vs Barclays): resilience vs credit normalization
- Targets were trimmed ahead of Q3: Barclays $342, Evercore $320, Citi $340, UBS $345; average 1-year target ~$375

## Valuation at $301.51

P/E TTM 18.4x (EPS TTM $16.48); 17.1x on the FY26 guidance midpoint; ~15.7x on my base 2027 EPS. Beta ~1.09–1.18.

## IV: three scenarios

Method: PV of dividends + buyback, hurdle 9%. Q4 2026 + Q3 dividend + 2027–2031 explicit, then terminal value (Gordon). Growth = net income on a constant share count (no double-counting of buyback). The 25/50/25 weights are subjective.

| | Bear | Base | Bull |
|---|---|---|---|
| Story | Premium erosion + credit normalization; weak 2027 | Revenue ~10%, margin holds, growth fades to GDP+ | Premium momentum compounds; operating leverage returns |
| EPS FY26 | $17.30 | $17.60 | $17.90 |
| EPS growth 2027–31 | −8%, +2%, +5%, +5%, +4% | +9%, +8%, +7%, +6%, +5% | +12%, +11%, +10%, +8%, +6% |
| Terminal growth | 3% | 3.5% | 4% |
| Payout (explicit / terminal) | 85% / 85% | 90% / 85% | 90% / 85% |
| **IV per share** | **$242** | **$345** | **$420** |
| vs $301.51 | −20% | +14% | +39% |
| Impl. P/E on FY26 EPS | 14.0x | 19.6x | 23.4x |

**Weighted IV: $338** (≈ 12% above the price).

## Margin of safety

- MoS 25%: **$253**
- **MoS 30% (my checklist): $237** — ≈ the bear scenario ($242)
- Current price is ~21% above the MoS 30% price
- The 52-week low ($290.97) is well above both MoS levels

## What's priced in

At a 9% hurdle the market pays less than base: if I cut my base growth by 3pp each year, IV ≈ $304 (≈ the price). That is, the price implicitly bakes in EPS growth of ~6%, 5%, 4%, 3%, 2% instead of my 9%, 8%, 7%, 6%, 5%.

## Sensitivity

| Hurdle | Weighted IV | MoS 30% price |
|---|---|---|
| 8% | $413 | $289 |
| 9% | $338 | $237 |
| 10% | $287 | $201 |
| 11% | $249 | $174 |

AXP's beta is higher than ADM's, so 10% is the more honest hurdle; at that level the price is ≈5% above weighted IV (fair or slightly expensive). Terminal value = 74–78% of the valuation. Base at a 9% hurdle and terminal growth of 2.5% / 4.5%: $302 / $406.

## Model limitations

- Bear = a moderate recession, not a severe credit crisis
- I don't model regulatory risks (interchange, interest rate caps)
- Payout 90%→85% is my assumption (they currently return >90%)
- Scenario weights are my judgment
- Q3 (Oct 23) may change the inputs

## Comparison with BRK.B (required field)

BRK.B's IV is not calculated here with the same model, so it's not proven that AXP is better than buying more BRK.B. Rule: consider AXP only when the expected return from the MoS price exceeds BRK.B.

## Revisit_if

- **Oct 23, 2026 (Q3 results): first checkpoint.** Check: whether the EPS guidance of $17.30–17.90 and ~10% revenue growth remain; credit quality (write-offs, reserves); card fee growth heading toward high-teens; marketing +10% in H2 vs the return; commercial/corporate volumes (the weak spot per BTIG); pace of capital return
- Price ≤ $253 → resume the analysis (MoS ≥25%)
- Price ≤ $237 → buy zone (MoS 30%), but only after the checklist
- Recalculate at a 10% hurdle if I choose a higher required return

## Checklist

- [x] Thesis in one sentence
- [x] I understand how the company makes money
- [x] I know why the market is cautious (premium/AI/credit), but the reported numbers don't yet confirm it
- [x] IV, 3 scenarios (model built together with Claude; assumptions need my review)
- [ ] **Margin of safety ≥30%: NOT met (need ≤$237)**
- [ ] **Pre-mortem: not written**
- [x] Exit/entry triggers defined (revisit_if)
- [ ] 48 hours between "interesting" and the order: not started (decision = WATCH)
