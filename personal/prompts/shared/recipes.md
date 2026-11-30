# Worker recipes and dispatch

Use this guide when a `lead` splits a phase into worker tasks and starts code workers via `~/.agents/models.md` and `~/.agents/runners.md`.

## One recipe per part

Write each worker brief to `tasks/recipes/<phase>-<part>.md` before starting the worker. Keep one part small enough for one sitting and one commit.

Every recipe contains these six blocks:

1. **Goal:** two plain sentences stating what changes and why.
2. **Owned files:** exact paths the worker may read and exact paths the worker may edit or create. Touch nothing outside this list.
3. **Prior rulings:** numbered decisions and constraints from `docs_<name>/README.md` or the phase file that bind this part.
4. **Implementation notes:** key signatures, invariants, and existing helpers to reuse (`file:line`).
5. **Required tests and literal pass lines:** exact test names to add and exact commands that must exit `0`.
6. **Hard stops:** stop and report instead of guessing if an edit spills outside owned files or breaks a prior ruling. Also stop on guard exit `77` or a user-visible product choice.

## Worker rules

Include these rules by reference in every worker dispatch:

- Make the smallest change that satisfies the pass lines. Refactor nothing outside owned files.
- Write a failing test before fixing a bug. Give every new test a plain behavioral claim name.
- Run only targeted checks for your owned files (`~/.agents/prompts/shared/verification.md`), not full repository suites.
- Never run `git push`, `git stash`, or destructive Git commands. Never read or print `.env` files or secrets.
- Commit your finished part on the phase worktree branch and report: commit SHA, files touched, exact test output, and any hard stop or surprise.

## Parallel safety

- Start two or three workers in parallel only when their **Owned files** lists do not overlap. Give each parallel worker its own worktree.
- Never let two workers edit the same worktree at the same time.
