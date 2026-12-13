# 07 — Decision Governance & Interactive Interviews Specification

- **Status:** Draft v1.0
- **Date:** 2026-12-13
- **Depends on:** [`specs/00_overview.md`](00_overview.md), [`specs/01_data_state.md`](01_data_state.md), [`specs/04_ai_analyst_valuation.md`](04_ai_analyst_valuation.md)
- **Existing Artifacts Governed:** [`PRE_BUY_GATE.md`](../PRE_BUY_GATE.md), [`SELL_HOLD_REVIEW.md`](../SELL_HOLD_REVIEW.md), [`config/pre_buy_checklist.yaml`](../config/pre_buy_checklist.yaml), [`config/review_checklist.yaml`](../config/review_checklist.yaml), [`.agents/skills/journal/SKILL.md`](../.agents/skills/journal/SKILL.md), [`src/pre_buy_gate.py`](../src/pre_buy_gate.py)

---

## 1. Purpose

Enforce Buffett & Munger behavioral discipline at the moment of capital allocation (**Buy, Add, Trim, Sell, Pass, Triage**). This module is the **hard behavioral firewall** between AI research and placing a real brokerage order.

### Core Invariants
1. **One Question at a Time:** Every interactive session asks **exactly one question per turn**—never a wall of questions.
2. **Zero Tolerance for Vague Answers (`min_detail_check: true`):** Generic statements (*"good business"*, *"cheap"*, *"will recover"*, *"I'll sell if it drops 20%"*) must be rejected by the agent until replaced with falsifiable numbers, scenarios, or fundamental triggers.
3. **Rule #0 — Mandatory Repository Fact & History Cross-Check:** Before and during every interview, the tool and agent inspect all prior repo records for the ticker (`research/analysis/`, `journal/watchlist/`, `journal/portfolio/`, `journal/decisions.md`, `decisions/`, and `data/computed/<TICKER_ID>_metrics.json`). Any contradiction with stored facts is flagged explicitly with file path + numbers and blocks approval until resolved.
4. **BRK.B Opportunity-Cost Test:** Every buy, add, or hold decision must explicitly answer why this allocation beats holding/adding to `BRK.B` at current implied returns (`config/ips.yaml`).
5. **Mandatory Cooling-Off Timers:**
   - **Pre-Buy Gate:** 48 hours default (24–48h allowed) before placing any limit order.
   - **Discretionary Sell / Trim:** 24 hours default.
   - **Fired Kill Criterion Exit:** 0h cooling-off required; default status becomes `EXIT` unless overridden with written, fact-based justification.

---

## 2. Four Interactive Workflows

### Workflow A — Journal Interview Skill (`.agents/skills/journal/SKILL.md`)
Auto-discovered by Antigravity from the repo root. Handles day-to-day journal maintenance as interviewer + secretary (writes files directly; never asks the user to manually fill templates):
1. **Rule #0 Pre-Analysis Check:** On any ticker mention, resolve via `TickerRegistry` (`config/tickers.yaml`) and surface prior `PASS` reasons, `revisit_if` triggers, or active watchlist/portfolio notes before proceeding.
2. **`triage inbox`:** Walks `journal/inbox.md` one ticker at a time → creates `journal/watchlist/<TICKER_ID>.md`, or logs a `PASS` with `revisit_if` in `journal/decisions.md`, or tags `| later`.
3. **`decision on TICKER`:** Guided 9-question interview recording `BUY | SELL | ADD | TRIM | PASS` in `journal/decisions.md` with `review_date` (+2 quarters default) and `BRK.B` comparison.
4. **`calibration review`:** Walks overdue `review_date <= today` entries (delegates quantitative stats to Module 08).
5. **Passive Capture:** Offers one-line capture to `journal/inbox.md` when a new ticker is mentioned casually.

