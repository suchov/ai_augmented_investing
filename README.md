# AI-Augmented Investing (Buffett System)

A disciplined value-investing operating system where **AI handles sourcing, data collection, filing synthesis, monitoring, and adversarial stress-testing**, while **the human makes every valuation judgment and capital-allocation decision**.

> **Source of truth:** System architecture, schemas, and module contracts live in [`specs/00_overview.md`](specs/00_overview.md) (`specs/01`–`08`). Investing rules and numeric thresholds live in [`journal/investment_policy.md`](journal/investment_policy.md).

---

## Focus & Core Principles

- **Universe:** Micro, small, and mid-cap businesses (`$50M–$5B`) outside crowded S&P 500 coverage (US, Canada/TSXV, UK/AIM, EU/Warsaw GPW), plus selective compounders during temporary dislocations.
- **Two Thesis Archetypes:** *Temporary Fear / Special Situation* (exit near intrinsic value) and *Compounder* (hold while intrinsic value compounds unless valuation overshoots or a superior opportunity emerges).
- **Mandatory Benchmark:** **Berkshire Hathaway Class B (`BRK.B`)**. Active ideas must clear `max(9.0%, BRK.B Implied Return + Δ_hurdle)` after taxes and friction, with **≥ 30% Margin of Safety** to 3-scenario weighted intrinsic value.
- **Strict Separation:** Financial ratios, Owner Earnings, ROIIC, and DCF math are computed deterministically in Python; qualitative claims written by AI must cite primary filings (`EODHD API` + HTML/XBRL web scraping — **no PDF pipeline**; existing PDFs in `research/reports/` are a frozen historical archive).
- **Public vs. Private Boundary:** Theses, analyses, kill criteria, and decision logic are Git-tracked. Share counts, cost basis, cash reserves, broker details, and P&L stay strictly inside `my_portfolio/` (git-ignored).

---

## The Process & Module Specs

```text
Ingest (EODHD + Web) → Screen → Deep Read & Valuation → Monitor → Daily Digest → Human Gate → Calibration
```

| Step | Purpose | Canonical Spec / Docs | Status |
|---|---|---|---|
| **0. Architecture & State** | Core invariants, directory layout, YAML frontmatter schemas, ticker registry, privacy boundary | [`specs/00_overview.md`](specs/00_overview.md), [`specs/01_data_state.md`](specs/01_data_state.md) | Partially in place; schema unification planned |
| **1. Data Ingestion** | EODHD API (prices, 10-yr financials, insiders, news) + SEC EDGAR HTML/XBRL & company IR web scraping | `specs/02_market_data_ingestion.md` *(planned)* | Planned |
| **2. Sourcing & Screening** | Dual screeners (*Cash-Cow Quality* & *Reinvestment Machine*), 10-yr quality overlay, 13F/Dataroma, special-situation events, `journal/inbox.md` | [`specs/03_sourcing_screening.md`](specs/03_sourcing_screening.md) | Specified; automation planned |
| **3. AI Deep Read & Valuation** | Deterministic Owner Earnings / ROIIC / 3-scenario & Reverse DCF + source-cited deep read, management candor, and adversarial Bear Committee | [`specs/04_ai_analyst_valuation.md`](specs/04_ai_analyst_valuation.md) | Specified; rebuild planned |
| **4. Monitoring & Triggers** | Daily checks on `watchlist/` and `portfolio/`: `action_price`, historical valuation percentile, numeric kill criteria, catalysts, filings, insiders | [`specs/05_monitoring_triggers.md`](specs/05_monitoring_triggers.md) | Specified; watcher planned |
| **5. Daily Digest** | Single daily briefing (`digest/YYYY-MM-DD.md`) with Section 1 (`Needs your decision`), ≤5 proposals, delta alerts, explicit `No change` list | [`specs/06_daily_digest_orchestration.md`](specs/06_daily_digest_orchestration.md), [`digest/_TEMPLATE.md`](digest/_TEMPLATE.md) | Template ready; runner planned |
| **6. Decision Governance** | Interactive one-question-at-a-time interviews, Rule #0 history check, Pre-Buy Gate (48h cooling-off), Sell/Hold Review (24h discretionary cooling-off) | [`specs/07_decision_governance.md`](specs/07_decision_governance.md), [`PRE_BUY_GATE.md`](PRE_BUY_GATE.md), [`SELL_HOLD_REVIEW.md`](SELL_HOLD_REVIEW.md) | Active (`src/pre_buy_gate.py`, journal skill) |
| **7. Calibration & Benchmarking** | Quarterly confidence/channel/category calibration (`journal/calibration/`) + private cash-flow-matched `BRK.B` benchmark (`my_portfolio/reports/`) | [`specs/08_calibration_benchmarking.md`](specs/08_calibration_benchmarking.md) | Specified; automation planned |

