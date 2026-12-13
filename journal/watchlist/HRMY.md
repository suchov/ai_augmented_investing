---
schema_version: 1
ticker_id: "HRMY"
symbol: "HRMY"
eodhd_symbol: "HRMY.US"
name: "Harmony Biosciences Holdings, Inc."
currency: "USD"
status: "active"
archetype: "special_situation"
source_channel: "manual"
mispricing_category: "complexity_overreaction"
added: "2026-11-20"
updated: "2026-11-20"

fair_value:
  bear: 30.7
  base: 43.8
  bull: 70.8
  weighted: 47.2
  weights: { bear: 0.25, base: 0.50, bull: 0.25 }
  method: "dcf"
  hurdle_rate: 0.09
  as_of: "2026-11-20"

triggers:
  action_price: 33.1               # 30% MoS to weighted IV (verify actual net cash & escrow first)
  historical_multiple_metric: "pe_ttm"
  historical_percentile_max: 25

next_catalyst:
  date: "2027-04-01"
  event: "FDA PDUFA for pitolisant GR (+ Q4 2026 report in Feb/Mar 2027)"

kill_criteria:
  - id: "early_generic_loe"
    description: "Adverse patent ruling or pediatric exclusivity denial brings generics before July 2030"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    status: "ok"
  - id: "patient_adds_stall"
    description: "Net WAKIX patient adds fall below 100 for two consecutive quarters"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    status: "ok"
  - id: "net_cash_drop"
    description: "Actual net cash falls below $0.85B after MSN escrow, debt, and R&D spending"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    status: "unverified"
---

# HRMY — Harmony Biosciences Holdings (Nasdaq: HRMY)

**Status:** WATCH — candidate. **Thesis type: finite-life asset** (WAKIX patent exclusivity expires ~2030). Price ≈ the MoS 30% price and ≈ my Bear scenario; checklist not complete (pre-mortem is a draft, cash/escrow/debt not verified).
**Date of entry:** 2026-11-20
**Price at time of entry:** $32.98 (close on November 19, 2026); market cap ~$1.94B; 52-week range $25.90–$43.49; P/E TTM 10.9 (EPS TTM $3.02); 2026 consensus EPS $3.93 (≈ 8.4x)
**Sources:** Q3 2026 press release and 8-K (Nov 4, 2026); 10-Q for Q3 2026; TipRanks / Investing.com / Earnings Whispers / Yahoo / Morningstar (quotes, consensus); my own IV model (below)

---

## One-sentence thesis

A single drug with strong demand (≈ $1B in revenue, +12% in Q3, 400 new patients) and cash of ≈ 53% of market cap, which the market prices roughly at my Bear scenario ahead of the 2030 loss of exclusivity: you're paying mostly for the cash plus an earnings tail.

## Thesis type and exit rule

This is **not a compounder and not a "temporary fear"**: the asset has an end date (LOE). So the sale is by date/event, not only by price. Proposal **[DECIDE]**: trim in pieces at a price ≥ base IV ($43.8) or 12 months before LOE (mid-2029), whichever comes first.

## Facts (primary sources)

- **Q3 2026:** WAKIX $268.9M (+12%), 9 months $745.6M vs $624.7M; patient adds 400, ≈ 9,350 average patients. 2026 guidance of $1.0–1.04B confirmed.
- **Earnings:** EPS $0.81 vs $0.87 a year ago and consensus ~$1.00–1.11. Cost of goods 30% of revenue (25% a year ago) due to new MSN royalties; operating expenses +17% to $134M, including a $25M milestone under the MSN license.
- **Balance sheet:** $1.05B of cash and investments (was $882.5M at end of 2025), $89M generated in Q3.
- **Pipeline:** positive preliminary BP-205 data (orexin-2 agonist); pitolisant GR: PDUFA April 1, 2027; pitolisant HD data in 2027.
- **Market reaction:** −5…−8% on the day of the report (from $37.02), close on November 19 at $32.98 (≈ −11% from the pre-report level).

## Patent timeline (LOE)

- Orange Book patents: '947 expires in September 2029, '197 in March 2030.
- Lupin and Novugen: generic license from July 2030 (if pediatric exclusivity applies), originally January 2030; earlier under certain conditions.
- MSN: license agreement dated February 25, 2026 (milestone and royalties); payment into escrow within 9 months of the agreement date (≈ end of November 2026), amount unknown to me.
- New formulations have patents potentially until 2044.
- "Patent rulings in February": mentioned in a review, not confirmed by me.

## IV: three scenarios

Method: DCF of free cash flow 2027–2036, hurdle 9%, tax 25%, ~59.5M shares, net cash $1.05B (debt and escrow not accounted for). BP-205 option added separately.

