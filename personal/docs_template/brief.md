# Brief

This file tells the `build` chat what to run right now.

## Released phases (in order)

1. `phases/1-<slug>.md` (worktree `feat/<slug>`, independent or depends on `none`)

## Waiting on the owner

- None right now.

## Optional companions for this run

- None (attach `~/.agents/prompts/companions/lanes-and-migrations.md` here only when parallel phases run local database lanes or sequential migrations).

## Run rules

- Run until every released phase above lands or hits a real product or guard blocker.
- Respect computer load and browser limits (`~/.agents/WORKING-STYLE.md` section 13 and `~/.agents/machine.md`).
- Hand over automatically (`~/.agents/prompts/handover.md`) when `agent-kit context` reaches `used_percentage >= 65`, after one compaction, or around 100 turns.
