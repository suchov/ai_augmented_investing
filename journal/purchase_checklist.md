# Pre-Purchase Checklist (Quick Human Reference)

> **Canonical rules & numeric thresholds:** [`investment_policy.md`](investment_policy.md) (mirrored in `config/ips.yaml` per [`specs/01_data_state.md`](../specs/01_data_state.md) and [`specs/07_decision_governance.md`](../specs/07_decision_governance.md)).
> **Mandatory final gate before any order:** [`../PRE_BUY_GATE.md`](../PRE_BUY_GATE.md) (`python3 src/pre_buy_gate.py <TICKER>` → `decisions/<TICKER_ID>_YYYY-MM-DD.md`).
>
> Rule: Any "no" on Section 0 = stop; do not buy today. Never record share counts, cost basis, or currency totals in Git-tracked `journal/` files — log execution amounts exclusively in `my_portfolio/` (git-ignored).

**Ticker:** ___ **Date:** ___ **Market price (normalized currency):** ___

---

## Section 0 — STOP Questions (IPS Mandatory Entry Criteria; any "no" = stop)

- [ ] **Archetype & thesis:** Classified as `special_situation` or `compounder`, with a one-sentence thesis recorded?
- [ ] **Circle of competence:** Can I explain how the company makes money in 2 minutes without notes?
- [ ] **Temporary, fixable drawdown:** Do I know *why* the market is wrong right now (who is selling and why), and verified unit economics are intact (no structural disruption or serial guidance cuts)?
- [ ] **Independent valuation:** Did *I* calculate a 3-scenario (Bear 25% / Base 50% / Bull 25%) Intrinsic Value at a 9.0% baseline hurdle rate (plus Reverse DCF) — before anchoring on AI or analyst targets?
- [ ] **Margin of safety ≥ 30%:** Is `Market Price ≤ 0.70 × Weighted IV`?
- [ ] **BRK.B Benchmark Test:** Does expected annualized return over 3–5 years clear `max(9.0%, BRK.B Implied Return + Δ_hurdle)` net of tax and friction?
- [ ] **Adversarial pre-mortem & Bear Committee:** Written pre-mortem ("Why this fails") + response to the strongest AI Bear Committee argument?
- [ ] **Exit / kill criteria:** 2–3 measurable fundamental exit triggers (`kill_criteria` / `revisit_if`) defined and written down?
- [ ] **Pre-Buy Gate & 48h cool-off:** Passed [`../PRE_BUY_GATE.md`](../PRE_BUY_GATE.md) (`READY_FOR_COOLING_OFF`) and waited out the **48-hour cooling-off period** after finishing research/gate?

---

## Section 1 — Business & Economic Moat

- [ ] Identifiable moat source: switching costs / network effects / brand / regulatory license / cost leadership / distribution scale / data?
- [ ] Durable economics over 5–10 years: consistently high ROIC (`≥ 15%`), stable gross margins (pricing power through inflation)?
- [ ] Retained earnings reinvested at high incremental returns (`ROIIC ≥ 15%`) OR returned via accretive buybacks/dividends?
- [ ] Main competitors identified — why won't they erode returns over the next 5 years?

**Business red flags (require explicit stress-testing or automatic pass):**
- [ ] Customer concentration (> 20% of revenue from 1–2 customers)
- [ ] Industry in structural decline (not cyclical)
- [ ] Apparent cheapness based on peak-cycle or one-off earnings (value cyclicals on mid-cycle normalized earnings)

---

## Section 2 — Management & Governance

- [ ] Owner-oriented capital allocation over the last 3–5 years (accretive reinvestment, counter-cyclical buybacks, no empire-building M&A)?
- [ ] Meaningful insider alignment/ownership and no unexplained cluster insider selling?
- [ ] Management candor verified from primary filings / shareholder letters (admits mistakes, tracks promises, zero executive turmoil or governance red flags)?
- [ ] Compensation aligned with per-share value creation (not revenue growth at any cost)?

---

## Section 3 — Financial Safety (IPS Criterion #3)

- [ ] **Non-financials:** Net cash or `Net Debt / EBITDA ≤ 2.0x`, with no major refinancing walls within the next **24–36 months**?
- [ ] **Financials (insurers, lenders, payment processors):** Capital adequacy verified directly (solvency ratio, CET1, reserve redundancy, liquidity) and valued on FCFE?
- [ ] **Cash conversion & earnings quality:** 5-year FCF (or **Owner Earnings** for high-reinvestment compounders) converts cleanly from Net Income; GAAP vs. Adjusted EPS, SBC dilution, and interest-income contribution audited?
- [ ] Will the business survive a 2-year recession without diluting shareholders?

---

## Section 4 — Thesis-Specific Risks & Adversarial Pass

- [ ] Regulatory / litigation / AI disruption risks quantified as % of business exposed (not hand-waved).
- [ ] **Bear Committee check:** Strongest argument for permanent capital loss identified and answered with primary-source facts (not hope).

---

## Section 5 — Portfolio Fit & Execution Discipline (IPS Sections 5–7)

- [ ] **No idle cash drag:** Funded by trimming `BRK.B` (in planned tranches) or deploying non-emergency investable cash — **never** touching the external emergency cash reserve.
- [ ] **Position sizing (IPS targets):** Initial size `≥ 3–5%` (meaningful enough to matter), single active position within IPS cap (`[DECIDE: 20–30%]` max), industry exposure `≤ 25%`, active satellites within target count (`3–6`).
- [ ] **Drawdown pre-commitment:** Written plan for a `−35%` drawdown without panic selling.
- [ ] **Limit order discipline:** Limit order at `≤ Target Buy Price` (no chasing rallies); scale in tranches where appropriate.
- [ ] **Post-execution logging:**
  - Public thesis & kill criteria → `journal/portfolio/<TICKER_ID>.md` (NO share counts or currency totals).
  - Decision entry → `journal/decisions.md` (linking `decisions/<TICKER_ID>_YYYY-MM-DD.md`).
  - Private trade ledger (shares, price, broker, fees, NBP D-1 FX rate for PLN cost basis) → `my_portfolio/` (git-ignored).

---

## Final Behavioral Check

> **If the market closed for 3 years tomorrow — would I calmly hold this business?**

- [ ] Yes → proceed only after the 48-hour cooling-off timestamp (`cooling_off_until_utc`) has elapsed.
- [ ] No → do not buy; keep on watchlist or log a `PASS` with `revisit_if` in [`decisions.md`](decisions.md).
