# Phase contract: standalone phase execution

Execute one phase or plan file end to end in two stages: Stage 1 (understand and brief) and Stage 2 (build and prove).
Run on the model already active in this chat. Read `~/.agents/models.md` and `~/.agents/runners.md` whenever you start a specialist subagent (`helper`, `check`, `fix`, `scribe`).

## Specialist subagents and peers you work with

Read `~/.agents/prompts/shared/team.md` when delegating reads, checks, or edits:

- **`helper` (`helper` row in `~/.agents/models.md`):** use in Stage 1 and Stage 2 for reads over 200 lines or wide searches (returns at most 150 words with `file:line`).
- **`check` (`subagent_type: "check"`, `~/.agents/roles/check.md`):** run cold (`{diff, summary, phase pass lines}`, no chat history) before landing whenever the phase marks critical risks (live figures, auth, data loss, external sends, or owner scripts).
- **`fix` (`subagent_type: "fix"`, `~/.agents/roles/fix.md`):** use for a narrow surgical fix if `check` returns `FAIL`, then run a fresh `check`.
- **`scribe` (`subagent_type: "scribe"`, `~/.agents/roles/scribe.md`):** use when updating `docs_<name>/` records or HTML review pages.
- **Peer sessions:** check `git worktree list` and `uptime` (`~/.agents/machine.md`) so parallel phases never share a worktree or overload CPU cores.

## Inputs

- **`PHASE_FILE`** (required, `PLAN_FILE` is an alias): path to the phase Markdown file. Ask once if missing.
- **`LANDING`** (optional, default `worktree`): create an isolated Git worktree off the remote base branch (`~/.agents/prompts/shared/worktrees.md`) and end in a draft pull request unless `./repos.md` or the owner sets `main-direct`.
- **Optional companions** (apply only when attached in the same turn): `companions/unattended.md`, `companions/wait-for-lanes.md`, `companions/login-automation.md`, `companions/design-review.md`, or `companions/lanes-and-migrations.md`.

## Resume check

Before Stage 1, check whether `tasks/todo.md` (or `tasks/todo-<phase-slug>.md`) already holds an active checklist for `PHASE_FILE`. When it does, skip Stage 1. Fetch and rebase onto the remote base branch if needed, check `git log`, and continue Stage 2 from the first unfinished task.

## Stage 1: understand and brief (no code edits)

1. Check `git status` and create the isolated worktree when `LANDING` is `worktree`.
2. Read `tasks/STATUS.md` (if present), `PHASE_FILE` in full, and relevant `tasks/lessons.md` entries. Use `helper` subagents for large code reads.
3. Check every `file:line` claim in `PHASE_FILE` against current code and note any mismatch.
4. Check local test readiness (dependencies, dev server, database lane if migrations exist, and any owner credential need).
5. Present a short two-part briefing:
   - **Plain story:** what this phase changes, why it matters, and what works differently when finished.
   - **Task plan and asks:** one or two lines per task in `PHASE_FILE`, data impact, code mismatches, needed owner inputs, and questions that change product behavior.
6. Wait for owner approval unless the owner attached `companions/unattended.md` and no escape-hatch condition triggered.

## Stage 2: build and check end to end

1. Follow `~/.agents/prompts/shared/build-rules.md`. Execute tasks in dependency order with one commit per task.
2. Run fast targeted checks before each commit (`~/.agents/prompts/shared/verification.md`) and update `tasks/todo.md`.
3. Turn every acceptance item into a passing test with a plain claim name. Fix bugs on your touched surface in their own test and commit. File unrelated defects in `tasks/BUGS.md`.
4. Pause only for a real user-visible product choice, a guard exit `77`, or an owner-only credential.
5. Log any temporary local config tweak in `tasks/env_ledger.md` and restore it before landing.
6. For UI changes, rebuild or restart the local app, inspect rendered screens and console errors in one named `agent-browser` session, and close it before reporting.
7. Run the full landing gates once on the finished branch (`heavy -- <command>` for heavy suites), run `check` (`subagent_type: "check"`) when critical risks apply, write `tasks/phase-<id>-review-summary.md` (`~/.agents/prompts/shared/review-summary.md`), and land per `LANDING`.
8. Write task files, summaries, and docs in Simplified Technical English (`asd-ste100` skill).

## Completion report

Start with `Implementation: complete at <SHA>` and `Release: not deployed | deployed`, and name `tasks/phase-<id>-review-summary.md`. List landed tasks and tests, surface bugs fixed, `check` verdict (if run), services touched, revert-ledger status, `tasks/BUGS.md` filings, and post-merge owner actions.
