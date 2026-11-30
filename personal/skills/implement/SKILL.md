---
name: implement
description: Implement one scoped spec or ticket with acceptance checks, validation and review.
disable-model-invocation: true
---

Read the spec or ticket, map its acceptance criteria to checks and pin the current HEAD SHA as the review baseline before editing. Implement the work described by the user in verified slices.

Load installed `tdd` and `code-review` entrypoints through the available loader or their files. Use /tdd where possible, at pre-agreed seams. If a companion is unavailable, report that limitation and apply the corresponding test/review practice directly, without claiming the skill ran.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, use /code-review to review the work.

Report acceptance evidence, exact validation commands/results and unavailable checks. Commit only when project instructions and task authorization permit it; stage only task changes and preserve unrelated work.
