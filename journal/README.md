# Decision Journal — an External Brain for Value Investing

A system of three files + an interview mode for the Claude CLI.
Designed for an AuDHD profile: zero blank pages, zero daily discipline,
every entry self-contained, initiation through dialogue.

## Structure

```
journal/
├── inbox.md                     # idea capture, 15 seconds per entry
├── decisions.md                 # decision log (buy / sell / pass)
├── watchlist/
│   ├── _TEMPLATE.md             # template for a new ticker
│   └── PGR.md                   # example of a filled-in file
├── portfolio/
│   └── _TEMPLATE.md             # owned positions: thesis + kill criteria (no amounts)
└── .claude/skills/journal/
    └── SKILL.md                 # interview mode for Claude Code
```

## Workflow

1. **Capture.** Saw a ticker → one line in `inbox.md`. No evaluation.
   The 30-second rule: if you didn't write it down right away, the idea doesn't exist.

2. **Triage (when there's a hyperfocus window).** Run `claude` in the repo root and say
   `triage inbox` — Claude goes through the lines, asks questions about each one,
   and either creates `watchlist/TICKER.md`, or writes a pass entry in `decisions.md`,
   or leaves it in the inbox with the `later` tag.

3. **Decision.** Buy / sell / deliberately decline → tell Claude
   `journal: decision on TICKER` — it interviews you and writes the entry in `decisions.md`.

4. **Review without willpower.** Every watchlist file has a `next_catalyst` with a date →
   set a calendar event with the text "open watchlist/TICKER.md".
   The trigger is external, tied to a specific file.
   The quarterly calibration pass is anchored to the release of the Semper Augustus letter.

## Key Rules

- **The pass log is the most valuable part.** Every pass is recorded with the reason
  and a condition for coming back (`revisit_if`). It protects against re-researching
  the same ticker 4 months later.
- **One active domain.** The files require no maintenance. If investing
  is parked for a month, the system loses nothing; everything sits in the files.
- **Claude reads the journal on its own.** When analyzing a new idea in the pipeline, Claude
  first greps decisions.md and watchlist/ — and tells you if you've already looked at it.

## Integration into ai_augmented_investing

Copy the contents of this folder into the repo root (or into a `journal/` subfolder,
then update the paths in SKILL.md). The skill is picked up automatically
if `.claude/skills/journal/SKILL.md` sits in the project root.
