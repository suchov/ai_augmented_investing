# TICKER — Company Name

<!-- Owned position: thesis and kill criteria only. Position size, cost basis and P&L
     live in my_portfolio/ (git-ignored). Never put amounts in this file. -->

- **status:** owned
- **bought:** YYYY-MM-DD
- **buy_record:** `decisions/TICKER_YYYY-MM-DD.md` (the pre-buy gate protocol)

## Thesis
2-3 sentences. Enough that in 6 months, coming in "cold," you understand why we own this.

- **why_mispriced:** who was selling and why (from the gate)
- **quality_check:** moat, ROIC, management, in one line

## Valuation
- **fair_value:** $X (base) / $Y (bear) / $Z (bull), as of YYYY-MM-DD
- **trim_above:** price where the margin of safety is gone
- **analysis_history:** `research/analysis/TICKER_analysis.md`

## Kill criteria
<!-- Measurable triggers copied from the pre-buy gate. Update "current" at each review. -->
- [ ] trigger 1 (e.g., ROIIC < 10% two years in a row). **Current:** ...
- [ ] trigger 2 (e.g., Net Debt / EBITDA > 3x). **Current:** ...
- [ ] trigger 3 (e.g., gross margin down > 300 bps). **Current:** ...
- **action_if_triggered:** full exit | open a sell/hold review within 48h

## Monitoring
- **next_catalyst:** event + date
- **metrics_to_watch:** the numbers the daily digest should track for this company

## Review log
<!-- append-only, newest on top; one sentence per entry; full records in decisions/TICKER_review_YYYY-MM-DD.md -->
- YYYY-MM-DD: HOLD_CONFIRMED / TRIM / EXIT — one sentence