| | Bear | Base | Bull |
|---|---|---|---|
| Story | Generics from January 2030 or earlier, competition, new formulations weak | LOE in mid-2030, new formulations retain part of revenue | GR/HD expand the market, exclusivity on new formulations works |
| Revenue 2029 / 2031 | $1.15B / $0.35B | $1.32B / $0.68B | $1.44B / $1.17B |
| Operating margin | 28% → 10% | 30% → 20% | 32% → 27% |
| BP-205 (option) | $0 | $4 per share | $12 per share |
| **Value per share** | **$30.7** | **$43.8** | **$70.8** |
| vs $32.98 | −7% | +33% | +115% |

Weights 25/50/25 (subjective): **weighted $47.2** (at 35/50/15: $43.2; without BP-205: $42.2).

## Margin of safety

- MoS 25%: **~$35.4**; **MoS 30% (my checklist): ~$33.1** — the price of $32.98 is roughly at this level.
- Without BP-205, MoS 30% ≈ $29.5.

## Sensitivity to the discount rate

| Hurdle | Bear | Base | Bull | Weighted | MoS 30% price |
|---|---|---|---|---|---|
| 9% | $30.7 | $43.8 | $70.8 | $47.2 | $33.1 |
| 10% | $30.4 | $42.8 | $68.0 | $46.0 | $32.2 |
| 11% | $30.1 | $42.0 | $65.6 | $44.9 | $31.5 |
| 12% | $29.8 | $41.3 | $63.5 | $44.0 | $30.8 |

The result depends only weakly on the rate, because the cash flows are concentrated before 2030.

## What the market is pricing in

Cash = $17.6 per share, the rest of the price ≈ $15.3 (EV ≈ $0.9B ≈ 0.9x 2026 revenue). Reverse calculation: the price corresponds to a ~90% probability of the Bear scenario (the remainder split 2:1 Base:Bull).

## Pre-mortem (Claude's draft, needs my review)

| # | What went wrong | Early signal |
|---|---|---|
| 1 | Generics before July 2030 (the "earlier under certain circumstances" terms kicked in, new rulings against the patents) | New patent rulings, denial of pediatric exclusivity |
| 2 | Patient adds fall below ~100 per quarter, competition from orexin agonists | Net adds < 100 for two quarters in a row |
| 3 | Royalties and R&D eat into margin more than the model assumes | Cost of goods > 30% of revenue, operating margin below ~25% excluding one-time items |
| 4 | Actual cash is lower: MSN escrow, debt, pipeline spending | In the 10-K/10-Q: net cash < $0.85B |
| 5 | pitolisant GR/HD fail to convert patients, BP-205 fails | FDA rejection on April 1, 2027; weak BP-205 data |

## Model limitations

- Every $100M less net cash = −$1.7 per share; at $0.85B, Bear ≈ $27.4.
- The BP-205 option and competition scenarios (orexin agonists) are valued approximately; analyst consensus targets ($48 average, range $32–70) are based on different assumptions.
- My 28–33% margin is carried over from the normalized Q3 (excluding the $25M milestone), although R&D may grow.
- Not modeled: share buybacks, interest income on cash, tax changes.

## Opportunity-cost benchmark

BRK.B is no longer the benchmark (decision 2026-11-05). New benchmark **[DECIDE]**: a 9% hurdle or more, or the index return plus an edge of X pp.

## Revisit_if

- **April 1, 2027:** PDUFA for pitolisant GR.
- **Q4 report (~Feb/Mar 2027):** net adds, cost of goods %, R&D, 2027 guidance, net cash.
- **MSN escrow (≈ end of November 2026):** payment size and remaining cash.
- **Patent news:** any court rulings or statements about the LOE date; confirm what the "February rulings" mean.
- **BP-205:** next data; pitolisant HD (2027).
- **Price:** ≤ $33.1 — MoS 30% zone (once the checklist is complete); ≥ $43.8 (base IV) — trim in pieces; ≥ $47.2 (weighted) — exit.

## Checklist

- [x] Thesis in one sentence
- [x] I understand how the company makes money (one drug, WAKIX + pipeline)
- [x] I know what the market is pricing in: almost the Bear scenario ahead of LOE
- [x] IV, 3 scenarios (model built together with Claude; assumptions need my review)
- [~] **Margin of safety ≥30%: met at the margin ($33.1 vs $32.98), depends on actual cash**
- [~] **Pre-mortem: Claude's draft (above), needs my review**
- [x] Exit/entry triggers defined (revisit_if)
- [ ] 48 hours between "interesting" and the order: not started (decision = WATCH)
- [ ] Verify: debt, MSN escrow amount, what the "February rulings" mean
