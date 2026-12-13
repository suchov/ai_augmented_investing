# 00 — System Overview & Architecture Specification

- **Status:** Draft v1.0
- **Date:** 2026-12-13
- **Scope:** High-level architecture, design invariants, module boundaries, and build roadmap for **AI-Augmented Investing (Buffett System)**.

---

## 1. Purpose

Build a disciplined, low-friction value-investing operating system where **AI handles sourcing, data collection, filing synthesis, monitoring, and adversarial stress-testing**, while **the human makes every valuation judgment and capital-allocation decision**.

The goal is to expand research throughput (reviewing dozens of companies with primary-source rigor in minutes instead of hours) while enforcing Buffett/Munger behavioral guardrails against FOMO, anchoring, and Thesis Drift.

### Target Universe & Strategy
- **Focus:** Micro, small, and mid-cap companies ($50M–$5B), outside crowded S&P 500 coverage where possible (US, Canada/TSXV, UK/AIM, Europe/Warsaw GPW), plus selective larger compounders during temporary dislocations.
- **Two Thesis Archetypes** (defined in [`journal/investment_policy.md`](../journal/investment_policy.md)):
  1. **Temporary Fear / Special Situation** — intact business trading at a steep discount due to temporary/fixable fear; exit near intrinsic value.
  2. **Compounder** — durable moat reinvesting retained earnings at high incremental returns; hold while intrinsic value compounds unless valuation severely overshoots or a superior opportunity emerges.
- **Baseline Benchmark:** **Berkshire Hathaway Class B (`BRK.B`)** is the mandatory opportunity-cost hurdle. Every active idea must clear `max(9.0%, BRK.B Implied Return + Δ_hurdle)` after taxes and friction, with **≥ 30% Margin of Safety** to 3-scenario weighted intrinsic value.

---

## 2. Non-Negotiable Architectural Principles

Every module spec (`01`–`08`) must conform to these invariants:

1. **AI Proposes, Human Decides.** No automated order placement or silent list mutations on buy/sell decisions. Every purchase or sale passes an interactive gate and cooling-off period (48h pre-buy; 24h discretionary exit).
2. **Numbers Computed in Code; Judgments Written by AI.** Ratios, CAGRs, margins, ROIC, Owner Earnings components, price-to-trigger distances, and DCF arithmetic must be calculated deterministically in Python—never eyeballed by an LLM.
3. **Source-Cited Claims Only.** Every qualitative claim in an AI analysis must cite a specific filing/document and section (or quote). Claims lacking primary evidence are flagged as unverified.
4. **Independent Valuation First.** The system must support the human recording their own fair-value estimate before anchoring on external or AI fair values.
5. **Files-as-Database (Zero Lock-In).** All durable state lives in plain Git-tracked Markdown and YAML files. If investing is paused for months, nothing decays or depends on a running database.
6. **Public vs. Private Data Boundary.** Research, theses, kill criteria, and decision logic are shareable in Git (`research/`, `journal/`, `decisions/`, `digest/`). Exact share counts, cost basis, cash balances, and P&L stay strictly inside `my_portfolio/` (git-ignored).
7. **LLM & Tool Agnosticism.** All AI execution routes through a single pluggable LLM/agent interface (Antigravity-first, with workspace skills in `.agents/skills/`), avoiding hard-coded vendor CLI calls scattered across scripts.
8. **Low-Friction Initiation (External Brain).** Workflows minimize blank pages: capture takes <30 seconds (`journal/inbox.md`), reviews are triggered externally (daily digest + calendar catalysts), and interactive sessions ask **one question at a time**.

---

## 3. System Architecture & Data Flow

