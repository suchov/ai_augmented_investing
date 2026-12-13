# 06 — Daily Digest & Pipeline Orchestration Specification

- **Status:** Draft v1.0
- **Date:** 2026-12-13
- **Depends on:** [`specs/00_overview.md`](00_overview.md), [`specs/01_data_state.md`](01_data_state.md), Module 02 (Ingestion), [`specs/03_sourcing_screening.md`](03_sourcing_screening.md), [`specs/04_ai_analyst_valuation.md`](04_ai_analyst_valuation.md), [`specs/05_monitoring_triggers.md`](05_monitoring_triggers.md)
- **Consumed by:** Human investor (daily review), Module 07 (Decision Governance triggers)

---

## 1. Purpose

Stitch the automated pipeline (**Ingest → Screen → Analyze → Monitor**) into a single reliable, idempotent daily run whose sole human-facing output is **`digest/YYYY-MM-DD.md`** (matching [`digest/_TEMPLATE.md`](../digest/_TEMPLATE.md)).

The human reads `digest/YYYY-MM-DD.md` top to bottom in under 2 minutes:
- **Section 1 (`Needs your decision`) is the only section that demands action.** If it is empty, nothing needs to be done today.
- All numbers are computed deterministically in code; only brief synthesis sentences (e.g., *"Why the AI flags it"* or one-line news summaries) use the fast LLM tier.

---

## 2. Pipeline Execution Flow & Cadence

```mermaid
flowchart LR
    A["1. Validate State<br>(src.state.validate)"] --> B["2. Refresh Watchlist & Owned Data<br>(EODHD + Scrapers)"]
    B --> C["3. Recompute Metrics & Run Monitor<br>(Module 04 metrics + Module 05)"]
    C --> D["4. Run Sourcing Funnel<br>(Module 03 — Daily/Weekly)"]
    D --> E["5. Deep-Read Top New Candidates<br>(Module 04 — max N/day)"]
    E --> F["6. Render digest/YYYY-MM-DD.md<br>+ Optional Notification"]
```

### Cadence Modes
| Mode | Frequency | What Runs |
|---|---|---|
| `--mode daily` (default) | Weekdays before/after market close | State validation → Refresh watchlist + owned prices/news/insiders/filings → Monitor (`Module 05`) → Quick Screeners A & B + Drawdown/Event scan (`Module 03`) → Optional deep-read on top `≤ 3` brand-new high-scoring candidates → Generate `digest/YYYY-MM-DD.md`. |
| `--mode monitor-only` | Fast intraday / lightweight run | Watchlist + owned price/kill-criteria/catalyst checks only → Updates `digest/YYYY-MM-DD.md` (zero screener/LLM cost). |
| `--mode weekly` | Weekend (e.g., Sunday) | Full global universe refresh, 10-year quality overlay, 13F/Dataroma scrape, overdue catalyst & quarterly review audit, `journal/inbox.md` backlog reminder, plus full digest. |

---

## 3. Digest Document Contract (`digest/YYYY-MM-DD.md`)

Must follow the exact 5-section layout in [`digest/_TEMPLATE.md`](../digest/_TEMPLATE.md):

1. **`## 1. Needs your decision`**
   - Actionable checklist ordered by severity (`CRITICAL` → `HIGH` → `MEDIUM`):
     - Owned kill criterion fired → `- [ ] **TICKER**: sell/hold review (reason: ...)`
     - Owned price ≥ `trim_above` or quarterly review due → `- [ ] **TICKER**: sell/hold review (reason: ...)`
     - Watchlist price ≤ `action_price` → `- [ ] **TICKER**: pre-buy gate (reason: ...)`
     - Cooling-off period expired on an open `READY_FOR_COOLING_OFF` protocol in `decisions/` → `- [ ] **TICKER**: cooling-off ended (ready for limit order decision)`
   - If empty: explicitly print `_Nothing needs your decision today._`

2. **`## 2. New candidates proposed`**
   - Markdown table, **capped at 5 rows** (`daily_digest_top_n`), ranked by Module 03 composite score.
   - Columns: `Ticker | Channel / Screener | Key numbers (code) | Why flagged | Analysis`
   - Explicit disclaimer: *"Each row is a proposal, not a recommendation to buy."*
   - If none: `_No new candidates cleared thresholds today._`

3. **`## 3. Candidates: watchlist`**
   - Delta-only bullets for `journal/watchlist/` items with alerts (`ACTION_PRICE_APPROACHING`, `HISTORICAL_VALUATION_LOW`, `BIG_PRICE_MOVE`, `CATALYST_UPCOMING`, `NEW_FILING`, `INSIDER_ACTIVITY`, `WATCHLIST_KILL_HIT`).
   - Shows normalized price vs. `action_price` (% away) and historical percentile when triggered.

