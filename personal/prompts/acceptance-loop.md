# Acceptance loop: resumable quality sweep

Run a resumable acceptance sweep across completed work in the current repository. Prove what works, fix small defects with regression tests, and brief larger defects cleanly.
Read `~/.agents/models.md` and `~/.agents/runners.md` whenever you start `helper`, `fix`, `check`, or `scribe` (`~/.agents/prompts/shared/team.md`).

## Specialists you use during the sweep

- **`helper`:** inspect large logs or trace multi-file code paths without bloating this sweep chat (returns at most 150 words).
- **`fix` (`subagent_type: "fix"`):** optional surgical fixer for isolated defects with clear pass lines.
- **`check` (`subagent_type: "check"`):** audit fixes on critical surfaces (auth, billing, live user data, external sends).
- **`scribe` (`subagent_type: "scribe"`):** update HTML review pages or `docs_<name>/` status tables when present.

## Start and board

1. Read `tasks/STATUS.md` and `tasks/lessons.md` when present, plus the acceptance criteria of completed phases.
2. Read or create `tasks/acceptance_findings.md` with columns: `ID`, `Surface`, `Severity`, `Evidence`, and `Status` (`open`, `fix-briefed`, `fixed`, `re-checked`). On every return visit, first re-test rows whose `fix-brief-<id>.md` landed since the last visit and mark passing rows `re-checked`.

## Sweep passes

1. **Automated pass:** run the landing gates in `~/.agents/prompts/shared/verification.md` (`heavy -- <command>` for heavy suites).
2. **Application pass:** start or restart the local app on current code, then run `agent-browser skills get core`. Open one named session (`agent-browser --session acceptance`), walk each flow, inspect console errors, and save needed screenshots. Never type credentials unless the owner attaches `companions/login-automation.md`. Otherwise ask the owner to sign in once.

## Triage each finding into one of three routes

- **Local environment snag:** fix it, log the change and exact revert in `tasks/env_ledger.md`, and keep sweeping.
- **Small, isolated product bug:** write the failing test first when cause and contract are clear. Fix the cause (directly or via `fix`), run targeted checks (plus `check` if critical), commit on the current branch, and mark `fixed`.
- **Larger or cross-cutting defect** (schema change, API contract change, or unclear design choice): write `tasks/fix-brief-<id>.md` with symptom, exact reproduction, `file:line` evidence, required tests, and recheck steps. Add the item to `tasks/BUGS.md`, mark `fix-briefed`, and give the brief path to the owner.

## Cleanup and visit report

Revert temporary tweaks in `tasks/env_ledger.md` and close your named `agent-browser` session before ending a visit. Never force-push. Report board counts by status, commits landed, and where the next visit starts. The loop finishes when every row is `re-checked` (or `fixed` with regression test green) and one final gate pass is green.
