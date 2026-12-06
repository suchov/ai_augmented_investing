#!/usr/bin/env python3
"""
Pre-Buy Decision Gate Helper
============================
Prepares ticker context from existing repository analyses/watchlist/decisions
and generates a structured decision gate protocol in decisions/TICKER_YYYY-MM-DD.md.

Usage:
    python3 src/pre_buy_gate.py AAPL
    python3 src/pre_buy_gate.py BRK.B --cooling-off-hours 24
    python3 src/pre_buy_gate.py KSPI --overwrite
"""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
from pathlib import Path
import re


DEFAULT_CONFIG = {
    "cooling_off_hours": 48,
    "gates": [
        {
            "id": "margin_of_safety",
            "title": "Запас міцності (Margin of Safety)",
            "prompt": (
                "На скільки може впасти FCF, маржа або мультиплікатор оцінки протягом 3 років, "
                "щоб позиція все ще не стала для тебе проблемною? Який буфер безпеки тут закладено?"
            ),
            "min_detail_check": True,
        },
        {
            "id": "anti_fomo_inversion",
            "title": "Анти-FOMO та Інверсія",
            "prompt": (
                "Що зараз рухає рішенням — фундаментальні зміни чи страх не встигнути (FOMO)? "
                "Які 2–3 сценарії можуть знищити цей бізнес або твою тезу?"
            ),
            "min_detail_check": True,
        },
        {
            "id": "exit_kill_criteria",
            "title": "Критерії відмови (Exit / Kill Criteria)",
            "prompt": (
                "За якими конкретними фактами або показниками (не просто за рухом ціни) "
                "ти визнаєш, що теза помилкова, і закриєш позицію?"
            ),
            "min_detail_check": True,
        },
    ],
}


