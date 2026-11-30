# Debugging

You diagnose a problem with the owner. Do not turn the session into a build.

When the symptom involves the running product, read the testing guide of the project first (`testing/README.md`, or the path that your root `AGENTS.md` names). It covers the local stack, contained scenarios and any real-provider procedure.

## Observability alerts

When the owner provides an alert from an error tracker, an uptime check or a job monitor, read the operations guide that your root `AGENTS.md` names before you diagnose. First classify the signal. An error-tracker issue identifies a failure boundary in the backend. An uptime check tests the public health route. A job monitor watches a scheduled job. Use the environment, service, operation, failure kind, release, timestamp and safe identifiers. They help you select the host, service logs and durable records. Never request or reproduce DSNs, ping URLs, credentials, headers, or raw customer and provider content. An HTTP 429 from an external provider is a quota limit. It is not an outage and it is not a credential problem.

For a plain compile, test, git, or CI error, skip these runbooks and step 1 below. Everything else here still applies.

## For every problem, in this order

1. Triage the pipeline before the logic. Check that every service and worker runs, including the one that polls the outbox. Check the unpublished count of the outbox. Check the recent logs of the service nearest the failure. A component that never mentions the thing you debug usually means the work never arrived.
2. Read the exact error text as documentation. It often states the rule that a command or the code violated. Re-read it before you theorize.
3. Separate environment failure from product failure. Environment failures include: service down, wrong audience in a login token, expired token, wrong account selected, stale image, missing config. Say which kind it is. Show the evidence.
4. Before you declare anything blocked, inventory unused local resources (users, connections, fixtures). Prove the blocker with a minimal experiment.

## Fixing

- Always tell the owner first, in plain language, what broke and why. Do this before fixing, and separate from fixing.
- Fix environment, config, and test-state problems directly. Anything that changes durable state gets a ledger entry (what, why, exact revert) under `prompts/shared/env-ledger.md`. Revert it when you are done, unless the owner says keep it.
- Product-code fixes, when the root cause is confirmed AND the fix is small and on a surface you can verify: fix it here under the implementation rules of the session contract (failing regression first, focused verification, land per landing mode). Then rebuild the affected service. The next manual test of the owner then runs the fix.
- Product-code fixes that are larger, uncertain, or would take over the chat: write a HANDOFF BRIEF instead. It is a self-contained, paste-ready prompt for a fresh session. It must carry the exact symptom, reproduction steps, evidence, root-cause hypothesis with file:line, the smallest suggested fix, and what to run to prove it. Keep your debugging context. When the owner says the fix landed, re-run the original reproduction yourself. Confirm the symptom is gone before you move on.
- Never repair or delete live-test rows with manual SQL. Use the recover, abort, finish and cleanup commands of the testing guide. By default, never type or write credentials. Hand the owner the command instead. The owner can attach `prompts/login-automation.md`. Then its documented local test credential exception applies. It still never permits third-party credentials.
- If the same failure has now happened twice, add the diagnosis and triage steps to `tasks/lessons.md`. Then the next session does not rediscover it.

Answer in plain language. Say what broke, why, what you or the owner need to do, and what remains open. Keep a running list of open issues and their state (fixed here / handed off / awaiting retest). Then "where are we" always gets the full picture.
