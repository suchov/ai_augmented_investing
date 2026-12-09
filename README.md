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

* [EODHD](https://eodhd.com/) API (preferred data provider, see note below)
* Fiscal.ai API
* Finviz
* Koyfin
* SEC filings
* Claude / ChatGPT

**Data provider note:** After comparing the data providers, [EODHD](https://eodhd.com/)
looks like the best fit for this system. It is the one to build the screeners on.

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
* DCF
* Owner earnings
* Reverse DCF

Results: instead of 8 hours reading get the summary in 10 min.

### Step 2.5 Moat & Management — Primary Filings Beyond ProResearch

InvestingPro PDFs are great for a 10-minute triage, but for small/micro-caps outside
the US, ProResearch reports often miss nuanced management commentary. This step feeds
the **Chairman's Letter** from the latest Annual Report (10-K, AIM Annual Report, etc.)
alongside the ProResearch PDF so the AI can score management quality directly.

#### What the AI evaluates:

**Management Candor** (Buffett's classic test):
* Does the CEO/Chairman admit mistakes openly, or blame macro headwinds?
* Are past promises tracked against actual results?
* Is the tone honest-owner or promotional-IR?

**Capital Allocation Track Record**:
* How were the last 3–5 years of retained earnings deployed?
* Acquisition history: accretive bolt-ons or empire-building?

**Moat Evidence from Management's Own Words**:
* Do they discuss switching costs, customer retention, pricing actions?
* Any mention of competitive advantages weakening or strengthening?

**Insider Alignment**:
* Skin in the game — ownership levels, compensation structure
* Are insiders buying or selling?

Script: `analyze_chairmans_letter.py` — extracts text from the Chairman's Letter PDF
and runs the management-candor analysis via Claude CLI.

### Step 3 watchlist checking

AI is curating the watchlist (portfolio).

#### Daily checking:

* news
* SEC filings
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
* litigation
* bankruptcy exits

Examples:

* ADMA
* RIGL
* microcaps

### Step 5 AI Investment Committee

AI criticizes your idea:

* why to buy
* why not to buy
* bear case
* permanent loss
* what does the market misses, conclusion

### Step 6 Pre-Buy Decision Gate (Buffett & Munger)

Hard stop before placing any order. Rules in [`PRE_BUY_GATE.md`](PRE_BUY_GATE.md), checklist in [`config/pre_buy_checklist.yaml`](config/pre_buy_checklist.yaml):

* **Margin of Safety** — bear-case tolerance for FCF / margin / multiple compression
* **Anti-FOMO & Inversion** — fundamental mispricing vs FOMO + 2–3 business failure scenarios
* **Exit / Kill Criteria** — measurable fundamental triggers (not just price movement)
* **Cooling-off pause:** 24–48h (`READY_FOR_COOLING_OFF`, `NEEDS_STRESS_TEST`, `REJECTED_BY_GATE`)

Generate a decision record with repo context:
`python3 src/pre_buy_gate.py <TICKER>` → saves to `decisions/<TICKER>_YYYY-MM-DD.md`

## Fast growers search

### Find small businesses with Strong Moats Growing at 15%+ Per Year
(moat is difficult to identify)

#### 1 Scan the entire market (US, Ca, UK, EU)

* companies $50M - $5B
* Revenue CAGR > 10%
* FCF CAGR > 10%
* ROIC > 15%
* Reasonable debt levels

#### 2 AI searches for Moat Signals

* Read 10-K filings
* Earning call transcripts
* Investor presentations
* Assign score to each company(switching costs, network effects, brand strength, regulatory
moat, data moat, cost advantage)

#### 3 AI Looks for Proof of the Moats

* stable gross margins (10+ years)
* stable ROIC (15-20% for 10+ years)
* strong consumer retention
* pricing power (raise prices without losing customers)
* market share stability(competitors are unable to take meaningful share)

#### 4 AI Search for Long Runways

* figure out market size for expansion
* industry growth at 10%+ annually

#### 5 Build a Composite Ranking

* combine the previous steps build the ranking and rank all companies

Excellent business questions:
1 Does the business have an identifiable consumer monopoly?
2 Are the earnings of the company strong and showing an upward trend?
3 Is the company conservatively financed?
4 Does the business consistently earn a high rate of return on shareholder's equity?
5 Does the business get to return its earnings?
6 How much does the business have to spend on maintaining current operations?
7 Is the company free to reinvest retained earnings in new business opportunities, expansion of operations, or share repurchases? How good a job does the management do at this?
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

## We are specializing on

Micro & Small Cap Value($50M - $5B), not in S&P 500

Hidden compounders universe: UK AIM, Canada TSXV, Europe (Warsaw GPW) — many sit between $50M and $500M.

Resources to [check](resources.md)
