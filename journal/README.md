# Decision Journal — External Brain for Value Investing

A low-friction, Git-tracked decision system + interview-mode skill for the AI agent.
Designed for an AuDHD profile: zero blank pages, zero daily willpower required,
every entry self-contained, initiation through dialogue.

> **Canonical schemas & governance:** [`specs/01_data_state.md`](../specs/01_data_state.md), [`specs/07_decision_governance.md`](../specs/07_decision_governance.md), and [`specs/08_calibration_benchmarking.md`](../specs/08_calibration_benchmarking.md).

## Structure

```text
journal/
├── investment_policy.md         # Canonical IPS: entry/sell rules, valuation & BRK.B hurdle
├── purchase_checklist.md        # Quick human pre-gate reference aligned with the IPS
├── inbox.md                     # Raw idea capture (<30 seconds per entry)
├── decisions.md                 # Master decision log (BUY / SELL / ADD / TRIM / PASS / HOLD_REVIEW)
├── watchlist/
│   ├── _TEMPLATE.md             # YAML frontmatter + Markdown template for a candidate
│   └── <TICKER_ID>.md           # Candidates waiting on action_price / catalyst
└── portfolio/
    ├── _TEMPLATE.md             # YAML frontmatter + Markdown template for an owned position
    └── <TICKER_ID>.md           # Owned positions: thesis, fair value & kill criteria ONLY (no amounts)

(repo root)
├── .agents/skills/journal/SKILL.md   # Interview-mode skill (auto-discovered by Antigravity)
├── decisions/                        # Formal Pre-Buy Gate & Sell/Hold Review protocols
└── my_portfolio/                     # GIT-IGNORED: private share counts, cost basis, FX & P&L
```

## Workflow

1. **Capture.** Saw a ticker → one line in [`inbox.md`](inbox.md) with `source_channel`. No evaluation.
   The 30-second rule: if you didn't write it down right away, the idea doesn't exist.

2. **Triage (when there's a hyperfocus window).** Start the agent in the repo root and say
   `triage inbox` — it asks one question at a time and either creates `watchlist/<TICKER_ID>.md`,
   writes a `PASS` entry in [`decisions.md`](decisions.md), or tags the line `| later`.

3. **Decision & Gates.**
   - Before buying/adding: run the [Pre-Buy Gate](../PRE_BUY_GATE.md) (`decisions/<TICKER_ID>_YYYY-MM-DD.md`) and wait out the 48-hour cooling-off period.
   - For owned positions: run the [Sell / Hold Review](../SELL_HOLD_REVIEW.md) (`decisions/<TICKER_ID>_review_YYYY-MM-DD.md`).
   - Record every action (`BUY` / `SELL` / `ADD` / `TRIM` / `PASS` / `HOLD_REVIEW`) via `journal: decision on TICKER` → writes an entry in [`decisions.md`](decisions.md).

4. **Review & Calibration without willpower.**
   - Every watchlist/portfolio file has a `next_catalyst` date → set a calendar reminder `"open journal/watchlist/<TICKER_ID>.md"` (and watch daily digests in `digest/`).
   - Run `calibration review` quarterly (anchored to Berkshire's 10-Q releases and the Semper Augustus letter) to score overdue `review_date <= today` entries against `BRK.B`.

## Key Rules

- **Strict Public vs. Private Boundary:** Never put share counts, cost basis, cash balances, or currency totals in `journal/` or `decisions/`. Keep all private amounts exclusively in `my_portfolio/` (git-ignored).
- **The pass log is the most valuable part.** Every `PASS` is recorded with its reason and `revisit_if` condition, preventing re-researching the same ticker months later.
- **Rule #0 (automatic prior-history check):** Before analyzing any ticker, the agent checks `journal/decisions.md`, `journal/watchlist/`, `journal/portfolio/`, and `journal/inbox.md` and surfaces prior verdicts and `revisit_if` conditions first.
- **Zero decay:** Everything lives in plain Git-tracked Markdown/YAML files. Pausing for months loses nothing.