```mermaid
flowchart TD
    subgraph Ingestion ["2. Market Data & Filings Ingestion"]
        EODHD["EODHD API<br>(Prices, Fundamentals, Insiders)"]
        FILINGS["Web Scrapers & Filings<br>(SEC EDGAR HTML/XBRL, Company IR)"]
        NEWS["Events & News<br>(Earnings, 13F/Dataroma, Spin-offs)"]
    end

    subgraph Sourcing ["3. Sourcing & Screening"]
        SCR["Dual Screeners (A & B)<br>+ 10-Yr Quality Filter"]
        EVT["13F / Special Situations<br>+ Manual Inbox"]
    end

    subgraph Analyst ["4. AI Deep-Read & Valuation"]
        AI["Pluggable LLM Runner<br>(Moat, Late-Buffett, Candor, Bear Case)"]
        VAL["Deterministic Valuation Engine<br>(Owner Earnings, ROIIC, 3-Scenario/Rev DCF)"]
    end

    subgraph Monitor ["5. Monitoring & Price Triggers"]
        WATCH["Watchlist & Owned Watcher<br>(Price Triggers, Kill Criteria, Catalysts)"]
    end

    subgraph Digest ["6. Daily Digest & Orchestration"]
        DIG["Daily Digest Generator<br>digest/YYYY-MM-DD.md"]
    end

    subgraph Governance ["7. Decision Governance & Interviews"]
        SKILL["Journal Skill<br>(Triage, Log, Rule #0 Check)"]
        PBG["Pre-Buy Gate<br>PRE_BUY_GATE.md"]
        SHR["Sell / Hold Review<br>SELL_HOLD_REVIEW.md"]
    end

    subgraph Calibration ["8. Calibration & Benchmarking"]
        CAL["Quarterly Calibration &<br>BRK.B Benchmark Tracker"]
    end

    subgraph State ["1. Core Data & State Schema (Git Repo + Private Local)"]
        RES["research/analysis/ & reports/"]
        JRN["journal/ (inbox, watchlist, portfolio, decisions, IPS)"]
        DEC["decisions/ (gate & review protocols)"]
        PRIV["my_portfolio/ (git-ignored P&L & sizing)"]
    end

    EODHD --> SCR
    EODHD --> VAL
    EODHD --> WATCH
    FILINGS --> AI
    NEWS --> EVT
    NEWS --> WATCH

    SCR --> AI
    EVT --> JRN
    AI --> RES
    VAL --> RES

    RES --> DIG
    JRN --> WATCH
    WATCH --> DIG

    DIG --> Governance
    RES --> Governance
    JRN <--> Governance
    Governance --> DEC

    DEC --> CAL
    JRN --> CAL
    PRIV <--> CAL
```

---

## 4. Module Breakdown & Spec Index

| # | Spec File | Module | Primary Responsibility | Key Artifacts / Paths | Current State |
|---|---|---|---|---|---|
| **01** | `specs/01_data_state.md` | **Core Data & State Schema** | Canonical directory layout, YAML/Markdown schemas for watchlist/portfolio/decisions/analysis, ticker normalization (`BRK.B`↔`BRKB`, `KSPI`↔`KASPI`), IPS config extraction, public/private boundary rules. | `journal/`, `research/`, `decisions/`, `digest/`, `config/`, `my_portfolio/` | Partially in place; schemas need unification. |
| **02** | `specs/02_market_data_ingestion.md` | **Market Data & Filings Ingestion** | Typed data-provider interfaces, local caching, rate limiting, and normalization for EODHD (prices, 10-yr financials, insiders, short interest), SEC EDGAR HTML/XBRL & company IR web scraping, and news/earnings/13F feeds. (No PDF pipeline.) | `src/data/` (planned), `data/eodhd/`, `data/scraped/` | Planned. |
| **03** | `specs/03_sourcing_screening.md` | **Sourcing & Screening** | Four source-tagged funnels feeding one candidate pipeline: Screener A (*Cash-Cow Quality*), Screener B (*Reinvestment Machine*), 10-yr quality durability filter, 13F/Dataroma tracker, special-situations scanner, and `journal/inbox.md`. | `src/screener/` (planned), `journal/inbox.md`, `config/screeners.yaml` | Criteria defined in `README.md`; not automated. |
| **04** | `specs/04_ai_analyst_valuation.md` | **AI Deep-Read & Valuation Analyst** | Pluggable LLM adapter (Antigravity / SDK), deterministic financial metrics engine (Owner Earnings, ROIIC, margin stability, 3-scenario & Reverse DCF), source-cited filing reader, Chairman's Letter candor analyzer, and adversarial AI Bear Committee. | `src/analyst/` (planned), `analyze_reports.py`, `analyze_chairmans_letter.py`, `research/analysis/` | Prompts & placeholder scripts exist; needs rebuild. |
| **05** | `specs/05_monitoring_triggers.md` | **Monitoring & Price Triggers** | Daily automated evaluation of `journal/watchlist/` and `journal/portfolio/`: price vs. `action_price` / `trim_above` / historical valuation band, automated kill-criteria metric checks, upcoming catalysts, new filings, insider clusters, and material news. | `src/monitor/` (planned), `journal/watchlist/`, `journal/portfolio/` | Templates/lists exist; watcher not built. |
| **06** | `specs/06_daily_digest_orchestration.md` | **Daily Digest & Orchestration** | End-to-end daily/weekly pipeline orchestrator producing `digest/YYYY-MM-DD.md` (decision queue, ≤5 ranked candidates, watchlist diffs, owned alerts, explicit "no change" list) with idempotent runs and error isolation per ticker. | `src/digest/` (planned), `digest/_TEMPLATE.md`, `digest/YYYY-MM-DD.md` | Template exists; runner not built. |
| **07** | `specs/07_decision_governance.md` | **Decision Governance & Interviews** | Interactive human-in-the-loop workflows with mandatory repo cross-check, Rule #0 prior-history lookup, vague-answer rejection, cooling-off timers, and protocol generation for Pre-Buy Gate, Sell/Hold Review, and Journal Triage. | `.agents/skills/journal/SKILL.md`, `PRE_BUY_GATE.md`, `SELL_HOLD_REVIEW.md`, `config/*_checklist.yaml`, `src/pre_buy_gate.py`, `decisions/` | Most mature; needs Sell/Hold CLI helper & IPS alignment. |
| **08** | `specs/08_calibration_benchmarking.md` | **Calibration & Benchmarking** | Quarterly calibration audit (`review_date <= today`), confidence vs. outcome scoring, hit-rate attribution by sourcing channel & mispricing category, and private `BRK.B` relative performance & tax-drag analysis. | `journal/decisions.md`, `my_portfolio/`, `src/calibration/` (planned) | Process defined; not automated. |