### Workflow B — Pre-Buy Decision Gate (`PRE_BUY_GATE.md` + `src/gates/pre_buy.py`)
Hard stop before buying or adding to any position. Driven by `config/pre_buy_checklist.yaml` plus `config/ips.yaml` thresholds:
- **Pre-flight context assembly (Python CLI):**
  - Resolves ticker via `TickerRegistry` (fixes legacy `KSPI`/`KASPI` hardcoding in `src/pre_buy_gate.py`).
  - Loads deterministic numbers from `data/computed/<TICKER_ID>_metrics.json` (if present), plus structured frontmatter & key lines from `research/analysis/<TICKER_ID>_analysis.md`, `journal/watchlist/<TICKER_ID>.md`, and `journal/decisions.md`.
  - Runs automated **IPS Entry Pre-Check** against the 7 mandatory criteria in `journal/investment_policy.md` (flags missing 3-scenario IV, MoS < 30%, leverage > 2.0x for non-financials, missing Bear Committee critique, or failed `BRK.B + Δ_hurdle` test).
  - Generates `decisions/<TICKER_ID>_YYYY-MM-DD.md` with YAML frontmatter and pre-filled repository context.
- **3 Mandatory Interview Blocks:**
  1. `margin_of_safety` — bear-case FCF/margin/multiple compression numbers, independent Bear/Base/Bull IV, % discount to current price, and `BRK.B` hurdle spread.
  2. `anti_fomo_inversion` — who is selling and why, price action check (chasing a rally?), 2–3 concrete business-destruction scenarios (inversion), and response to the Module 04 Bear Committee's strongest argument.
  3. `exit_kill_criteria` — 2–3 measurable fundamental exit triggers (structured to copy straight into `journal/portfolio/<TICKER_ID>.md` frontmatter).
- **Terminal Statuses:**
  - `READY_FOR_COOLING_OFF` (all 3 blocks passed, zero unresolved contradictions; order allowed only after `cooling_off_until_utc`)
  - `NEEDS_STRESS_TEST` (gaps, vague numbers, or unresolved repo contradictions)
  - `REJECTED_BY_GATE` (FOMO, insufficient MoS, structural red flags, or no falsifiable kill criteria)
- **Post-Approval Transition:** Once the user confirms execution after cooling-off, updates/creates `journal/portfolio/<TICKER_ID>.md` (thesis + kill criteria ONLY), logs the decision in `journal/decisions.md`, and prompts the user to record private share count / cost basis / NBP FX rate in `my_portfolio/` (never in Git-tracked files).

### Workflow C — Sell / Hold Review (`SELL_HOLD_REVIEW.md` + `src/gates/sell_hold.py`)
Mirrors the Pre-Buy Gate for owned positions (`journal/portfolio/<TICKER_ID>.md`). Driven by `config/review_checklist.yaml`:
- **Pre-flight context assembly (Python CLI — NEW, mirrors `pre_buy_gate.py`):**
  - Loads `journal/portfolio/<TICKER_ID>.md` (including current kill-criteria evaluations), original buy record (`decisions/<TICKER_ID>_YYYY-MM-DD.md`), `research/analysis/<TICKER_ID>_analysis.md`, `data/computed/<TICKER_ID>_metrics.json`, and `BRK.B` benchmark metrics from `config/ips.yaml`.
  - Highlights any **fired kill criterion** prominently at the top and sets initial default status to `EXIT` if fired (otherwise `NEEDS_STRESS_TEST`).
  - Generates `decisions/<TICKER_ID>_review_YYYY-MM-DD.md`.
- **4 Mandatory Interview Blocks:**
  1. `thesis_check` — current value for every kill criterion + material business changes since purchase.
  2. `valuation_check` — updated Bear/Base/Bull IV, % to base & bear, reverse-DCF implied expectations.
  3. `opportunity_cost` — named alternative (`BRK.B` or best watchlist candidate) with numbers, plus after-tax reallocation check (Poland 19% Belka vs. target hurdle).
  4. `behavior_check` — business change vs. price/headline reaction, ±20% price-invariance test, one-sentence pre-mortem.
- **Terminal Statuses:** `HOLD_CONFIRMED`, `TRIM`, `EXIT`, `NEEDS_STRESS_TEST`.
- **Post-Review Update:** Updates `journal/portfolio/<TICKER_ID>.md` (`fair_value`, `trim_above`, `kill_criteria` current values, and appends one line to `## Review log`); if `TRIM` or `EXIT`, logs entry in `journal/decisions.md`.

