# Reviewer handoff: `tasks/phase-<id>-review-summary.md`

Write this file at the end of every phase (`phase.md` or `lead.md`) for a reviewer who did not watch the run.
Keep the tone factual and plain. Link to files instead of pasting long logs.
For a small phase, keep all nine headings and write `not applicable` under a heading that has no content.

## Nine ordered sections

1. **Two-line header:** `Implementation: complete at <SHA>` (or exact partial state) and `Release: not deployed | deployed, unchecked | deployed and checked`.
2. **Plain summary paragraph:** state what changed, what works differently now, and the commit and file range (`<base>..<head>`). Note generated or vendored file counts, and state whether `<BASE_BRANCH>` and worktrees are clean.
3. **Mermaid diagram:** show the touched client, backend, storage, and external layers (`stateless`, `stateful`, `sync`, `async`).
4. **Task-by-task table:** one row per task ID in the phase file with zero gaps (`implemented`, `already done`, `moved`, or `out of scope`), touched file links, commit SHA, and primary test proof.
5. **Surface defects and `tasks/BUGS.md` filings:** list extra surface bugs fixed with commit and test proof. Also list out-of-scope items filed in `tasks/BUGS.md` with reason, or write `none`.
6. **Gate and proof receipts:** table of every check command, exit code, test counts, migration checks, browser capture path, and restored `tasks/env_ledger.md` entries.
7. **Release boundary and post-deploy steps:** state that no production write or deploy ran during the phase, and classify post-merge actions (`automatic on deploy`, `mandatory owner step`, or `optional recovery`).
8. **Coordinator and cross-phase notes:** reconcile phase checklists, note any phase-file mismatch found in code, and state exact API or schema contracts handed to downstream phases.
9. **Reviewer reading order:** list any uncommitted workspace artifacts written for the owner and the recommended file order for reading the code diff.

Write this file before pushing the branch, update `<SHA>` if rebase changes the tip, and name the file path in your completion report.
