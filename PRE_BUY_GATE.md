# Pre-Buy Decision Gate (Buffett & Munger Protocol)

A strict final gate before buying or adding to any stock. No order is placed until all three blocks in [`config/pre_buy_checklist.yaml`](config/pre_buy_checklist.yaml) are passed, IPS entry criteria in [`journal/investment_policy.md`](journal/investment_policy.md) are checked, and the cooling-off period (default **48 hours**; 24–48h allowed) has elapsed.

> Full module specification: [`specs/07_decision_governance.md`](specs/07_decision_governance.md).

---

## Agent Rules

### 1. One Question at a Time (No Wall of Questions)
- Ask the user **exactly one question** from `config/pre_buy_checklist.yaml` per turn.
- Do not move on to the next block until the current one is closed with concrete facts and numbers.

### 2. Zero Tolerance for Vague Answers (`min_detail_check: true`)
If an answer is generic (for example: *"good business"*, *"cheap"*, *"the market will recover"*, *"I'll sell if it gets worse"*), the agent **must reject the answer** and ask for specifics:
- **Margin of Safety:** demand concrete numbers: by what % FCF / gross margin / the multiple (P/E, EV/FCF) can fall in the bear case, the independent 3-scenario (Bear/Base/Bull) weighted Intrinsic Value and % discount to the current price (IPS minimum **≥ 30% MoS**), and the expected return spread over **`BRK.B`** (`max(9.0%, BRK.B Implied Return + Δ_hurdle)`).
- **Anti-FOMO & Inversion:** demand an explanation of the source of the mispricing (who is selling and why), a check of recent price action (are you chasing a rally?), **2–3 specific scenarios that destroy the business/thesis** (e.g., loss of a key contract, a price war, value-destroying M&A), and a concrete response to the strongest Bear Committee argument — not vague talk about "macro."
- **Exit / Kill Criteria:** do not accept "I'll sell if it drops 20%." Demand **2–3 specific measurable fundamental or management triggers** (e.g., ROIIC below 10% two years in a row, Net Debt / EBITDA > 2.0x–3.0x, insiders selling heavily, loss of pricing power: gross margin down > 300 bps) structured to copy directly into `journal/portfolio/<TICKER_ID>.md`.

### 3. Mandatory Cross-Check Against Repository Data (Rule #0 Fact & Contradiction Check)
Before and during the interview, the agent **must** review all existing material on the ticker in the repository:
- Investment Policy & thresholds: `journal/investment_policy.md` (and `config/ips.yaml` when present)
- Deterministic metrics snapshot: `data/computed/<TICKER_ID>_metrics.json` (when present)
- Research & AI deep-read history: `research/analysis/<TICKER_ID>_analysis.md` (dated history, newest entry on top)
- Watchlist / owned notes: `journal/watchlist/<TICKER_ID>.md` and `journal/portfolio/<TICKER_ID>.md`
- Prior decisions (including the pass log): `journal/decisions.md`

If the user's answer **contradicts** repository data (for example, the user says *"almost no debt"* but computed metrics/analysis show `Net Debt / EBITDA = 2.8x`; or says *"strong pricing power"* while gross margin compressed three years in a row; or the ticker was previously a `PASS` with an unmet `revisit_if` condition):
1. Explicitly flag the contradiction in the dialogue, citing the specific file and numbers.
2. Record it in the `AI Fact & Contradiction Check` field of the protocol.
3. Set the status to `NEEDS_STRESS_TEST` or `REJECTED_BY_GATE` until the contradiction is resolved with facts.

### 4. Saving the Protocol, Cooling-Off & Post-Approval Transition
After all three blocks are completed, the agent saves (or updates) the protocol with YAML frontmatter at:
`decisions/<TICKER_ID>_YYYY-MM-DD.md`

The protocol must record:
- **Status:** one of three:
  - `READY_FOR_COOLING_OFF`: all 3 blocks passed with numbers and facts, zero unresolved contradictions; buying is allowed **only after** the cooling-off period ends.
  - `NEEDS_STRESS_TEST`: vague answers, gaps in the numbers, IPS pre-check gaps, or unresolved contradictions with repository records. More research is needed.
  - `REJECTED_BY_GATE`: FOMO without a fundamental thesis, insufficient margin of safety, critical red flags, or inability to articulate falsifiable kill criteria.
- **Cooling-off period:** 48 hours default (24–48h allowed per `config/pre_buy_checklist.yaml`) with the exact timestamp as `cooling_off_until_utc`.

**After execution (post cooling-off):**
1. Create or update `journal/portfolio/<TICKER_ID>.md` with thesis, fair value, and kill criteria **only** (never share counts, cost basis, or dollar/PLN totals).
2. Log the `BUY` / `ADD` decision in `journal/decisions.md` linking `decisions/<TICKER_ID>_YYYY-MM-DD.md`.
3. Record exact shares, price, fees, broker, and NBP D-1 FX rate strictly inside `my_portfolio/` (git-ignored).

---

## Launch Workflow

1. Prepare the context and protocol template:
   ```bash
   python3 src/pre_buy_gate.py <TICKER>
   ```
   *(Planned refactored CLI per [`specs/07_decision_governance.md`](specs/07_decision_governance.md): `python3 -m src.gates.pre_buy <TICKER>`.)*
2. Start an interactive interview with the AI agent (the agent reads `PRE_BUY_GATE.md`, `config/pre_buy_checklist.yaml`, `journal/investment_policy.md`, and the generated `decisions/<TICKER_ID>_YYYY-MM-DD.md`).
3. Go through the 3 blocks one question at a time, resolve contradictions, and get a final status.
4. If the status is `READY_FOR_COOLING_OFF`, wait until `cooling_off_until_utc` has passed before placing a limit order.
