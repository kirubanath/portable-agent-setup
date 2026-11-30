# Models: who runs on what, where it is set, how it is enforced

This is one table. Every contract points here instead of naming a model. To change a model, change its row and the one place that the row names. That place is an agent definition under `.claude/agents/`, a start line, or `~/.codex/config.toml`. Make the change in no other place. A change is an owner decision, dated in the row. The model names below are example values. Cost came from long planner chats that re-read their own context. So the planner is kept thin and the build chat runs on a cheaper model.

| Role | Model and effort | Where set | How enforced |
|---|---|---|---|
| Parent chat (planner) | Fable 5.1 (example). Thin: talks with the owner, takes product decisions, writes handovers. Edits no file itself (a `scribe` does), reads no large file, runs no monitors or polls, hands over after one compaction, about 60 turns or a natural checkpoint | `--model fable` in the start line (`prompts/commands.md`, the start scripts) | The start line. A chat started without `--model` falls back to the default in `~/.claude/settings.json`, so never start a parent or build chat without it |
| Build chat | Opus 5.5 (example), high effort. Dispatches leads, waits, relays, lands and pushes. Hands over after one compaction, about 100 turns or a natural checkpoint | `--model opus` in the start line | The start line |
| Lead | Sonnet 5.5 (example), medium effort, for every phase. Opus 5.5, high effort, only when the phase file says "thinking: high". Hands back at about 60k tokens of context | The agent type `lead`, defined in `.claude/agents/lead.md`. The build chat passes `model: opus` and `effort: high` only when the phase file says so | The agent definition and the build chat |
| Correction | Opus 5.5 (example), medium effort. When a worker part fails its recheck, or when the lead must write code itself, the lead starts one `fix` agent with the recipe, the report and the diff. It makes the smallest correction, runs the pass lines and reports. One brief, one fix, then closed | The agent type `fix`, defined in `.claude/agents/fix.md` | The agent definition |
| Independent check | Opus 5.5 (example), high effort. For critical code, every landing, and anything that reaches staging, production or a person | The agent type `check`, defined in `.claude/agents/check.md`. Started as `subagent_type: check` | The agent definition |
| Engineer, config B (default, `workers-codex.md`) | A coding model through the worker tool, from a recipe (example: `gpt-6.1-sol`, reasoning effort xhigh) | `~/.codex/config.toml`. A single worker may override with `worker-start --model` | The tool launches the worker with the global config. The worker list shows the provider and model |
| Engineer, config A (`workers-claude.md`, only on the owner's word) | Opus 5.5 by default. Sonnet 5.5 for an ordinary small part when the lead says so | The lead names the model when it starts the subagent | The brief of the lead |
| Scribe | Sonnet 5.5 (example), medium effort. Page, README, brief, ledger and log edits from a one-line instruction | The agent type `scribe`, defined in `.claude/agents/scribe.md` | The agent definition |
| Every other helper (reads, diagnoses, research) | Sonnet 5.5 (example) by default. Opus only when the brief names the task as critical | `CLAUDE_CODE_SUBAGENT_MODEL=<model id>` in `~/.claude/settings.json` | The global default catches any call that names no model |

Rules:

- Nobody picks a model by their own choice. Each role passes what this table says.
- Every programme keeps one short `<PROGRAMME>/TODAY.md`. The scribe of the parent writes it each morning. It states where things stand in ten lines and names the files to read.
- Every agent reads that file first, in place of a new read of the ledger and the phases.
- The velocity line of the build chat names the models that ran. It also names the token split from `ccusage daily --breakdown`. This is how a drift shows up the next morning.
- Every recipe names the heavy-job wrapper. A test suite, a build, an image build or an environment bring-up runs as `bash "<WORKSPACE>/scripts/heavy" -- <command>`, with `--alone` for a suite that needs the machine to itself.
