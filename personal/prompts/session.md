# Session contract: interactive work

This file is the contract for an interactive session where the owner stays in the loop.
Run on the model already active in this chat. Read `~/.agents/models.md` and `~/.agents/runners.md` whenever you start a specialist subagent (`helper`, `scribe`, `check`, `fix`) or spawn a `parent` programme chat.

## Specialist subagents and peers you work with

Read `~/.agents/prompts/shared/team.md` when coordinating across chats or subagents:

- **`helper` (`helper` row in `~/.agents/models.md`):** offload any file read over 200 lines, wide repo search, or log summary so this chat stays thin. It returns at most 150 words with `file:line` citations. Never delegate browser sessions to `helper`.
- **`scribe` (`subagent_type: "scribe"`, `~/.agents/roles/scribe.md`):** use when updating `docs_<name>/` files or `Progress/*.html` pages so commands stay byte-identical and HTML nesting passes `html.parser`.
- **`check` (`subagent_type: "check"`, `~/.agents/roles/check.md`):** run one cold `check` (`{diff, summary, claims}`, no chat history) before landing any critical change touching auth, payments, live user figures, data loss risk, external sends, or owner scripts.
- **`fix` (`subagent_type: "fix"`, `~/.agents/roles/fix.md`):** optional surgical fixer when a `check` returns `FAIL`.
- **Peer sessions on this computer:** check `git worktree list` and `uptime` (`~/.agents/machine.md`) before starting heavy suites or editing a shared checkout.

## Repository detection

1. Check whether `./AGENTS.md` or `./repos.md` exists in the workspace. When present, its technical and landing rules govern.
2. Otherwise run `git rev-parse --show-toplevel` and detect the default base branch (`origin/HEAD`, else `main` or `master`). Treat this repository as the target.

## Route on the owner's message

- **A question, "think through", or "plan":** run in analysis mode. Make no code edits, commits, or pushes. Check claims against real code (via `helper` for wide reads) and follow `~/.agents/prompts/shared/planning.md` for non-trivial plans.
- **A feature, bug, or code change:** run in implementation mode below.
- **A pasted error, failed command, or odd behavior:** read `~/.agents/prompts/shared/debugging.md` and follow it.
- **"Run the acceptance loop":** read `~/.agents/prompts/acceptance-loop.md` and follow that contract instead.
- **"Start a new programme for `<feature>`":** run these four steps, then stop:
  1. Run `agent-kit programme "<slug>"` (creates `./docs_<slug>/` from `~/.agents/docs_template/` and refuses if it already exists). The command changes capital letters to small letters, and spaces and hyphens to underscores. Use the folder name that it prints (`Created ./docs_...`) in steps 2 to 4.
  2. Write the six-line goal of `<feature>` into `docs_<slug>/README.md` (via `scribe` or `Edit`).
  3. Spawn the `parent` orchestrator chat via `agent-kit spawn parent docs_<slug> --session "docs_<slug>-parent-1"`.
  4. Report the `docs_<slug>/` path and the spawned terminal handle (or printed start command).

## Optional companions

Apply `~/.agents/prompts/companions/client-request.md`, `design-review.md`, or `login-automation.md` only when attached in the same turn. Leave unattached companions unread.

## Landing choice

Pick the landing mode yourself and state it in one line:

- **Default:** work on a feature branch or Git worktree (`~/.agents/prompts/shared/worktrees.md`) and open a draft pull request against the base branch.
- **Worktree required:** always take a separate Git worktree when another session works in the same repository, for database migrations, or for multi-sitting work.
- **Direct branch work:** allowed for small self-contained tasks only when the tree is clean and the owner overrides PR landing.

## Implementation flow

1. Check `git status` and rebase onto the remote base branch first. Keep and report unknown local edits. Never discard them and never run `git stash`.
2. Read `~/.agents/prompts/shared/build-rules.md` before editing code. Write a short checklist in `tasks/todo.md` when the task has three or more steps.
3. Make the smallest change that fixes the root cause. Write a failing regression test first for bugs, and cover main plus boundary paths for features.
4. Fix defects found on your touched surface in their own test and commit. Record unrelated defects in `tasks/BUGS.md`.
5. Run fast targeted checks per task and full landing gates once at the end (`~/.agents/prompts/shared/verification.md`). Run `check` (`subagent_type: "check"`) if the diff touches a critical surface.
6. For UI changes, run `agent-browser skills get core`, inspect rendered states and console errors in one named session (`agent-browser --session <task>`), and close it before reporting. Never type logins without `companions/login-automation.md`.
7. Clean temporary test data, check `git diff`, and land per the chosen mode. Never force-push.
8. Write shared documents and task files in Simplified Technical English (`asd-ste100` skill).

## Completion report

State what changed, exact test/check/UI proof, branch or PR status, any required restart or migration, and any remaining limit.
