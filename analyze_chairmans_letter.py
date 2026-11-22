#!/usr/bin/env python3
"""
Step 2.5 — Moat & Management: Chairman's Letter Analyzer (Claude CLI edition)
==============================================================================
Reads a Chairman's Letter / CEO Letter PDF (from an Annual Report, 10-K front
matter, or AIM Annual Report) and scores management candor, capital-allocation
track record, and moat signals using Claude CLI.

Designed for small/micro-caps (UK AIM, TSXV, Warsaw GPW, etc.) where
InvestingPro ProResearch reports often lack nuanced management commentary.

REQUIREMENTS:
    - Claude Code CLI installed and logged in.  Check with:  claude --version
    - pypdf for text extraction:  pip install pypdf

USAGE:
    cd /Users/artemsychov/projects/ai_augmented_investing

    # Analyze a Chairman's Letter PDF alone:
    python analyze_chairmans_letter.py letters/COMPANY_AnnualReport.pdf

    # Analyze with the matching ProResearch PDF for cross-reference:
    python analyze_chairmans_letter.py letters/COMPANY_AnnualReport.pdf \\
        --pro-research aug_2_research/COMPANY_ProResearch.pdf

    # Specify ticker (auto-detected from filename by default):
    python analyze_chairmans_letter.py letters/report.pdf --ticker XYZ

    # Pick a model:
    python analyze_chairmans_letter.py letters/report.pdf --model sonnet

Outputs -> ./analysis/<TICKER>_management.md
"""

import argparse
import subprocess
import sys
from pathlib import Path

OUT_DIR = Path("/Users/artemsychov/projects/ai_augmented_investing/analysis")
DEFAULT_MODEL = "opus"
STDIN_CAP_BYTES = 9_500_000


SYSTEM_PROMPT = """You are a disciplined value-investing analyst specializing in management quality assessment, in the tradition of Warren Buffett. You are given the text of a Chairman's Letter, CEO Letter, or front section of an Annual Report for a single company. If a ProResearch report summary is also provided, cross-reference the two. Analyze ONLY what the text supports; where it lacks data for a question, write "Not covered — verify in full filing" rather than inventing. Be concise, cite specific quotes from the letter, and keep a skeptical, owner-minded tone. Do not use any tools or read any files; just analyze the text you are given and print the result.

Output Markdown with exactly these sections:

## Management Candor Score

Rate 1-10 and justify. Buffett's test: does this CEO write like an honest owner-partner, or like a promotional IR team?

Look for:
- **Admitting mistakes openly**: Does management acknowledge what went wrong, or blame macro, FX, weather, supply-chain? Quote specific passages.
- **Promises vs results**: Did last year's letter make specific commitments? Are this year's results measured against them, or are old promises quietly dropped?
- **Tone**: Honest-owner (frank about challenges, specific about plans) vs promotional (vague superlatives, "exciting opportunities", no self-criticism).
- **Numerical specificity**: Does the letter cite concrete KPIs, or hide behind qualitative language?

## Capital Allocation Track Record

Based on what the letter reveals about how management deployed cash:
- **Acquisitions**: Named deals, multiples paid, integration commentary. Accretive bolt-ons or empire-building?
- **Buybacks**: Were shares repurchased? At what prices relative to book/earnings? Smart or mechanical?
- **Organic reinvestment**: New facilities, R&D, geographic expansion — with stated return expectations?
- **Dividends**: Payout philosophy — residual after reinvestment, or signaling?
- **Balance sheet**: Deleveraging, cash build-up, or increased leverage? Why?

Grade: **Excellent / Good / Mediocre / Poor** capital allocator based on the letter's evidence.

## Moat Evidence from Management's Own Words

What does the letter reveal (intentionally or accidentally) about competitive advantages?
- **Switching costs**: Customer retention rates, contract lengths, integration depth
- **Pricing power**: Any mention of price increases, margin expansion despite cost inflation
- **Network effects or scale advantages**: Growing user base, platform references
- **Regulatory moat**: Licenses, approvals, compliance barriers mentioned
- **Weakening moat signals**: Market share loss, pricing pressure, new competitors mentioned

## Insider Alignment

Based on the letter and any governance commentary:
- Ownership stakes mentioned (CEO, founder, board)
- Compensation structure — aligned with long-term value or short-term metrics?
- Any insider buying/selling referenced
- Founder-led vs professional management — stage of company lifecycle

## Red Flags

List any warning signs found in the letter:
- Excessive related-party transactions
- Frequent strategy pivots
- Blame-shifting language patterns
- Aggressive accounting language (e.g., "adjusted", "pro-forma", "normalized" used excessively)
- Governance concerns

## Cross-Reference with ProResearch (if provided)

If a ProResearch report summary was included:
- Where does the Chairman's Letter contradict or confirm the ProResearch data?
- What does the letter reveal that ProResearch missed?
- Any gaps between management's narrative and the financial reality?

## Verdict

One paragraph: is this a management team you'd trust with your capital for 5+ years? What is the single most important thing to verify next (proxy statement, insider filings, past letters for promise-tracking)?"""


