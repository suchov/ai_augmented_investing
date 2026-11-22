# The AI-Augmented Investing (Buffett system)

## System that will help to find "special situation" and "fast growers" in med/small caps

Workflows and systems for value investing automation.

## Special situation investing

### Stage 1 AI screening of the market

#### Daily market screening automation

Run two parallel screeners so high-reinvestment compounders (early Costco, Amazon,
serial acquirers like Constellation Software) don't get filtered out by low current FCF Yield.

**Screener A — Cash-Cow Quality**

* ROIC > 15%
* Gross Margin > 40%
* FCF Yield > 6%
* Net Debt / EBITDA < 2.5x
* Insider ownership > 10%
* Buybacks

**Screener B — Reinvestment Machine**

* ROIC > 18%
* 3-Yr Revenue CAGR > 12%
* Gross Margin stable or expanding
* P/E < 22 (ignores low FCF Yield if incremental ROIC is high)
* Insider ownership > 10%

Merge both lists, deduplicate → 20-50 candidates.

Instruments:

* Fiscal.ai API
* Finviz
* Koyfin
* SEC fillings
* Claude / ChatGPT

Results:
Stocks search automation

### Step 2 AI-analyst

#### AI agent for every company:

Read:
* 10K
* 10Q
* Earnings Call
* Investor Presentation

#### Answering:

Business:
* How company earns?
* Have moat?
* Who is the competitors?

Financials:
* Revenue CAGR
* EPS CAGR
* FCF CAGR
* ROIC
* Debt

Risks:
* Regulators
* AI disruption
* Customer concentration

Valuation:
* DFC
* Owner earnings
* Reverse DCF

Reults: instead of 8 hours reading get the summary in 10 min.

### Step 3 watchlist checking

AI is curating the whatchlist(portfolio).

#### Daily checking:

* news
* SEC filling
* insider buying
* short interest
* earnings

And informs for making decisions

### Step 4 special situations search

* spin-offs
* tender offers
* activist buying
* insider buying
* massive buybacks
* litidation
* bankruptcy exits

Examples:

* ADMA
* RIGL
* microcaps

### Step 5 AI Investment Committee

AI critisyze your idea:

* why to buy
* why not ot buy
* bear case
* permanent loss
* what does the market misses, conclusion

## Fast growers search

### Fins small businesses with Strong Moats Growing at 15%+ Per Year
(moat is difficult to identify)

#### 1 Scan the entire market (US, Ca, UK, EU)

* companies $50M - $5B
* Revenue CAGR > 10%
* FCF CAGR > 10%
* ROIC > 15%
* Reasonable debt levels

#### 2 AI searches for Moat Signals

* Read 10-K fillings
* Earning call transcripts
* Investor presentations
* Assigne score to each company(switching costs, network effects, brand strength, regulatory
moat, data moat, cost advantage)

#### 3 AI Looks for Proof of the Moats

* stable growth margins(10+ years)
* stable ROIC (15-20% for 10+ years)
* strong consumer retention
* pricing power(raise prices without loosing customers)
* market share stability(competitors are unable to take meaningful share)

#### 4 AI Search for Long Runways

* figure out market size for expansion
* industry growth at 10%+ anually

#### 5 Build a Companite Ranking

* combine the previous steps build the ranking and rank all companies

Excellent buisness questions:
1 Does the business have an identifiable consumer monopoly?
2 Are the earnings of the company strong and showing an upward trend?
3 Is the company conservatively financed?
4 Does the business consistently earn a high rate of return on shareholder's equity?
5 Does the business get to return its earnings?
6 How much does the business have to spend on maintaining current operations?
7 Is the company free of reinvest retained earnings in new business opportunities, expansion of operations, or share repurchases? How good a job does the management do at this?
8 Is the company free to adjust prices to inflation?
9 Will the value added by retained earnings increase the market value of the company?

## Late-Buffett Deep Metrics (computed by AI analyst)

Four capital-allocation mechanics the AI must compute and stress-test from every report:

#### 1 Owner Earnings

`Owner Earnings = Net Income + D&A − Maintenance CapEx ± ΔWorking Capital`

Instruct the AI to separate total CapEx into Maintenance vs Growth CapEx
using management commentary. Compare to reported FCF — divergence reveals
accounting vs economic earnings gap.

#### 2 Return on Incremental Invested Capital (ROIIC)

`ROIIC = Δ NOPAT (3–5 yr) / Δ Invested Capital (3–5 yr)`

Did the new capital retained over the last 3–5 years actually generate 15%+
incremental returns, or is management burning retained earnings on low-return
diversification?

#### 3 Pricing Power & Inflation Pass-Through Test

Examine gross margins over 3–5 years. When input costs spiked:
* Margins held / expanded → consumer monopoly (pricing power)
* Margins compressed → commodity business

#### 4 Capital Allocation Scorecard

How does management deploy FCF?
* Buybacks below intrinsic value?
* Bolt-on acquisitions at low multiples?
* Organic reinvestment into high-ROIC projects?
* Value-destroying M&A?

Grade: **Excellent / Good / Mediocre / Poor** capital allocator.

---

## We are specializing on:

Micro & Small Cap Value($50M - $5B), not in S&P 500

Hidden compounders universe: UK AIM, Canada TSXV, Europe (Warsaw GPW) — many sit between $50M and $500M.

Resources to [check](resources.md)
