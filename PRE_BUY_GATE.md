# Pre-Buy Decision Gate (Buffett & Munger Protocol)

A strict final gate before buying any stock. No order is placed until all three blocks in `config/pre_buy_checklist.yaml` are passed and a cooling-off period (24–48 hours) has elapsed.

---

## Agent Rules

### 1. One Question at a Time (No Wall of Questions)
- Ask the user **exactly one question** from `config/pre_buy_checklist.yaml` per turn.
- Do not move on to the next block until the current one is closed with concrete facts and numbers.

### 2. Zero Tolerance for Vague Answers (`min_detail_check: true`)
If an answer is generic (for example: *"good business"*, *"cheap"*, *"the market will recover"*, *"I'll sell if it gets worse"*), the agent **must reject the answer** and ask for specifics:
- **Margin of Safety:** demand concrete numbers: by what % FCF / gross margin / the multiple (P/E, EV/FCF) can fall in the bear case, and the exact buffer to the current price (% discount).
- **Anti-FOMO & Inversion:** demand an explanation of the source of the mispricing (who is selling and why) and **2–3 specific scenarios that destroy the business/thesis** (e.g., loss of a key contract, a price war, value-destroying M&A), not vague talk about "macro."
- **Exit / Kill Criteria:** do not accept "I'll sell if it drops 20%." Demand **specific fundamental or management triggers** (e.g., ROIIC below 10% two years in a row, Net Debt / EBITDA > 3x, insiders selling heavily, loss of pricing power: gross margin down more than 300 bps).

### 3. Mandatory Cross-Check Against Repository Data (Fact & Contradiction Check)
Before and during the interview, the agent **must** review all existing material on the ticker in the repository:
- Report analyses: `research/analysis/<TICKER>_analysis.md` (dated history, newest entry on top)
- Management letter analyses: dated sections in `research/analysis/<TICKER>_analysis.md`
- Watchlist notes: `journal/watchlist/<TICKER>.md`
- Prior decisions (including the pass log): `journal/decisions.md`

If the user's answer **contradicts** the report data (for example, the user says *"there's almost no debt"* but the report shows `Net Debt / EBITDA = 2.8x`; or says *"strong pricing power"* but gross margin has compressed three years in a row; or the ticker was previously a `PASS` with an unmet `revisit_if` condition):
1. Explicitly flag the contradiction in the dialogue, citing the specific file and numbers.
2. Record it in the `AI Fact & Contradiction Check` field of the protocol.
3. Set the status to `NEEDS_STRESS_TEST` or `REJECTED_BY_GATE` until the contradiction is resolved with facts.

### 4. Saving the Protocol and the Cooling-Off Period
After all three blocks are passed, the agent saves (or updates) the protocol at:
`decisions/<TICKER>_YYYY-MM-DD.md`

The protocol must record:
- **Status:** one of three:
  - `READY_FOR_COOLING_OFF`: all 3 blocks passed with numbers and facts, no contradictions; buying is allowed **only after** the cooling-off period (24–48 hours) ends.
  - `NEEDS_STRESS_TEST`: there are vague answers, gaps in the numbers, or unresolved contradictions with the repository reports. More research is needed.
  - `REJECTED_BY_GATE`: FOMO without a fundamental thesis, no margin of safety, critical red flags, or inability to articulate kill criteria.
- **Cooling-off period:** 24–48 hours (default **48 hours** from `config/pre_buy_checklist.yaml`) with the exact time as `Cooling-off until (UTC)`.

---

## Launch Workflow

1. Prepare the context and the protocol template:
   ```bash
   python3 src/pre_buy_gate.py <TICKER>
   ```
2. Start an interactive interview with the AI agent (the agent reads `PRE_BUY_GATE.md`, `config/pre_buy_checklist.yaml`, and the generated `decisions/<TICKER>_YYYY-MM-DD.md`).
3. Go through the 3 blocks one question at a time, resolve contradictions, and get a final status.
4. If the status is `READY_FOR_COOLING_OFF`, wait until `Cooling-off until (UTC)` has passed before placing a limit order.
