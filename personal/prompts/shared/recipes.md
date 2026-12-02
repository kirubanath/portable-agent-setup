# Worker recipes and dispatch

Use this guide when a `lead` splits a phase into worker tasks and starts code workers via `~/.agents/models.md` and `~/.agents/runners.md`.

## One recipe per part

Write each worker brief to `tasks/recipes/<phase>-<part>.md` before starting the worker. Keep one part small enough for one sitting and one clean commit.
Paths under `tasks/` are relative to the primary checkout (the folder that holds `docs_<name>/`), not to the phase worktree. This keeps recipes and reports out of the phase diff. Write absolute paths in the recipe so the worker cannot mix up the two folders.
When more than one programme runs in one repository, put the programme name first in each file name under `tasks/` (`tasks/recipes/<name>-<phase>-<part>.md`).
Start the worker with the recipe path as its brief (`subagent_type: "worker"` in Claude Code, `~/.agents/roles/worker.md`).

Every recipe contains these seven blocks:

1. **Goal:** two plain sentences stating what changes and why.
2. **Worktree and owned files:** exact worktree path, exact files the worker may read, and exact files the worker may edit or create. Touch nothing outside this list.
3. **Prior rulings:** numbered decisions and constraints from `docs_<name>/README.md` or the phase file.
4. **Numbered steps and literal pass lines:** exact commands to run, test names to add, and literal output or exit code `0` required for each step.
5. **Report path:** `tasks/recipes/<phase>-<part>-report.md` recording each step command, last 20 lines of real output, `PASS` or `FAIL`, `git diff --stat`, and rulings taken.
6. **Rulings you take yourself:**
   - Rerun `make` with `SHELL=/bin/bash` if `/bin/sh` syntax fails.
   - Check `uptime` (and `heavy --` when installed) before heavy builds or suites so load stays under `~/.agents/machine.md`.
   - Exclude `.env*` from every search (`rg --glob '!*.env*'`). Never read or print `.env` files or secrets.
   - If a literal pass line differs only in harmless wording while the assertion plainly passed, quote the real line and mark `PASS`.
7. **Hard stops (stop and report without guessing):**
   - Any guard exit `77` (`REFUSED`) or permission denial.
   - A pass line still failing after one environment retry.
   - Any needed edit outside **Owned files** or against a prior ruling.
   - Any command that pushes, stashes, merges, deploys, or touches staging or production.

## Starting, checking, and closing workers

- **Startup screen check (CLI / Orca workers):** after starting a terminal worker (`codex` or `claude` in Orca), read its screen once (`orca terminal read --terminal <handle> --screen`). If an "Update available" prompt blocked startup, send the skip option (never upgrade tools mid-run), and re-send the recipe if the prompt swallowed it.
- **Bounded wait and drift check:** wait on subagent completion or `orca orchestration check --wait --types "worker_done,escalation,question" --timeout-ms 1500000 --json` (25 minutes). If a wait times out without `worker_done`, read the worker's screen and `git status` once to catch stuck prompts or scope drift before waiting again.
- **Two-step cleanup in Orca:** after a worker finishes, run both `orca orchestration worker-release --dispatch <id>` and `orca terminal close --terminal <handle>` so no retained terminal tab stays open.
- **Parallel rule:** run two or three workers in parallel only when their **Owned files** do not overlap. They share the phase worktree and do not commit. A part that needs its own build or database gets its own worktree (`~/.agents/prompts/lead.md`).
