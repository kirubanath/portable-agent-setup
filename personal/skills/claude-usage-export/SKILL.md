---
name: claude-usage-export
description: Export a month, or any date range, of Claude Code and Codex usage from ccusage as JSON and shareable PNG cards (Claude Code, Codex, and both on one card). Use when the owner asks for usage, token or cost numbers, or a usage image for a month.
---

# Usage export

One command reads this machine's Claude Code and Codex records through `ccusage`, checks that every daily, model and token total adds up, and writes the month's files into one folder. Run it on the machine where the work happens.

```mermaid
flowchart LR
    Records[Claude and Codex chat records] --> Ccusage[ccusage daily reports]
    Ccusage --> Raw[claude and codex JSON]
    Raw --> Summary[usage JSON, checked totals]
    Summary --> Cards[Three PNG cards]
```

## Run

```sh
python3 \
  "<SKILLS_DIR>/claude-usage-export/scripts/export_usage.py" \
  --month 2026-10
```

| Option | Default | Meaning |
|---|---|---|
| `--month YYYY-MM` | this month | A current month runs to today and is labelled month to date |
| `--since YYYY-MM-DD`, `--until YYYY-MM-DD` | none | A custom range instead of a month, for example a Tuesday-to-Tuesday week. `--until` defaults to today. Cannot be combined with `--month`. Files are named `<since>_to_<until>`, and the default folder is `tmp/usage/<since>_to_<until>` |
| `--timezone` | `Asia/Kolkata` | Which calendar day each message counts on |
| `--codex-until YYYY-MM-DD` | none | Optional, never part of a normal run. Leaves out Codex use after this date and states what was left out. Codex is in active use (it writes most of the code), so no cutoff is applied unless the owner asks for one |
| `--output-dir` | `<WORKSPACE>/tmp/usage/<month>` | Where the files go; a rerun replaces them |
| `--render-only` | off | Redraws the cards from the `claude-` and `codex-` JSON already in the folder, without reading usage again |

A week, Tuesday 27 October to Tuesday 3 November 2026:

```sh
python3 \
  "<SKILLS_DIR>/claude-usage-export/scripts/export_usage.py" \
  --since 2026-10-27 --until 2026-11-03
```

## Output

| File | Contents |
|---|---|
| `claude-<month or range>.json`, `codex-<month>.json` | ccusage's daily reports, unchanged |
| `usage-<month>.json` | Both tools and the combined total: tokens by type, cost, days, models, and what `--codex-until` left out |
| `usage-<month>.png` | The card to share: both tools together, stacked daily chart, token table, models |
| `claude-<month>.png`, `codex-<month>.png` | One card per tool |

## Reading the numbers

- Total tokens include cache writes and repeated cache reads, so they are far larger than the text written.
- Cost is ccusage's estimate at API list prices, not what the subscriptions charge. Codex cost exists per day only, so Codex models show tokens without cost. A model marked as priced by fallback had no exact price in ccusage.
- A hatched date has no usage recorded on this machine.
- Both Claude accounts are counted: every Orca account folder on this machine links to `~/.claude/projects`. The counts cover this machine only; work on another machine is not included.

## Check before handing over

1. The command prints the folder and the Claude Code, Codex and combined totals.
2. Look at each PNG for clipped or overlapping labels.
3. Give the owner the path of `usage-<month>.png` and the three totals.

Tests: `python -m unittest test_export_usage` from `scripts/`.