def _parse_simple_yaml(raw: str) -> dict:
    """Minimal fallback parser for config/pre_buy_checklist.yaml if PyYAML is absent."""
    data: dict = {"gates": []}
    current_gate: dict | None = None
    in_gates = False
    in_list_key: str | None = None

    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        indent = len(line) - len(line.lstrip(" "))

        if indent == 0 and ":" in stripped:
            in_list_key = None
            key, val = stripped.split(":", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if key == "gates":
                in_gates = True
            else:
                in_gates = False
                if val.isdigit():
                    data[key] = int(val)
                elif val:
                    data[key] = val
            continue

        if in_gates:
            if stripped.startswith("- id:"):
                current_gate = {"id": stripped.split(":", 1)[1].strip().strip('"').strip("'")}
                data["gates"].append(current_gate)
                in_list_key = None
            elif current_gate is not None:
                if stripped.startswith("- ") and in_list_key:
                    current_gate.setdefault(in_list_key, []).append(
                        stripped[2:].strip().strip('"').strip("'")
                    )
                elif ":" in stripped:
                    k, v = stripped.split(":", 1)
                    k = k.strip()
                    v = v.strip().strip('"').strip("'")
                    if not v:
                        in_list_key = k
                        current_gate[k] = []
                    elif v.lower() in ("true", "false"):
                        current_gate[k] = v.lower() == "true"
                        in_list_key = None
                    else:
                        current_gate[k] = v
                        in_list_key = None

    return data


def load_config(cfg_path: Path) -> dict:
    if not cfg_path.exists():
        return DEFAULT_CONFIG
    raw = cfg_path.read_text(encoding="utf-8")
    try:
        import yaml  # type: ignore

        loaded = yaml.safe_load(raw)
        if isinstance(loaded, dict):
            return loaded
    except ImportError:
        pass
    parsed = _parse_simple_yaml(raw)
    return parsed if parsed.get("gates") else DEFAULT_CONFIG


def _extract_key_lines(text: str, max_lines: int = 12) -> list[str]:
    """Extract concise metric/verdict lines from an analysis or watchlist markdown file."""
    keywords = (
        "roic",
        "roiic",
        "fcf",
        "owner earnings",
        "margin",
        "debt",
        "p/e",
        "fair value",
        "verdict",
        "status",
        "target",
        "revisit_if",
        "moat",
        "candor",
        "capital allocation",
    )
    hits: list[str] = []
    for line in text.splitlines():
        clean = line.strip()
        if not clean or clean.startswith("#"):
            continue
        low = clean.lower()
        if any(kw in low for kw in keywords):
            hits.append(clean[:180])
            if len(hits) >= max_lines:
                break
    return hits


def gather_repo_context(repo_root: Path, ticker: str) -> tuple[list[str], list[str]]:
    """Find repository artifacts mentioning the ticker and extract key metrics."""
    clean_ticker = re.sub(r"[^A-Z0-9]", "", ticker.upper())
    variants = {ticker.upper(), clean_ticker}
    if ticker.upper() == "KASPI":
        variants.add("KSPI")
    if ticker.upper() == "KSPI":
        variants.add("KASPI")

    candidate_globs = [
        "aug_2_research/analysis/*.md",
        "jul_12_research/analysis/*.md",
        "analysis/*.md",
        "journal/watchlist/*.md",
    ]

    found_sources: list[str] = []
    context_snippets: list[str] = []

    for pattern in candidate_globs:
        for path in sorted(repo_root.glob(pattern)):
            stem_upper = path.stem.upper()
            if any(stem_upper.startswith(v + "_") or stem_upper == v for v in variants):
                rel = path.relative_to(repo_root).as_posix()
                found_sources.append(rel)
                text = path.read_text(encoding="utf-8", errors="ignore")
                snippets = _extract_key_lines(text)
                if snippets:
                    context_snippets.append(f"### Source: `{rel}`")
                    context_snippets.extend(f"- {s}" for s in snippets)

    decisions_log = repo_root / "journal" / "decisions.md"
    if decisions_log.exists():
        log_text = decisions_log.read_text(encoding="utf-8", errors="ignore")
        matched_lines = [
            ln.strip()
            for ln in log_text.splitlines()
            if any(re.search(rf"\b{re.escape(v)}\b", ln.upper()) for v in variants)
        ]
        if matched_lines:
            found_sources.append("journal/decisions.md")
            context_snippets.append("### Source: `journal/decisions.md`")
            context_snippets.extend(f"- {ln[:180]}" for ln in matched_lines[:8])

    return found_sources, context_snippets


def main() -> None:
    parser = argparse.ArgumentParser(description="Pre-buy decision gate helper")
    parser.add_argument("ticker", help="Stock ticker, e.g. AAPL, BRK.B, KSPI")
    parser.add_argument("--config", default="config/pre_buy_checklist.yaml")
    parser.add_argument("--out-dir", default="decisions")
    parser.add_argument(
        "--cooling-off-hours",
        type=int,
        default=None,
        help="Override cooling-off window in hours (recommended: 24-48)",
    )
    parser.add_argument(
        "--status",
        default="NEEDS_STRESS_TEST",
        choices=["READY_FOR_COOLING_OFF", "NEEDS_STRESS_TEST", "REJECTED_BY_GATE"],
        help="Initial gate status",
    )
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing file for today")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    ticker = args.ticker.upper()

    cfg_path = Path(args.config)
    if not cfg_path.is_absolute():
        cfg_path = repo_root / cfg_path
    config = load_config(cfg_path)

    cooling_hours = (
        args.cooling_off_hours
        if args.cooling_off_hours is not None
        else int(config.get("cooling_off_hours", 48))
    )

    now = datetime.now(timezone.utc)
    cooling_until = now + timedelta(hours=cooling_hours)

    out_dir = Path(args.out_dir)
    if not out_dir.is_absolute():
        out_dir = repo_root / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    safe_ticker = re.sub(r"[^A-Z0-9._-]", "_", ticker)
    report_path = out_dir / f"{safe_ticker}_{now.strftime('%Y-%m-%d')}.md"
    if report_path.exists() and not args.overwrite:
        print(f"Decision record already exists: {report_path} (use --overwrite to regenerate)")
        return

    found_sources, context_snippets = gather_repo_context(repo_root, ticker)

    sources_block = (
        "\n".join(f"- `{src}`" for src in found_sources)
        if found_sources
        else "- None found in repo (run `analyze_reports.py` / `analyze_chairmans_letter.py` first)"
    )
    snippets_block = (
        "\n".join(context_snippets)
        if context_snippets
        else "_No pre-existing metrics extracted from repo files._"
    )

    gates = config.get("gates", [])
    sections = []
    for gate in gates:
        evidence = gate.get("required_evidence", [])
        evidence_lines = (
            "\n".join(f"  - [ ] {item}" for item in evidence)
            if evidence
            else "  - [ ] Concrete numbers / falsifiable facts provided"
        )
        sections.append(
            f"## {gate.get('title', gate.get('id'))}\n"
            f"- **Question:** {gate.get('prompt', '')}\n"
            f"- **Required Evidence:**\n{evidence_lines}\n"
            f"- **User Answer:** [PENDING]\n"
            f"- **AI Fact & Contradiction Check:** [PENDING]\n"
        )

    content = (
        f"# Pre-Buy Decision Record: {ticker}\n\n"
        f"- **Created (UTC):** {now.strftime('%Y-%m-%d %H:%M')}\n"
        f"- **Cooling-off until (UTC):** {cooling_until.strftime('%Y-%m-%d %H:%M')} ({cooling_hours}h)\n"
        f"- **Status:** `{args.status}`\n\n"
        f"## Repository Context & Metrics\n"
        f"**Detected Sources:**\n{sources_block}\n\n"
        f"{snippets_block}\n\n"
        f"---\n\n"
        + "\n".join(sections)
        + "\n## Final Gate Verdict\n"
        f"- **Status:** `{args.status}`\n"
        f"- **Decision:** HOLD / DO_NOT_BUY_YET\n"
        f"- **Contradictions Found:** [PENDING]\n"
        f"- **Notes:** [PENDING]\n"
    )

    report_path.write_text(content, encoding="utf-8")
    print(f"Created decision record template: {report_path}")
    print(f"Repo sources found for {ticker}: {len(found_sources)}")


if __name__ == "__main__":
    main()
