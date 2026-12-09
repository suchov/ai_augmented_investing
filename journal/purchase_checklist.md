# Pre-Purchase Checklist

> Rule: no order is placed until every section is completed.
> Any "no" on the STOP questions = I don't buy today. The company isn't going anywhere, and if it does — there will be another one.
> The completed checklist is stored together with the journal entry.
> Mandatory final gate before an order: [`../PRE_BUY_GATE.md`](../PRE_BUY_GATE.md) (`python3 src/pre_buy_gate.py <TICKER>` → `decisions/<TICKER>_YYYY-MM-DD.md`).

**Ticker:** ___ **Date:** ___ **Price at time of checklist:** ___

---

## Section 0 — STOP questions (any "no" = stop)

- [ ] Is the thesis written in the journal in one sentence?
- [ ] Do I understand how the company makes money? (can I explain it in 2 minutes without notes)
- [ ] Do I know WHY the market is wrong right now? (who is selling and why)
- [ ] Intrinsic value calculated BY ME (not InvestingPro, not analysts), 3 scenarios?
- [ ] Margin of safety ≥ 30% to the base case?
- [ ] Pre-mortem written?
- [ ] Exit triggers defined and written down?
- [ ] Is this decision NOT being made on the day I saw the idea? (minimum 48 hours between "interesting" and the order)

---

## Section 1 — Business (Buffett's questions)

- [ ] Is there an identifiable moat? Type: switching costs / network effects / brand / regulatory / cost advantage / data
- [ ] Are earnings stable and trending upward (5-10 years)?
- [ ] Conservative financing? Net Debt / EBITDA < 3
- [ ] ROIC > 15% consistently (not one good year)?
- [ ] Can the company raise prices with inflation without losing customers?
- [ ] Are retained earnings reinvested at high returns OR returned through buybacks?
- [ ] Who are the main competitors and why won't they eat this company within 5 years?

**Business red flags (each one = a deduction from conviction):**
- [ ] Revenue depends on 1-2 customers (>20% from one)
- [ ] The industry is in structural decline (not cyclical!)
- [ ] The "cheapness" rests on a single abnormally profitable year

## Section 2 — Management and insiders

- [ ] Insider ownership > 5-10%?
- [ ] Insiders over the last 6 months: buying / neutral / selling in a cluster
  - One-sided cluster selling (like GDDY: 22 sells, 0 buys) = a serious negative
- [ ] Capital allocation history: what has management done with cash over the last 5 years? (buyback at a low price = positive; M&A at the peak = negative)
- [ ] What is management compensation tied to? (EPS/TSR = ok; revenue growth at any cost = negative)

## Section 3 — Financial safety

- [ ] FCF positive and > net income on average over 5 years? (if not — why aren't earnings converting to cash?)
- [ ] Current liabilities < current assets? (if not — is there an explanation and liquidity?)
- [ ] Debt maturities: is there a large refinancing wall in the next 2 years?
- [ ] Will the company survive 2 years of recession without diluting shareholders?

## Section 4 — Thesis-specific risks

- [ ] Regulatory risk: what % of the business is actually affected? ___% (Admiral lesson: quantify, don't fear)
- [ ] AI/technological disruption: real on a 5-year horizon or headline fear?
- [ ] Litigation: does the case have substance or is it ambulance chasing?
- [ ] What do I know about this industry that the average analyst doesn't? (if "nothing" — why do I think I see what they missed?)

## Section 5 — AI Committee (adversarial pass)

- [ ] Ran the thesis through the bear prompt: "Find the strongest arguments for why this investment will lose money. What is the market seeing correctly that I'm missing?"
- [ ] Strongest bear argument: ___
- [ ] My answer to it: ___
- [ ] If there's no answer — this isn't a position, it's hope.

## Section 6 — Sizing and execution

- [ ] Conviction honestly determined: L / M / H / VH
- [ ] Size matches conviction (L≤2%, M≤4%, H≤6-8%, VH≤10-15%)?
- [ ] Size is such that at -50% I will NOT sell in a panic? (if not — reduce it)
- [ ] Limit order, not market
- [ ] Entry price ≤ my target buy price? (if the price got away — do NOT chase. The Admiral lesson works both ways: limit discipline cost me profit once, but it saves me from FOMO ten times)
- [ ] Entry in 2-3 tranches, not in one day (for positions > 3% of the portfolio)
- [ ] Broker chosen with these in mind: exchange access / commission / FIFO consequences on a future sale
- [ ] NBP D-1 exchange rate recorded for PLN cost basis

## Section 7 — Portfolio context

- [ ] After the purchase: what % of the portfolio is in this industry? (limit: 25% per industry in the experiment portion)
- [ ] This isn't the 17th position at $500? (minimum size of a new position: 2% of experiment capital — otherwise it's a watchlist item, not an investment)
- [ ] Cash after the purchase ≥ ___% (keep dry powder; with no cash in a downturn there's nothing to buy with)
- [ ] Is this purchase better than adding to my BEST existing position? (if not — add to the existing one)

---

## Final question

> **If the market closed for 3 years tomorrow — would I calmly hold this position?**

- [ ] Yes → place the limit order.
- [ ] No → this is a trade, not an investment. Either reduce the size to L, or skip it.

**Decision:** buying ___ shares at limit $___ / rejecting (reason: ___)
