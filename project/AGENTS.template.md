# Project agent rules: <REPO>

Personal working style, global prompts (`~/.agents/prompts/`), model selection (`~/.agents/models.md`), and machine limits (`~/.agents/machine.md`) already apply globally. This file captures only what is specific to `<REPO>`.

## Repository and landing

- **Base branch:** `origin/<BASE_BRANCH>`.
- **Branching:** work on a feature branch or isolated Git worktree (`~/.agents/prompts/shared/worktrees.md`). Never push directly to `<BASE_BRANCH>` and never force-push.
- **Landing:** push your branch and open a draft pull request after all landing gates below exit `0`.
- **Multi-repo note:** if this workspace later holds multiple Git repositories, add `./repos.md` in the root.

## Project commands (edit for this stack)

- **Install:** `<INSTALL_CMD>`
- **Dev server:** `<DEV_CMD>`
- **Typecheck:** `<TYPECHECK_CMD>`
- **Lint:** `<LINT_CMD>`
- **Targeted test:** `<TEST_SINGLE_CMD>`
- **Full landing gate:** `heavy -- <FULL_GATE_CMD>`

## Local tracking files

- `tasks/STATUS.md`: active work board and links to any `docs_<name>/` programme folders.
- `tasks/BUGS.md`: out-of-scope defects spotted during work (record here instead of detouring).
- `tasks/lessons.md`: repository-specific lessons from past bugs or reviews.
- `docs_<name>/`: multi-phase programme memory created with `agent-kit programme <name>`.

## Browser and local environment rules

- Use `agent-browser` in a single named session (`agent-browser --session <task>`) for UI checks, inspect console errors, and close the session before reporting.
- Never enter credentials unless the owner explicitly attaches `~/.agents/prompts/companions/login-automation.md`.
- Record any temporary local config or seed tweak in `tasks/env_ledger.md` and revert it before landing.
