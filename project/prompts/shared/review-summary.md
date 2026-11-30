# The reviewer handoff: `tasks/phase-<id>-review-summary.md`

Every phase ends with this file. You write it for a reviewer who did not watch the run and may not open the checkpoint. It is the durable record of what landed and of the proof. The completion report in chat has the same content in short form. Use plain language. Use no em dashes. Link to files. Do not paste logs.

## Required sections, in this order

1. **Header, two lines.** `Implementation: complete at <SHA>` (or the exact state if not) and `Release: not deployed | deployed, unverified | deployed and verified`.
2. **One paragraph in everyday language.** Say what the phase does and what is visibly different. Then give the exact product review range (`<base>..<head>`, commit and file counts). Add a sentence on how much of the file count is generated or vendored code. Then give the state of `<BASE_BRANCH>` (clean, matches origin, lanes removed).
3. **One mermaid diagram** of the pieces the phase touched: client, backend, storage, external. Mark stateless and async.
4. **Implementation by task.** Use a table. It has one row per task number in the phase file. It has no gaps. Each task is implemented, already done, moved, or out of scope. Each row gives the change in one line, the review entry point (file links), the landed commit(s), and the primary proof (named tests, scenarios).
5. **Defects fixed that had no acceptance box.** List every one, with its commit and its failing-then-passing proof. State an empty list as empty. An empty list means you looked. List here anything that went to `tasks/BUGS.md` instead. Give its allowed reason (unrelated, product decision, another lane's code).
6. **Verification receipts.** Use a table of every gate with its exact result line. Include test counts, migrations up/down/up with numbers, scenarios with the rerun rule applied, the browser walkthrough link, the local stack rebuilt and healthy, and any login automation used and restored. State limits as limits (what you did not run and why).
7. **Release boundary and post-deploy work.** State what the phase did not do (no production writes, no deploy). Classify every post-deploy operation as automatic on deploy, mandatory owner action, or optional recovery. Link the exact read-only queries from here. They are in the section of the phase file on production data.
8. **Audit and coordinator notes.** Give the per-item closure in the source inventory that the phase names. Give corrections to the phase file. Give anything that the coordinator must reconcile with sibling lanes.
9. **Workspace files written and reviewer entry points.** List every planning-workspace file that the phase wrote (uncommitted, for the owner). Give the order in which a reviewer should read the product changes.

Write the file before the final push. Update it with the landing SHA after the push. Name it in the completion report.

## Closure and producer handover

Close each issue or bundled constituent against its own acceptance evidence. Record the task, landed commit, proof and remaining obligation. A partial fix keeps the unresolved or deferred tail explicit. Do not close the bundle from its headline. Confirm landing ancestry before you claim implementation on `<BASE_BRANCH>`. Deployment, environment data operations and required readback are separate receipts. A row whose contract requires production verification stays pending until that proof exists.

Reconcile the applicable source inventory, phase checklist, BUGS and tracker with the same IDs and boundaries. Report missing rows. Recalculate counts from the actual inventory. Preserve deferred constituents inside an otherwise implemented bundle. External tracker publication or messages require explicit user or invoked-skill authorization. A handoff requirement alone does not grant it.

A producer hands work to a consumer. The handoff includes the actual endpoint and type names of the producer, request scope, statuses and errors, pagination, source and fixture ownership and revision. The early contract distinguishes the proposed interface from the landed implementation. Preserve existing public API compatibility, except for an explicitly scoped extension. A contract change updates the receipt and the consumer adapters together. Final readiness names the exact landed and pushed SHA, the required passing checks, the affected local service refresh, the fixture and proof entry points, and the cleanup or explicit non-blocking limits. Write the readiness marker after a successful landing and push. The consumer confirms that the SHA is on freshly checked `<BASE_BRANCH>`. A marker or sample response cannot replace missing acceptance or real integration proof.
