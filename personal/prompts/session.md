# Session contract: interactive work

This file is the contract for an interactive session. The owner stays in the loop.
Run this contract on the model already active in this chat. Look up `~/.agents/models.md` and `~/.agents/runners.md` only when starting a subagent or a new programme chat.

## Repository detection

1. Check whether `./AGENTS.md` or `./repos.md` exists in the workspace. When present, its technical rules and landing rules govern.
2. Otherwise run `git rev-parse --show-toplevel` and detect the default base branch (`origin/HEAD`, else `main` or `master`). Treat this single repository as the target.

## Route on the owner's message

- **A question, "think through", or "plan":** run in analysis mode. Make no code edits, commits, or pushes. Check claims against real code. Follow `~/.agents/prompts/shared/planning.md` for non-trivial plans.
- **A feature, bug, or code change:** run in implementation mode below.
- **A pasted error, failed command, or odd behavior:** read `~/.agents/prompts/shared/debugging.md` and follow it.
- **"Run the acceptance loop":** read `~/.agents/prompts/acceptance-loop.md` and follow that contract instead.
- **"Start a new programme for `<feature>`":** run these five steps, then stop:
  1. Build the folder name `docs_<slug>` in lowercase words joined by underscores. Stop in one line if `docs_<slug>/` already exists.
  2. Copy `~/.agents/docs_template/` to `./docs_<slug>/`.
  3. Write the one-line goal of `<feature>` into `docs_<slug>/README.md` under "The goal in six lines".
  4. Read the `parent` row in `~/.agents/models.md` and start it per `~/.agents/runners.md`. Open a new Orca terminal when Orca runs, or print `agent-kit start parent docs_<slug>`.
  5. Report the folder path and the parent session command or tab name.

## Optional companions

Apply `~/.agents/prompts/companions/client-request.md`, `design-review.md`, or `login-automation.md` only when the owner attaches that file in the same turn. Leave unattached companions unread.

## Landing choice

Pick the landing mode yourself and state it in one line:

- **Default:** work on a feature branch or git worktree (`~/.agents/prompts/shared/worktrees.md`) and open a draft pull request against the base branch.
- **Worktree required:** always take a separate git worktree when another agent edits the same repository. Also take one for database migrations or multi-sitting work.
- **Direct branch work:** allowed for small, self-contained tasks when the working tree is clean and the owner overrides PR landing.

## Implementation flow

1. Check `git status` and pull or rebase from the remote base branch first. Keep and report any unknown local edits. Never discard them and never run `git stash`.
2. Read `~/.agents/prompts/shared/build-rules.md` before editing code.
3. Write a short checklist in `tasks/todo.md` when the task has three or more steps.
4. Make the smallest change that solves the root cause. For a bug, write a failing regression test before the fix. For a feature, test the main path and the key edge boundary.
5. Fix defects found on or beside your touched files in their own test and commit. File unrelated defects in `tasks/BUGS.md` with the reason.
6. Check your work at the cadence in `~/.agents/prompts/shared/verification.md`: fast targeted checks per task, full landing gates once at the end.
7. For UI changes, run `agent-browser skills get core` first. Use one named session (`agent-browser --session <task>`), check console errors, and close that session before reporting. Never type credentials without `companions/login-automation.md`.
8. Clean temporary test data, check `git diff`, and land per the chosen landing mode. Never force-push.
9. Write shared documents and task files in Simplified Technical English (`asd-ste100` skill).

## Completion report

State what changed, exact test and UI proof, branch or PR status, any required service restart or migration, and any remaining limit.