4. **`## 4. Owned: alerts`**
   - Delta-only bullets for `journal/portfolio/` items (`KILL_CRITERION_WARNING`, `DEEP_DISCOUNT_ADD`, upcoming earnings/catalysts, new filings, insider/short-interest spikes).
   - **Never prints share counts, portfolio values, or P&L** (preserves public/private boundary).

5. **`## 5. No change`**
   - Single comma-separated line of every monitored ticker checked cleanly with nothing to report, so silence is explicit.

6. **Footer & Run Health**
   - Timestamp (`Sources: data fetched YYYY-MM-DD HH:MM UTC. Numbers computed in code; judgments written by the AI.`).
   - If any ticker/provider failed during the run, append a compact **`## Pipeline warnings`** block listing ticker, step, and error message so silent failures never happen.

---

## 4. Reliability, Idempotency & Budget Guardrails

1. **Per-Ticker Fault Isolation:** Every fetch, scrape, metric calculation, or LLM call runs inside a guarded unit. A failed request for one ticker logs a warning and continues processing all remaining tickers.
2. **Idempotency:** Re-running the pipeline for the same `YYYY-MM-DD` overwrites `digest/YYYY-MM-DD.md` cleanly (unless `--no-overwrite` is set), reuses fresh cached EODHD/scraped snapshots per `meta.json` TTL, and never re-runs LLM deep-reads for tickers already analyzed on the same day.
3. **Hard Cost / Rate Caps (configured in `config/pipeline.yaml`):**
   - `max_eodhd_calls_per_run`: hard budget cap so a bug cannot exhaust daily API quota.
   - `max_llm_deep_reads_per_day`: default `3` (prevents runaway token usage when a market crash makes 40 stocks pass a screen simultaneously).
   - `request_timeout_seconds`: explicit timeout per HTTP/scraper/LLM call.
4. **Dry-Run & Offline Replay Mode:** `--offline` runs entirely from local `data/` cache with zero network calls and `mock` LLM tier for deterministic debugging.

---

## 5. Scheduling & Delivery Options

The orchestrator itself is a plain CLI (`python3 -m src.digest.run`) so scheduling stays decoupled from application logic. Supported execution hosts (choose one in setup):
- **Option A — Local macOS `launchd` / cron** (simplest; works directly with local `data/` cache and `my_portfolio/`).
- **Option B — Antigravity scheduled task (`/schedule`)** (triggers directly inside an Antigravity workflow).
- **Option C — GitLab CI scheduled pipeline** (runs on cloud runner and commits `digest/YYYY-MM-DD.md` via bot token; requires EODHD key in CI variables).

Optional notification hook (`src/digest/notify.py`): if `Section 1 (Needs your decision)` is non-empty, send a short alert (macOS notification / Telegram / email — strictly titles and ticker symbols, zero private portfolio amounts).

---

## 6. Python Package Interface (`src/digest/`)

| Module | Public Functions | Responsibility |
|---|---|---|
| `src/digest/pipeline.py` | `run_pipeline(mode, as_of_date, offline=False) -> PipelineResult` | Coordinates Steps 1–5 with budget caps and error isolation. |
| `src/digest/renderer.py` | `render_digest_markdown(result) -> str` | Renders deterministic Markdown matching `digest/_TEMPLATE.md`. |
| `src/digest/cooling_off.py` | `find_expired_cooling_off(decisions_dir, now_utc)` | Scans `decisions/*.md` for `READY_FOR_COOLING_OFF` records whose `cooling_off_until_utc <= now` to surface in Section 1. |
| `src/digest/notify.py` | `send_notification(summary)` | Optional pluggable alert when Section 1 is non-empty. |
| `src/digest/run.py` | CLI entrypoint (`python3 -m src.digest.run --mode daily`) | Parses flags, runs pipeline, writes `digest/YYYY-MM-DD.md` atomically, exits non-zero only on fatal config/state errors. |

---

## 7. Acceptance Criteria

- [ ] `python3 -m src.digest.run --mode monitor-only --offline` produces a valid `digest/YYYY-MM-DD.md` containing all 5 template sections from cached fixtures.
- [ ] An active `READY_FOR_COOLING_OFF` file in `decisions/` with `cooling_off_until_utc` in the past automatically surfaces in Section 1 (`Needs your decision`).
- [ ] Section 2 never exceeds `daily_digest_top_n` (default 5) rows even if 40 candidates pass screening.
- [ ] A simulated API timeout on 1 ticker does not prevent the digest from rendering for all other tickers, and appears cleanly under `## Pipeline warnings`.
- [ ] Privacy check guarantees zero share counts or currency account balances ever render into `digest/YYYY-MM-DD.md`.