---

## Repository Layout

- **[`specs/`](specs/00_overview.md)** — Canonical engineering specifications (`00`–`08`).
- **[`journal/`](journal/README.md)** — Human decision brain (Git-tracked, no private amounts):
  - [`investment_policy.md`](journal/investment_policy.md) — Canonical investment policy, entry/sell rules, and `BRK.B` hurdle.
  - [`purchase_checklist.md`](journal/purchase_checklist.md) — Quick human pre-gate reference aligned with the IPS.
  - [`inbox.md`](journal/inbox.md) — <30-second raw idea capture.
  - [`watchlist/`](journal/watchlist/_TEMPLATE.md) — Candidates waiting for `action_price` / catalyst.
  - [`portfolio/`](journal/portfolio/_TEMPLATE.md) — Owned positions (thesis, fair value, and kill criteria only).
  - [`decisions.md`](journal/decisions.md) — Master decision log (`BUY` / `SELL` / `ADD` / `TRIM` / `PASS` / `HOLD_REVIEW`).
- **[`.agents/skills/journal/SKILL.md`](.agents/skills/journal/SKILL.md)** — Antigravity interview-mode skill for journaling, inbox triage, Rule #0 checks, and calibration.
- **[`decisions/`](PRE_BUY_GATE.md)** — Formal Pre-Buy Gate (`<TICKER>_YYYY-MM-DD.md`) and Sell/Hold Review (`<TICKER>_review_YYYY-MM-DD.md`) protocols.
- **[`config/`](config/pre_buy_checklist.yaml)** — Machine-readable checklists (`pre_buy_checklist.yaml`, `review_checklist.yaml`) and planned policy/ticker/screener configs (`ips.yaml`, `tickers.yaml`, `screeners.yaml`).
- **[`research/analysis/`](research/analysis/)** — One file per ticker (`<TICKER>_analysis.md`), newest dated entry on top. (`research/reports/` is a frozen legacy PDF archive.)
- **[`digest/`](digest/_TEMPLATE.md)** — Daily digest outputs (`YYYY-MM-DD.md`).
- **`data/`** *(git-ignored)* — Local EODHD API cache, scraped HTML/XBRL snapshots, and deterministic computed metrics.
- **`my_portfolio/`** *(git-ignored)* — Private holdings, trade ledger, NBP FX rates, tax drag, and P&L reports.

---

## Quick Usage

- **Journal & triage (via Antigravity skill):** Start in the repo root and say `triage inbox`, `journal: decision on TICKER`, or `calibration review`. See [`journal/README.md`](journal/README.md).
- **Pre-Buy Gate:** Run `python3 src/pre_buy_gate.py <TICKER>` to generate `decisions/<TICKER>_YYYY-MM-DD.md`, then complete the interactive interview per [`PRE_BUY_GATE.md`](PRE_BUY_GATE.md).
- **Sell / Hold Review:** Run the interactive review per [`SELL_HOLD_REVIEW.md`](SELL_HOLD_REVIEW.md) and save to `decisions/<TICKER>_review_YYYY-MM-DD.md`.

External reading & data links: [`resources.md`](resources.md).