---

## 5. Cross-Cutting Technical Decisions

| Concern | Decision / Direction |
|---|---|
| **Primary Language** | Python 3.11+ (matches existing scripts; clean standard-library + minimal dependencies in `requirements.txt`). |
| **Market Data Provider** | **EODHD API** as primary structured source for global equities (US, CA, UK AIM, EU GPW), supplemented by **web scraping & HTML/XBRL endpoints** (SEC EDGAR, company IR pages, 13F/Dataroma). **No PDF ingestion in the live system.** |
| **AI / Agent Layer** | Antigravity agent workflows + workspace skills (`.agents/skills/`) for interactive sessions; a single thin adapter (`src/llm.py`, planned in Module 04) for batch/pipeline calls. |
| **Storage & Versioning** | Git repository with structured Markdown + YAML frontmatter. Local cache for raw API responses (git-ignored, e.g., `.cache/`) to avoid redundant API calls. |
| **Secrets & Privacy** | API keys loaded strictly from environment variables (`.env` git-ignored); never committed. Portfolio holdings/amounts remain in `my_portfolio/` (git-ignored). GitLab SAST + Secret Detection (`.gitlab-ci.yml`) stays active. |
| **Testing & Determinism** | Deterministic math, parsers, screeners, and trigger logic must have unit tests using offline fixture data; LLM outputs are validated structurally (required sections, citation presence, schema checks). |

---

## 6. Recommended Implementation Phases

To deliver immediate value without over-engineering:

- **Phase 1 — Foundation & Governance Closure (Modules 01 & 07)**
  - Finalize canonical Markdown/YAML schemas, migrate owned positions (`BRK.B`, `ADYEN`) cleanly to `journal/portfolio/` (with amounts kept in `my_portfolio/`), align IPS vs. checklists, and add the Sell/Hold Review CLI helper alongside `src/pre_buy_gate.py`.
- **Phase 2 — Data Layer & Monitoring Digest (Modules 02, 05, 06)**
  - Build the EODHD data client with caching, run daily price/kill-criteria/catalyst monitoring across existing `watchlist/` and `portfolio/` names, and generate `digest/YYYY-MM-DD.md`.
- **Phase 3 — Rebuilt AI Analyst & Valuation Engine (Module 04)**
  - Replace the `call_llm()` placeholder with the Antigravity/LLM adapter, move metric calculations (Owner Earnings, ROIIC, 3-scenario/reverse DCF) into deterministic Python, enforce filing citations, and append dated entries to `research/analysis/<TICKER>_analysis.md`.
- **Phase 4 — Automated Sourcing & Screening (Module 03)**
  - Implement Screeners A & B + 10-year quality filter on EODHD, then layer in 13F/Dataroma and special-situation event feeds.
- **Phase 5 — Feedback Loop & Calibration (Module 08)**
  - Automate quarterly calibration reporting (channel hit-rate, confidence calibration) and `BRK.B` relative performance tracking in `my_portfolio/`.

---

## 7. Open Decisions to Resolve in Module Specs

Items currently marked `[DECIDE]` or ambiguous across existing docs that will be locked down during detailed module specs:
1. **IPS parameters (`journal/investment_policy.md`):** exact `Δ_hurdle` spread above `BRK.B` (3.0% vs. 4.0%), max single active position size (20–30%), and target count of active satellite positions (3–6).
2. **Legacy vs. unified file formats:** whether older `journal/watchlist/*.md` files (e.g., `ADM.md`, `AXP.md`, `HRMY.md`, `KSPI.md`) get migrated to YAML frontmatter or parsed permissively.
3. **Execution cadence & host:** where scheduled daily jobs run (local macOS `launchd`/cron vs. GitLab CI scheduled pipeline vs. `n8n` / Antigravity scheduled task).
4. **LLM runtime for batch runs:** exact Antigravity SDK/CLI invocation or Gemini API model tiering (fast model for triage/digest vs. reasoning model for deep reads and bear-case committee).
