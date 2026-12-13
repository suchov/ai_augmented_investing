#!/usr/bin/env python3
"""
Step 2 — AI Analyst
===================
Reads each Pro Research PDF in the project folder and analyzes it through a
pluggable LLM backend (`call_llm` placeholder — wire up Antigravity or any
other model CLI/SDK when rebuilding the pipeline).

REQUIREMENTS:
    - pypdf for text extraction:  pip install pypdf
    - An LLM backend implemented in `call_llm()` below.

USAGE:
    cd /Users/artemsychov/projects/ai_augmented_investing
    python3 analyze_reports.py                 # analyze every *_ProResearch*.pdf
    python3 analyze_reports.py LULU CHTR       # only specific tickers
    python3 analyze_reports.py --overwrite     # redo even if analysis exists
    python3 analyze_reports.py --model default # pick a model name passed to call_llm()

Outputs -> ./research/analysis/<TICKER>_analysis.md
"""

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent
FOLDER = REPO_ROOT / "research" / "reports"
OUT_DIR = REPO_ROOT / "research" / "analysis"
DEFAULT_MODEL = "default"
INPUT_CAP_BYTES = 9_500_000     # safety cap on extracted text size

SYSTEM_PROMPT = """You are a disciplined value-investing analyst in the tradition of late-period Warren Buffett (capital-allocation focus) and Peter Lynch. You are given the text of an InvestingPro "Pro Research" report for a single company (it follows this message on stdin). Analyze ONLY what the report supports; where it lacks data for a question, write "Not covered in report — verify in 10-K" rather than inventing figures. Be concise and specific, cite numbers from the report where available, and keep a skeptical, owner-minded tone. Do not use any tools or read any files; just analyze the text you are given and print the result.

Output Markdown with exactly these sections:

## Business
- How does the company earn money?
- Does it have a moat? What kind (switching costs, network effects, brand, regulatory, cost advantage, data)?
- Who are the main competitors?

## Financials
- Revenue CAGR, EPS CAGR, FCF CAGR (state the period if given)
- ROIC / returns on capital
- Debt level and balance-sheet health

## Late-Buffett Deep Metrics

### Owner Earnings
Compute: Owner Earnings = Net Income + D&A − Maintenance CapEx ± Changes in Working Capital.
Separate total CapEx into Maintenance vs Growth CapEx using any management commentary, segment notes, or D&A-to-CapEx ratios in the report. If the report does not distinguish them, estimate Maintenance CapEx ≈ D&A and state the assumption. Show the calculation step by step and the final Owner Earnings figure. Compare Owner Earnings to reported FCF — if they diverge significantly, explain why.

### Return on Incremental Invested Capital (ROIIC)
Compute: ROIIC = Δ NOPAT (over the last 3–5 years) / Δ Invested Capital (over the same period).
Is the company earning ≥ 15% on each new dollar retained and reinvested? If ROIIC is below the company's base ROIC, flag it — management may be burning retained earnings on low-return diversification or overpriced M&A. Show the numbers and the trend direction.

### Pricing Power & Inflation Pass-Through Test
Examine gross margins over the last 3–5 years. During periods when input costs (COGS, raw materials, labor, freight) spiked:
  - Did gross margins hold steady or expand? → Evidence of a consumer monopoly / pricing power.
  - Did gross margins compress? → Commodity business that cannot pass costs through.
State the margin range (high / low / current) and your verdict: **Pricing Power**, **Partial Pass-Through**, or **Commodity / No Pricing Power**.

### Capital Allocation Scorecard
How does management deploy free cash flow? Rate each channel used (cite amounts or % of FCF where possible):
  - **Buybacks**: Were shares repurchased below intrinsic value, or did management buy at cycle-high prices?
  - **Bolt-on Acquisitions**: At what multiples? Accretive or dilutive to ROIC?
  - **Organic Reinvestment**: CapEx-to-sales trend — investing for growth or just maintaining?
  - **Dividends**: Sustainable payout ratio?
  - **Debt Paydown or Cash Hoarding**: Appropriate given the business's capital needs?
Give an overall grade: **Excellent / Good / Mediocre / Poor** capital allocator.

## Risks
- Regulatory exposure
- AI / technological disruption
- Customer or supplier concentration
- Any other red flags the report raises

## Valuation
- The report's fair-value estimate and implied upside/downside
- Owner Earnings yield at the current price (Owner Earnings / Market Cap)
- Whether the current price looks cheap, fair, or rich given the fundamentals
- What the market may be missing (bull) and what could go wrong (bear)

## Verdict
One paragraph: would a patient value investor want to dig deeper here? Highlight which of the four Late-Buffett metrics is the strongest signal (positive or negative) and what is the single most important thing to verify next in the 10-K."""