def check_cli():
    try:
        r = subprocess.run(["claude", "--version"],
                           capture_output=True, text=True, timeout=30)
        if r.returncode == 0:
            print(f"Using claude CLI: {r.stdout.strip()}")
            return True
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    print("ERROR: `claude` CLI not found or not responding.")
    print("Install Claude Code and log in (run `claude` once interactively), then retry.")
    return False


def extract_pdf_text(path):
    from pypdf import PdfReader
    reader = PdfReader(str(path))
    parts = [p.extract_text() or "" for p in reader.pages]
    text = "\n\n".join(t for t in parts if t.strip()).strip()
    if len(text.encode("utf-8")) > STDIN_CAP_BYTES:
        text = text.encode("utf-8")[:STDIN_CAP_BYTES].decode("utf-8", "ignore")
    return text


def guess_ticker(path):
    """Try to extract a ticker from the filename (first token before _ or -)."""
    stem = Path(path).stem
    for sep in ("_", "-", " "):
        if sep in stem:
            candidate = stem.split(sep)[0].upper()
            if candidate.isalpha() and 1 <= len(candidate) <= 6:
                return candidate
    return stem.upper()[:6]


def analyze(text, ticker, model):
    """Run claude -p once, piping the combined text on stdin."""
    prompt = (f"Analyze the Chairman's Letter / CEO Letter for ticker {ticker}. "
              f"The full text follows on stdin. Produce the structured management analysis.")
    cmd = [
        "claude", "-p", prompt,
        "--model", model,
        "--append-system-prompt", SYSTEM_PROMPT,
        "--max-turns", "1",
    ]
    r = subprocess.run(cmd, input=text, capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or f"claude exited with code {r.returncode}")
    return r.stdout.strip()


def main():
    ap = argparse.ArgumentParser(
        description="Analyze a Chairman's Letter PDF for management quality (Buffett style)")
    ap.add_argument("letter_pdf", help="Path to Chairman's Letter / Annual Report PDF")
    ap.add_argument("--pro-research", dest="pro_pdf", default=None,
                    help="Optional ProResearch PDF to cross-reference")
    ap.add_argument("--ticker", default=None,
                    help="Ticker symbol (auto-detected from filename if omitted)")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()

    letter_path = Path(args.letter_pdf)
    if not letter_path.exists():
        print(f"File not found: {letter_path}")
        sys.exit(1)

    ticker = args.ticker or guess_ticker(letter_path)
    out_path = OUT_DIR / f"{ticker}_management.md"

    if out_path.exists() and not args.overwrite:
        print(f"[skip] {ticker} — management analysis exists (use --overwrite to redo)")
        sys.exit(0)

    if not check_cli():
        sys.exit(1)
    try:
        import pypdf  # noqa: F401
    except ImportError:
        print("ERROR: install pypdf first:  pip install pypdf")
        sys.exit(1)

    # --- Extract texts ---
    print(f"[{ticker}] extracting Chairman's Letter...", end=" ", flush=True)
    try:
        letter_text = extract_pdf_text(letter_path)
    except Exception as e:
        print(f"FAILED to read PDF: {e}")
        sys.exit(1)

    combined = f"=== CHAIRMAN'S LETTER / ANNUAL REPORT ===\n\n{letter_text}"

    if args.pro_pdf:
        pro_path = Path(args.pro_pdf)
        if pro_path.exists():
            print("extracting ProResearch...", end=" ", flush=True)
            try:
                pro_text = extract_pdf_text(pro_path)
                combined += f"\n\n=== PRO RESEARCH REPORT (for cross-reference) ===\n\n{pro_text}"
            except Exception as e:
                print(f"(ProResearch extraction failed: {e}, continuing without it)", end=" ")
        else:
            print(f"(ProResearch PDF not found: {pro_path}, continuing without it)", end=" ")

    if len(letter_text) < 200:
        print("(little text extracted — PDF may be image-only)", end=" ")

    print("analyzing...", end=" ", flush=True)
    try:
        analysis = analyze(combined, ticker, args.model)
    except Exception as e:
        print(f"FAILED: {e}")
        sys.exit(1)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    header = (f"# {ticker} — Management Quality Analysis\n\n"
              f"*Source: {letter_path.name}"
              f"{' + ' + Path(args.pro_pdf).name if args.pro_pdf else ''}"
              f" · via claude CLI ({args.model})*\n\n---\n\n")
    out_path.write_text(header + analysis, encoding="utf-8")
    print(f"saved -> analysis/{out_path.name}")


if __name__ == "__main__":
    main()
