# Role to model config

This file is the single source of truth for which model family, model ID, and effort level run each role.
Edit the table below anytime. Then run `agent-kit models` to sync local agent definitions and tool defaults.
`agent-kit models` writes the `daily` row into `~/.claude/settings.json` as the default model. A model that you pick with `/model` in Claude Code lasts only until the next `agent-kit models` or `agent-kit setup`. To change your default for good, change the `daily` row.

## Two-mode rule

1. **Direct prompt in an active chat:** when the owner invokes a prompt in an open chat, the current chat model runs it immediately. Never reject the current chat model or restart yourself.
2. **Starting another chat or subagent:** read the target role row below whenever you start a child chat, successor, subagent, or worker. Start it per `~/.agents/runners.md` or run `agent-kit start <role> [target]`.

## Role table

Default preset: 100% Claude. Change `Family`, `Model`, and `Effort` on any row to route that role to `claude`, `codex`, or `gemini`.

| Role | Family | Model | CLI alias | Effort | Responsibility |
|---|---|---|---|---|---|
| `daily` | `claude` | `claude-sonnet-5-5` | `sonnet` | `high` | Default interactive coding and analysis |
| `parent` | `claude` | `claude-fable-5-2` | `fable` | `medium` | Thin programme planner: decides with owner, writes phases and brief through `scribe` |
| `build` | `claude` | `claude-opus-5-5` | `opus` | `high` | Build orchestrator: starts one `lead` per phase, runs `check`, opens draft PRs |
| `lead` | `claude` | `claude-sonnet-5-5` | `sonnet` | `high` | Phase lead: splits one phase into recipes, starts `worker`s, checks pass lines |
| `lead_high` | `claude` | `claude-opus-5-5` | `opus` | `high` | Phase lead override used only when a phase file sets `thinking: high` |
| `worker` | `claude` | `claude-sonnet-5-5` | `sonnet` | `high` | Code engineer for one recipe inside owned files |
| `fix` | `claude` | `claude-opus-5-5` | `opus` | `medium` | Smallest code fix when a worker part fails its recheck |
| `check` | `claude` | `claude-opus-5-5` | `opus` | `high` | Independent checker: reads diff, report, and pass lines only |
| `scribe` | `claude` | `claude-sonnet-5-5` | `sonnet` | `medium` | Exact edits to `README.md`, `brief.md`, `ledger.md`, and HTML pages |
| `helper` | `claude` | `claude-sonnet-5-5` | `sonnet` | `medium` | Focused file reads, research, and log summaries (at most 150 words back) |

## Alternative model slugs by family

Use these slugs in the `Model` and `CLI alias` columns when switching a role to another family:

- **Claude (`claude`):** `claude-fable-5-2` (`fable`), `claude-opus-5-5` (`opus`), `claude-sonnet-5-5` (`sonnet`). Effort: `low`, `medium`, `high`, `xhigh`.
- **Codex (`codex`):** `gpt-6.1-sol` (`gpt-6.1-sol`), `gpt-6-luna` (`gpt-6-luna`). Effort: `medium`, `high`, `xhigh`.
- **Gemini (`gemini`):** `gemini-4-neon` (`gemini-4-neon`), `gemini-4-carbon` (`gemini-4-carbon`). Effort: `medium`, `high` (recorded only: no `gemini` command in `~/.agents/runners.md` passes an effort value).