def extract_pdf_text(path):
    from pypdf import PdfReader
    reader = PdfReader(str(path))
    parts = [p.extract_text() or "" for p in reader.pages]
    text = "\n\n".join(t for t in parts if t.strip()).strip()
    if len(text.encode("utf-8")) > INPUT_CAP_BYTES:
        text = text.encode("utf-8")[:INPUT_CAP_BYTES].decode("utf-8", "ignore")
    return text


def find_pdfs(only_tickers):
    pdfs = {}
    for p in sorted(FOLDER.glob("*_ProResearch*.pdf")):
        ticker = p.name.split("_")[0].upper()
        pdfs.setdefault(ticker, p)
    if only_tickers:
        want = {t.upper() for t in only_tickers}
        pdfs = {t: p for t, p in pdfs.items() if t in want}
    return pdfs


def call_llm(prompt: str, system_prompt: str, input_text: str, model: str) -> str:
    """Universal LLM runner placeholder.

    Replace this body with your preferred backend (e.g., Antigravity CLI/SDK,
    Gemini API, or another model runner) and return the generated Markdown.
    """
    raise NotImplementedError(
        "LLM backend not configured yet. Implement `call_llm()` in "
        "analyze_reports.py (e.g., using Antigravity or another model SDK/CLI)."
    )


def analyze(text, ticker, model):
    """Run the configured LLM backend on the report text. Returns analysis str."""
    prompt = (f"Analyze the Pro Research report for ticker {ticker}. "
              f"The full report text follows. Produce the structured analysis.")
    return call_llm(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT,
        input_text=text,
        model=model,
    ).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tickers", nargs="*", help="Optional list of tickers to limit to")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    args = ap.parse_args()

    if not FOLDER.exists():
        print(f"Folder not found: {FOLDER}")
        sys.exit(1)
    try:
        import pypdf  # noqa: F401
    except ImportError:
        print("ERROR: install pypdf first:  pip install pypdf")
        sys.exit(1)

    pdfs = find_pdfs(args.tickers)
    if not pdfs:
        print("No matching *_ProResearch.pdf files found. "
              "Run the rename script first, or check the ticker names.")
        sys.exit(1)

    OUT_DIR.mkdir(exist_ok=True)
    print(f"Analyzing {len(pdfs)} report(s) with model '{args.model}'\n")
    done, skipped, failed = 0, 0, 0

    for ticker, pdf in pdfs.items():
        out_path = OUT_DIR / f"{ticker}_analysis.md"
        if out_path.exists() and not args.overwrite:
            print(f"  [skip] {ticker} — analysis exists (use --overwrite to redo)")
            skipped += 1
            continue

        print(f"  [{ticker}] extracting...", end=" ", flush=True)
        try:
            text = extract_pdf_text(pdf)
        except Exception as e:
            print(f"FAILED to read PDF: {e}")
            failed += 1
            continue
        if len(text) < 200:
            print("(little text extracted — PDF may be image-only)", end=" ")

        print("analyzing...", end=" ", flush=True)
        try:
            analysis = analyze(text, ticker, args.model)
        except Exception as e:
            print(f"FAILED: {e}")
            failed += 1
            continue

        header = f"# {ticker} — AI Analyst Summary\n\n*Source: {pdf.name} · model: {args.model}*\n\n---\n\n"
        out_path.write_text(header + analysis, encoding="utf-8")
        print(f"saved -> research/analysis/{out_path.name}")
        done += 1

    print(f"\nDone. {done} analyzed, {skipped} skipped, {failed} failed.")
    if done:
        print(f"Output folder: {OUT_DIR}")


if __name__ == "__main__":
    main()
