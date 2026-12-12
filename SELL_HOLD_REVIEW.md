# Sell / Hold Review (Owned Positions)

The counterpart of the [Pre-Buy Gate](PRE_BUY_GATE.md). Every owned position gets a review
when it is triggered (see below). Questions live in `config/review_checklist.yaml`.
**Draft. Edit the questions and rules to match how you want to decide.**

---

## When a review starts
- The daily digest shows a **kill criterion fired or is close** for an owned ticker.
- **Price vs fair value:** the price crosses `trim_above` or falls far below fair value.
- A **material event:** earnings miss, guidance cut, management change, insider selling, M&A.
- The **scheduled review:** every owned position at least quarterly, tied to its `next_catalyst`.

## Agent rules
1. **One question at a time** from the checklist. Do not advance until the block is closed with facts and numbers.
2. **No vague answers** (`min_detail_check`). "Still a good business" or "it'll come back" is rejected. Ask for the number.
3. **Mandatory cross-check** before and during the interview: `journal/portfolio/<TICKER>.md`, `research/analysis/<TICKER>_analysis.md`, `decisions/<TICKER>_*.md` (the original buy record), `journal/watchlist/` and `journal/decisions.md`. Flag any contradiction with the file and numbers, and record it in the protocol.
4. **A fired kill criterion** makes the default status `EXIT`. Holding requires a written, fact-based reason why the trigger no longer applies.
5. **Behavior check is not optional.** Separate what changed in the business from what changed in the price.

## Saving the record
Save to `decisions/<TICKER>_review_YYYY-MM-DD.md` with the status:
- `HOLD_CONFIRMED`: thesis intact, valuation acceptable, no better use of capital.
- `TRIM`: thesis intact, but price is above fair value or the position is oversized.
- `EXIT`: a kill criterion fired, the thesis is broken, or a clearly better use of capital exists.
- `NEEDS_STRESS_TEST`: vague answers, gaps in the numbers, or unresolved contradictions.

Then update `journal/portfolio/<TICKER>.md`: the `Current` values of the kill criteria, `fair_value`, and one line in the review log. For discretionary exits, wait out the cooling-off period (24h by default) before selling. Position sizes and trades are recorded only in `my_portfolio/`.