### Workflow D — Gate Status & Cooling-Off Guard (`src/gates/status.py`)
Lightweight CLI helper to inspect open protocols:
- Lists all protocols in `decisions/` with `status == READY_FOR_COOLING_OFF` and reports remaining hours until `cooling_off_until_utc` (or `ELAPSED — READY`).
- Lists all `NEEDS_STRESS_TEST` records needing follow-up research.

---

## 3. Alignment Between IPS, Checklists & Gates

Currently, slight inconsistencies exist across `journal/investment_policy.md`, `journal/purchase_checklist.md`, and `config/pre_buy_checklist.yaml` (e.g., leverage threshold `≤ 2.0x` in IPS vs. `< 3.0x` in `purchase_checklist.md`; max single active position `20–30%` in IPS vs. `10–15%` VH in `purchase_checklist.md`).

**Resolution Rule for Implementation:**
- `config/ips.yaml` (synced with `journal/investment_policy.md`) is the **single canonical source of numeric thresholds**.
- `journal/purchase_checklist.md` becomes a quick pre-gate human reference whose numbers match `config/ips.yaml`.
- `config/pre_buy_checklist.yaml` and `config/review_checklist.yaml` define the interview prompts, required evidence, cooling-off durations, and allowed statuses.

---

## 4. Python Package Interface (`src/gates/`)

Refactors and expands the existing [`src/pre_buy_gate.py`](../src/pre_buy_gate.py) (keeping `src/pre_buy_gate.py` as a thin backwards-compatible wrapper or CLI alias):

| Module | Public Functions / CLI | Responsibility |
|---|---|---|
| `src/gates/context.py` | `build_ticker_context(ticker_id) -> GateContext` | Uses `src/state/` (`TickerRegistry`, `store`, `cache`) to gather analysis, watchlist/portfolio note, prior decisions, computed metrics, and IPS pre-checks. |
| `src/gates/pre_buy.py` | `create_pre_buy_record(ticker, cooling_hours, overwrite)` | Generates `decisions/<TICKER_ID>_YYYY-MM-DD.md` with YAML frontmatter, IPS pre-check flags, and checklist blocks. |
| `src/gates/sell_hold.py` | `create_review_record(ticker, trigger_reason, cooling_hours, overwrite)` | Generates `decisions/<TICKER_ID>_review_YYYY-MM-DD.md` with kill-criteria snapshot, original buy record link, and `BRK.B` benchmark context. |
| `src/gates/status.py` | `list_active_gates(now_utc)` | Reports active cooling-off countdowns and unresolved `NEEDS_STRESS_TEST` records (reused by Module 06 Daily Digest). |

### CLI Usage
```bash
python3 -m src.gates.pre_buy BSX                    # generate pre-buy gate protocol
python3 -m src.gates.sell_hold ADYEN --reason "FY26 earnings"  # generate sell/hold review protocol
python3 -m src.gates.status                         # inspect cooling-off timers & open gates
```

---

## 5. Acceptance Criteria

- [ ] `python3 -m src.gates.pre_buy BRK.B` and `python3 -m src.gates.pre_buy KASPI` resolve cleanly via `TickerRegistry` and pull all matching files (`BRKB_analysis.md`, `KSPI.md`, `decisions.md`, computed metrics).
- [ ] `python3 -m src.gates.pre_buy <TICKER>` automatically flags IPS pre-check gaps (e.g., missing Bear Committee critique, MoS < 30%, or unmet `revisit_if` from a prior `PASS`).
- [ ] `python3 -m src.gates.sell_hold <TICKER>` embeds every kill criterion from `journal/portfolio/<TICKER_ID>.md`, links the original buy record, and defaults status to `EXIT` if any kill criterion is `triggered`.
- [ ] Generated protocols contain valid YAML frontmatter parseable by `src/digest/cooling_off.py` and `src/state/validate.py`.
- [ ] Neither `pre_buy.py` nor `sell_hold.py` ever reads from or writes private amounts out of `my_portfolio/` into `decisions/`.
- [ ] `.agents/skills/journal/SKILL.md` is auto-discovered in Antigravity and references the exact `journal/` paths and `decisions/` gate protocols.
