# Sell / Hold Review (Owned Positions)

The counterpart of the [Pre-Buy Gate](PRE_BUY_GATE.md) for owned positions (`journal/portfolio/<TICKER_ID>.md`). Questions and statuses live in [`config/review_checklist.yaml`](config/review_checklist.yaml); policy rules live in [`journal/investment_policy.md`](journal/investment_policy.md).

> Full module specification: [`specs/07_decision_governance.md`](specs/07_decision_governance.md).

---

## When a Review Starts
- The daily digest (`digest/YYYY-MM-DD.md`) shows a **kill criterion fired or is close** for an owned ticker.
- **Price vs. fair value:** the price crosses `trim_above` / Bull IV, or drops sharply below fair value (potential add check).
- A **material event:** earnings miss, guidance cut, management change, heavy insider selling, or major M&A.
- The **scheduled review:** every owned position at least quarterly (or when `next_catalyst` passes), plus the 24-month time stop for special situations.

## Agent Rules
1. **One question at a time** from `config/review_checklist.yaml`. Do not advance until the current block is closed with facts and numbers.
2. **Zero tolerance for vague answers (`min_detail_check: true`).** *"Still a good business"* or *"it'll come back"* is rejected. Ask for the current number and source.
3. **Mandatory cross-check (Rule #0)** before and during the interview:
   - `journal/portfolio/<TICKER_ID>.md` (thesis + kill criteria)
   - `decisions/<TICKER_ID>_*.md` (original Pre-Buy Gate record)
   - `research/analysis/<TICKER_ID>_analysis.md`
   - `data/computed/<TICKER_ID>_metrics.json` (when present)
   - `journal/watchlist/` and `journal/decisions.md`
   - `BRK.B` benchmark metrics & tax/reallocation rules in `journal/investment_policy.md` (and `config/ips.yaml` when present)
   Flag any contradiction with file path and numbers, and record it in the protocol.
4. **A fired kill criterion** sets the default status to **`EXIT`** with **0h cooling-off required**. Holding requires a written, fact-based reason why the trigger no longer applies.
5. **Opportunity cost & tax check:** compare against a named alternative (`BRK.B` or best qualified watchlist candidate) with numbers, accounting for after-tax reallocation friction (e.g., 19% Polish capital gains tax).
6. **Behavior check is not optional.** Separate what changed in the business from what changed in the price/headlines, run the ±20% price-invariance check, and write a one-sentence pre-mortem.

## Saving the Record & Post-Review Updates
Save the protocol (with YAML frontmatter) to `decisions/<TICKER_ID>_review_YYYY-MM-DD.md` with one of four statuses:
- `HOLD_CONFIRMED`: thesis intact, valuation acceptable, no clearly superior use of capital.
- `TRIM`: thesis intact, but price is above `trim_above` / fair value or position is oversized relative to IPS limits.
- `EXIT`: a kill criterion fired, the thesis is broken, or a clearly superior opportunity clears the after-tax hurdle.
- `NEEDS_STRESS_TEST`: vague answers, gaps in the numbers, or unresolved contradictions.

After finishing the review:
1. Update `journal/portfolio/<TICKER_ID>.md`: current values of `kill_criteria`, updated `fair_value` / `trim_above`, and append one line to `## Review log`.
2. If the verdict is `TRIM` or `EXIT` (or a material `HOLD_REVIEW`), log an entry in `journal/decisions.md` referencing `decisions/<TICKER_ID>_review_YYYY-MM-DD.md`.
3. For **discretionary exits** (no kill criterion fired), wait out the **24-hour cooling-off period** before selling.
4. Record exact shares, execution price, fees, and NBP D-1 FX rates strictly in `my_portfolio/` (git-ignored) — never in Git-tracked files.
