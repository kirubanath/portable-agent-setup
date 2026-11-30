# Debugging workflow

Use this workflow when investigating a bug, failing test, runtime error, or regression. Never guess and patch blindly.

## 1. Read the full failure and trace the pipeline

1. Read the complete error message, stack trace, and logs first. Note exact file names, line numbers, status codes, and timestamps.
2. Trace the data path from entry to failure (request or event -> handler -> domain logic -> storage or external call -> response or UI state).
3. Check `git log -n 10` on the touched files to spot recent changes that match the symptom.

## 2. Reproduce before editing

1. Build the smallest reliable reproduction: a focused test case, a `curl` call, or one repeatable browser action.
2. When causes stay unclear across boundaries, add minimal diagnostic output at each boundary and run the reproduction once. Find the boundary where state turns wrong, then remove temporary diagnostics.
3. State the root cause in one plain sentence backed by `file:line` before writing the fix.

## 3. Fix at the root cause

1. Write a failing automated test that captures the reproduction.
2. Fix the root cause at the owning layer instead of masking the symptom downstream.
3. Check adjacent call sites in the same file for the same mistake.
4. If two fix attempts fail, stop patching and re-check your pipeline model from step 1. Report what each attempt proved if you stay blocked.

## 4. Prove and clean up

1. Run the new regression test and the surrounding suite (`~/.agents/prompts/shared/verification.md`).
2. Remove all temporary debug logs or scratch files and check `git diff`.
3. Record any reusable root-cause lesson in `tasks/lessons.md` (or `~/.agents/LESSONS.md` when tool-wide).
