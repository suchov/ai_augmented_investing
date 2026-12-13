---
schema_version: 1
ticker_id: "KSPI"
symbol: "KSPI"
eodhd_symbol: "KSPI.US"
name: "Joint Stock Company Kaspi.kz"
currency: "USD"
status: "parked"
archetype: "special_situation"
source_channel: "manual"
mispricing_category: "complexity_overreaction"
added: "2026-08-03"
updated: "2026-08-03"

fair_value:
  bear: null
  base: null
  bull: null
  weighted: null
  weights: { bear: 0.25, base: 0.50, bull: 0.25 }
  method: "dcf"
  hurdle_rate: 0.09
  as_of: "2026-08-03"

triggers:
  action_price: 70.0               # accelerate analysis below $70 with unchanged fundamentals (needs IV first)
  historical_multiple_metric: "pe_ttm"
  historical_percentile_max: 25

next_catalyst:
  date: "2027-02-28"
  event: "FY2026 results (test funding cost absorption, NPL trend, Türkiye/Hepsiburada)"

kill_criteria:
  - id: "credit_quality_deterioration"
    description: "NPLs keep rising above 7% with falling coverage and rising cost of risk"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    status: "warning"
  - id: "governance_sanctions"
    description: "Material adverse ruling in class action or confirmed governance / sanctions breach"
    type: "qualitative"
    metric: null
    operator: null
    threshold: null
    status: "unverified"
---

# KSPI — Kaspi.kz (Nasdaq ADR)

**Status:** WATCH — do not buy. The checklist STOP questions are not cleared (see below).
**Date of entry:** 2026-08-03
**Price at time of entry:** ~$86.5 (verify before revisit)
**Sources:** 1Q 2026 release (ir.kaspi.kz/media/1Q_2026_Results.pdf, May 11, 2026); AI-pipeline report research/analysis/KASPI_analysis.md.md

---

## One-sentence thesis

The market has re-rated Kaspi from a compounder to a "single-country lender" (P/E ~7) through the optics of consolidation accounting: Hepsiburada, which deliberately runs at EBITDA breakeven, inflates revenue (+31%) without profit (−1% NI), and it looks like a broken profit engine even though the core is growing.

## Mispricing category

Complexity-driven overreaction (consolidation optics) + geopolitical fear (Kazakhstan/sanctions) + short-seller overhang (Culper → class action, Dec 2024). The closest analog in my history: Admiral — fear applied to the whole business. But here the fear is partly justified — see watch items.

## Bridge: +31% revenue → −1% net income (broken down 2026-08-03)

1Q'25 → 1Q'26, KZT: revenue 821.9B → 1,080.6B (+258.8B); NI 254.0B → 251.9B.

| Component | Impact | Nature |
|---|---|---|
| COGS +111.7B (Hepsiburada full quarter, ~one-third of GMV = 1P retail, deliberate breakeven) | −4.4pp margin | Mechanical, benign |
| Interest expense +84.9B (deposits +220bps → 14.3%) | −2.5pp margin | Cyclical; management: "fully absorbed by year-end" — VERIFY on FY |
| Tax: effective rate 17.4% → 21.8% (~14B NI) | turned +5% pre-tax into −1% NI | Permanent, but a one-time step |
| Tech + S&M +30.4B | −0.9pp | Investment, partly Türkiye |

Geography: Türkiye contributed ~140B of the 259B revenue increase (>50%) at ~zero profit by design.

**The core is intact:** Fintech EBITDA +12% despite the funding shock; cost of risk 0.7% (was 0.6%); yield stable at ~6%; portfolio +23%; Marketplace EBITDA +12%; dividend reinstated (KZT 850/ADS, payout 64% — the 2025 pause was funding Hepsiburada, not a problem). Lomtadze is buying more alongside Tencent.

## Watch items (what could break the thesis)

1. **NPL 6.6% ↑ from 6.1% (FY2025) with coverage declining.** Management's explanation — mix shift toward auto/merchant loans + better collections. A classic pattern that is usually fine, but sometimes is the first frame of a credit problem. Duration rose 7.9 → 9.3 months: losses are recognized later, so the net CoR of 0.7% has a built-in lag.
2. **Payments ex-growth:** take rate 1.09% → 1.03%, EBITDA flat at KZT 90B. The original toll booth has matured.
3. **Governance:** class action over Russian exposure and related-party dealings (Kaspi denies). Related-party dealings at a company that is national payment infrastructure are not easily discounted.
4. **KZT depreciation** hits the USD ADR regardless of KZT results.
5. **Türkiye:** competition from Trendyol/Amazon; risk of a permanent "investment year."

## Comparison with BRK.B (required field)

Not proven that KSPI > buying more BRK.B. Two areas outside my circle of competence at once: Kazakh consumer credit + Turkish e-commerce. In insurance (PGR, Admiral, Kinsale) I have an edge; here I don't. If I buy — only satellite size, and only after my own IV calculation.

## Revisit_if

- **2Q 2026 interim release (~end of August 2026 — SOON):** detailed release under the new disclosure schedule. Check: NPL trend, cost of risk, coverage, Fintech NIM, segment margins.
- **FY 2026:** test of the claim "funding costs fully absorbed by year-end." If not — the cyclicality thesis weakens.
- **Price < ~$70** with unchanged fundamentals → accelerate the analysis.
- **Class action resolution** in either direction.

## Checklist STOP questions — status

- [x] Thesis written in one sentence
- [x] I understand how the company makes money (Payments / Marketplace / Fintech — profit is in Fintech)
- [x] I know why the market is wrong (consolidation optics; but partly NOT wrong — the tax step is permanent, Payments has matured)
- [ ] **Intrinsic value calculated BY ME, 3 scenarios — NO**
- [ ] **Margin of safety ≥ 30% — undetermined without IV**
- [ ] **Pre-mortem — not written**
- [x] Exit/entry triggers defined (revisit_if above)
- [ ] 48 hours between "interesting" and the order — timer not started, because decision = WATCH

**Next step if I come back:** calculate IV with three scenarios (bear: structural compression, ~20% net margin lender, low-single-digit growth; base: tax step + cyclical funding, core compounds; bull: Türkiye works out) → pre-mortem → then the checklist.
