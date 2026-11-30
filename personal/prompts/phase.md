# Phase contract: standalone phase execution

Execute one phase or plan file end to end in two stages: Stage 1 (understand and brief) and Stage 2 (build and prove).
Run on the model already active in this chat. Read `~/.agents/models.md` and `~/.agents/runners.md` only when starting a helper or checker subagent.

## Inputs

- **`PHASE_FILE`** (required, `PLAN_FILE` is an alias): path to the phase or plan Markdown file. Ask once if missing.
- **`LANDING`** (optional, default `worktree`): create an isolated Git worktree off the remote base branch (`~/.agents/prompts/shared/worktrees.md`) and end in a draft pull request unless `./repos.md` or the owner specifies `main-direct`.
- **Optional companions** (apply only when attached in the same turn): `companions/unattended.md`, `companions/login-automation.md`, `companions/design-review.md`, or `companions/lanes-and-migrations.md`.

The phase file is the settled plan. Track execution progress in `tasks/todo.md` (or `tasks/todo-<phase-slug>.md` when running in parallel).

## Resume check

Before Stage 1, check whether `tasks/todo.md` (or `tasks/todo-<phase-slug>.md`) already holds an active checklist for `PHASE_FILE`. When it does, skip Stage 1. Fetch and rebase onto the remote base branch if needed, check `git log`, and continue Stage 2 from the first unfinished task.

## Stage 1: understand and brief (no code edits)

1. Check `git status` and ensure the base branch is clean and current. Create the phase worktree when `LANDING` is `worktree`.
2. Read `tasks/STATUS.md` (if present), `PHASE_FILE` in full, relevant `tasks/lessons.md` entries, and the affected code and tests.
3. Check every `file:line` claim in `PHASE_FILE` against the current code. Note anything that moved or contradicts the plan.
4. Check local test readiness (dependencies, local dev server or test runner, and whether any sign-in or secret from the owner will be needed).
5. Present a short two-part briefing:
   - **Plain story:** what this phase changes, why it matters, and what works differently when finished.
   - **Task plan and asks:** give one or two lines per task in `PHASE_FILE`. State any data impact, code mismatches, needed owner inputs, and questions that change product behavior.
6. Wait for owner approval unless the owner attached `companions/unattended.md` and no escape-hatch condition triggered.

## Stage 2: build and check end to end

1. Read `~/.agents/prompts/shared/build-rules.md` and follow it. Execute tasks in dependency order with one commit per task.
2. Run fast targeted checks before each commit per `~/.agents/prompts/shared/verification.md` (typecheck, lint on changed files, tests for touched code). Update `tasks/todo.md` after each commit.
3. Turn every acceptance item into a passing test with a plain claim name. Fix defects found on or beside your touched surface in their own regression test and commit. File unrelated defects in `tasks/BUGS.md`.
4. Before reporting a blocker, re-read the exact error output and test a minimal reproduction. Pause only for a real user-visible product decision or an owner-only credential.
5. Record any temporary local config or fixture tweak in the revert ledger (`~/.agents/prompts/shared/build-rules.md`) and restore it before finishing.
6. For UI changes, restart or rebuild the local app first, check the changed screens in a named `agent-browser` session, inspect console errors, and close that session.
7. Run the full landing gates in `~/.agents/prompts/shared/verification.md` once on the finished branch, write `tasks/phase-<id>-review-summary.md`, and land per `LANDING` (never force-push, never `git stash`).
8. Write task files, summaries, and documentation updates in Simplified Technical English (`asd-ste100` skill).

## Completion report

Start with `Implementation: complete at <SHA>` and `Release: not deployed | deployed`, and name `tasks/phase-<id>-review-summary.md`. List landed tasks and tests, surface bugs fixed, services touched, revert-ledger status, `tasks/BUGS.md` filings, and post-merge owner actions.
