# Companion: wait for prerequisite lanes before Stage 1

Attach alongside `~/.agents/prompts/phase.md` when a phase must wait until prerequisite phases (`WAIT_FOR`) land on `origin/<BASE_BRANCH>` and write their final ledger markers.

## Inputs

- **`WAIT_FOR`** (required): comma-separated phase labels (for example `WAIT_FOR: P1, P2`). Ask once if missing.
- **`WAIT_FIRST`** (optional, default `14400` seconds): initial sleep when prerequisites are not landed yet.
- **`WAIT_EVERY`** (optional, default `1800` seconds): poll interval up to a 12-hour (`43200` seconds) ceiling.

## Before the gate opens

Derive only three gate values per label in `WAIT_FOR` from `docs_<name>/phases/`:

1. **Branch name** (or `-` when landing directly on `<BASE_BRANCH>`).
2. **Ledger path** written by that phase's final task.
3. **Exact prefix** of that phase's final completion line (plus landed receipt SHA if the branch was already removed).

Ask in one line if any of the three is missing. Do **not** create your worktree or inspect product code before the gate opens, because prerequisite phases are still changing the code.

## Two-signal readiness rule

Run one background shell loop (logging to `tasks/wait-for-lanes-<slug>.log` with a 12-hour ceiling) that wakes you once when **every** phase in `WAIT_FOR` proves both signals:

1. **Git ancestry:** `git fetch --prune origin` succeeds and `git merge-base --is-ancestor <branch-or-receipt-sha> origin/<BASE_BRANCH>` exits `0`. Never treat a removed branch without a receipt SHA or an unticked `todo.md` box as proof.
2. **Final ledger marker:** the exact completion line appears in that phase's ledger file.

## When the background wait wakes you

- **`GATE OPEN`:** start `phase.md` Stage 1 fresh on the updated codebase. Expect line numbers and surrounding code to move from prerequisite work. Search by symbol and update line references without stopping unless a task became impossible or wrong.
- **`GATE TIMEOUT` or `GATE ERROR`:** do not start Stage 1. Report which prerequisite labels remain open, whether their `tasks/todo-*.md` counts moved, and wait for the owner.
