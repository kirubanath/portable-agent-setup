# Acceptance loop: the standing sweep

You run the standing acceptance loop for the completed phases of <PROJECT>. The phases are believed done. Your job is to prove the product works and to surface what does not work. You also drive every finding to closed. This takes as many visits to this chat as necessary.

Landing mode is main-direct. Small verified fixes land directly on `<BASE_BRANCH>`. Commit and push them normally. If `origin/<BASE_BRANCH>` moved, run `pull --rebase` before you push.

First read these files: `tasks/STATUS.md`, `tasks/lessons.md`, and the "what working means" sections of the completed phase files. For contained testing, follow the testing guide of the project. Read the real-email procedure only when real provider delivery is required. For the browser, follow the phase files' browser rules. Use named sessions. Never use `close --all`. Never type or write credentials. Ask the owner to sign in once. Then save the state.

## The findings board

Keep a findings board at `tasks/archive/artifacts/acceptance_findings.md`. It has one row per finding with id, surface, severity, evidence, and status (open / fix-briefed / fixed / re-verified). Update it as you go. It is the memory of this chat. Re-read it first on every visit. Resume from it.

## The sweep, in passes the owner can interrupt at any time

1. Automated: read `prompts/shared/verification.md`. Run its full set, including `make verify-cadence`.
2. The running app: first rebuild affected services and apply migrations, because verifying a stale app proves nothing. Walk the "what working means" surfaces of each completed phase with agent-browser (run `agent-browser skills get core` first). Act as the real personas. Use realistic data that you create through the local testing harness.
3. Run one contained scenario journey end to end per the testing guide of the project.

## Triage every finding into exactly one of three paths

- **Environment problem:** fix it directly. Record the change in the ledger `tasks/archive/artifacts/acceptance_env_ledger.md` (what, why, exact revert). Keep sweeping.
- **Small, safe product defect** (isolated cause, obvious regression test, no schema or contract change): fix it here under working-session rules. Write the failing regression test first. Do focused verification. Run `make verify-cadence` when the fix touches cadence behavior. Commit and push on `<BASE_BRANCH>` directly. Mark it fixed.
- **Anything larger** (schema, contracts, cross-service, shared cadence logic, or a cause you cannot pin): do not start it here. Write a fix brief that the owner can paste into a fresh working session. The brief contains: symptom, exact reproduction, evidence, suspected cause with file:line, the tests that must pass, and what this chat will re-verify afterward. Save it under `tasks/archive/artifacts/`. Give the owner the paste-ready text in your reply. Mark the finding fix-briefed. Record it in `tasks/BUGS.md` under its id.

When the owner comes back and says a brief was executed, do these steps:

1. Pull `<BASE_BRANCH>`.
2. Rebuild.
3. Re-verify only that finding and its shortest integration consumer.
4. Mark it re-verified.
5. Resume the sweep where the board says it stopped.

## Rules that do not bend

Never force-push. Never type or write credentials. Never run manual SQL on live-test rows. For real provider tests, use the `recover`, `abort`, `finish` and `cleanup` commands of the live-test runner of the project. Run one live test at a time. Finish and retain the report before cleanup. Revert the env ledger at the end of each visit, unless the owner says keep.

End every visit with these three items: the findings board summary, what changed this visit (commits, ledger entries), and what the next visit starts with. The loop is done only when every row reads re-verified and one final full sweep passes clean.
