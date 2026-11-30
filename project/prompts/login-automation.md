# Optional companion: automated local login and persona verification

The mailbox and delivery examples come from one product. Replace them with the risky actions of your product.

This document is not an entry prompt. It applies only when the owner attaches it in the same message as `prompts/phase.md` or `prompts/session.md`. Its attachment is explicit permission to automate the minimum local <PROJECT> login and persona work that the host task actually requires.

Authorization is available. It is not mandatory. First prove that the task needs authenticated UI or persona evidence. If it does not, do none of these things: read the identity values, run the identity helper, create a browser session, or touch a third-party sign-in. For a phase, report `Login automation: authorized but not required` in the Stage 1 briefing. For a session run, report it at completion. Continue through the ordinary host contract.

## Authority and boundaries

This companion authorizes these actions, against the local <PROJECT> stack only:

- reading the approved identity addresses from `<TEST_ENV_FILE>` without printing or copying them into chat
- creating or reactivating those identities as local logins of the test tenant (`<TENANT>`)
- temporarily assigning a role (`<ROLE>`) to an approved identity
- temporarily linking an approved identity to an approved manager identity
- entering the documented local test password (`<TEST_CREDENTIAL>`) only at the local <PROJECT> application
- opening the minimum isolated browser sessions needed by the acceptance path
- using an already signed-in approved third-party session when the task explicitly requires OAuth or mailbox observation
- restoring every local identity change and closing only the browser sessions created for the task
- signing in to the local <PROJECT> application with the permanent local fixture logins that the local test data import creates on a test-mode local tenant. These need no snapshot and no restore

It does not authorize shared-environment or production identity changes. It does not authorize production database writes. It does not authorize real customer ownership changes, workflow activation, delivery-mode changes, mailbox deletion, mailbox sync changes, or the sending of real email. Those actions require their normal task, live-test, email-round-trip, ops, or release authority.

Never enter, reveal, store, or copy a third-party password, one-time code, recovery value, token, cookie, browser profile, or production credential. If an approved third-party account is not already signed in, fresh authentication is the one remaining owner action. Ask for it during Phase Stage 1. In an interactive session, ask for it at the point where the session reaches that external step.

## Canonical identities

The complete account source is `<TEST_ENV_FILE>`. The owner does not need to name it again. Read only the keys that the proven acceptance path needs:

- `PRIMARY_USER`: the primary mutable identity and the only default sender identity
- `MANAGER_USER`: the preferred second identity when simultaneous sessions are required
- `SHARED_USER`: the next preferred second identity and the only default shared-mailbox identity
- `EXTERNAL_USER`: the final second-identity fallback for local persona UI checks and the controlled recipient for real round trips
- `EXTERNAL_USER_ID`: not an identity. Never use it for login automation

Do not infer approval for any address outside those four identity keys. Do not use a personal account merely because it is visible in an account chooser.

Take a test-mode local tenant that the local test data import created. On it, the fixture logins are the personas. They need none of the preparation below. The `<TEST_ENV_FILE>` identities are for the mailbox-backed work of the shared dev tenant.

## Decide and brief before mutation

1. Derive the authenticated surfaces and personas from the evidence requirements of the host task.
2. If none are required, stop the workflow of this companion without reading identity values.
3. If one persona at a time is enough, plan to reuse `PRIMARY_USER` sequentially.
4. If two personas must participate in one acceptance flow, use `PRIMARY_USER` plus the first configured identity in this order: `MANAGER_USER`, `SHARED_USER`, `EXTERNAL_USER`. Keep one browser session per agent under current AGENTS. Capture each role sequentially. Preserve the shared workflow state. If genuinely simultaneous actors are indispensable, use an owner-signed-in actor or an explicitly scoped second owning agent within the machine-wide limit. The companion alone does not authorize another browser for this agent.
5. If the task needs more simultaneous identities than are configured, ask for only the missing identity.
6. Run the read-only local-stack check and identity inspection of the helper before preparation.
7. If a third-party sign-in is required, inspect only whether the intended approved account is already available in the authorized Chrome session. Do not start a fresh password or recovery flow.

The host contract controls when preparation may start:

- With `prompts/phase.md`, Stage 1 remains read-only. Do not prepare or mutate an identity before the owner approves Stage 1.
- With `prompts/session.md`, first route the request of the user. The companion does not turn analysis into implementation. For analysis, use it only when the answer requires authenticated UI evidence. For implementation or debugging, no additional setup approval is required. Prepare just in time before the first authenticated reproduction or verification.
- The debugging rule still applies: explain what broke before you fix it. Identity preparation that you need to reproduce the symptom is diagnostic setup. It is not the fix.

For a phase, include one of these shapes in the Stage 1 briefing. For a session run, use the same fields in a concise progress update when preparation is required. If preparation is not required, report that fact at completion.

```text
Login automation: authorized but not required.
Identity or persona changes: none.
Browser sessions: none.
Owner login action: none.
```

```text
Login automation: authorized and required.
Personas: <ROLE>, <ROLE>, <ROLE>.
Identity plan: primary sequentially covers two roles, secondary covers the third.
Browser plan: two identities sequentially, one owned session at a time.
Third-party sign-in: not required.
Owner login action after approval: none.
```

## Prepare only what is needed

Use the local-only helper at `scripts/phase-login` from the workspace root. If the shell is elsewhere, use the absolute path of the helper. Do not rely on `cd`. Give each task a stable helper session name. Use lowercase letters, numbers, dots, underscores, or hyphens.

```bash
scripts/phase-login keys
scripts/phase-login check
scripts/phase-login inspect
scripts/phase-login begin <session>
scripts/phase-login prepare <session> <identity-key> <persona> [manager-key]
scripts/phase-login status <session>
scripts/phase-login restore <session>
```

Examples:

```bash
# One account used sequentially. Close its browser session before each change.
scripts/phase-login prepare p26 PRIMARY_USER <ROLE>
scripts/phase-login prepare p26 PRIMARY_USER <ROLE>

# Two simultaneous roles. Prepare the manager first so the link is valid.
scripts/phase-login prepare p26 MANAGER_USER <ROLE>
scripts/phase-login prepare p26 PRIMARY_USER <ROLE> MANAGER_USER
```

The helper snapshots an identity only on its first preparation in the session. Later persona rotations retain that original snapshot. It changes only the local user status, generic role, persona, and optional reporting line. It never changes customers, mailboxes, workflows, mailbox sync, delivery mode, or live-test state.

## Browser and persona protocol

1. Before the first local <PROJECT> browser action, run `agent-browser skills get core`.
2. Use one owned named Agent Browser session at a time, such as `<task>-primary`. Close it before you open `<task>-secondary` for another identity. Preserve the application state that multi-persona acceptance needs. Current AGENTS also limits sessions across the machine.
3. A persona is captured at sign-in. After every persona change, close only the task session of that identity. Create a fresh login. Never trust a token issued under its previous persona.
4. Enter the documented local password only at the local <PROJECT> login origin. Verify the origin before you enter it.
5. After login, verify the tenant, the visible persona behavior, and one denied boundary. A database profile row or visible menu alone is not acceptance evidence.
6. When one identity rotates sequentially through roles, never leave two sessions for that identity open across a rotation.
7. Use two identities only when the workflow truly requires distinct actors. Do not prepare every configured identity by default.

## Third-party sign-in and real email

The companion does not make a real-email scenario mandatory. Read the real-email procedure of the project only when the task explicitly requires a real provider round trip.

For OAuth or mailbox observation:

1. Use Chrome with the existing signed-in session. Do not use a fresh Agent Browser profile.
2. Before every consent, inbox observation, or reply, confirm that the visible address matches the intended approved `<TEST_ENV_FILE>` identity.
3. Use `PRIMARY_USER` for ordinary sender OAuth. Use `SHARED_USER` only when the task requires the shared mailbox. Recipient-only mailbox observation does not require <PROJECT> OAuth.
4. If the approved account is absent, or the provider asks for a password, one-time code, recovery, or reauthentication, stop that external step and ask the owner. Continue any independent work.
5. Never enable delivery or send email merely because this companion is attached. The host task and the controlled-email runbook must both require it.

## Cleanup and proof

Cleanup is required only when this companion changed something:

1. First finish and clean any controlled live test. Use the cleanup command of the live-test runner. Restore contained mode only if the task actually ran a live test.
2. Close only the named browser sessions created under this companion.
3. Run `scripts/phase-login restore <session>`.
4. Run `scripts/phase-login status <session>`. Confirm that every existing identity matches its snapshot. Leave an identity that was created solely for the task disabled, with no persona profile. Do not delete it. This preserves any audit references.
5. Complete the ordinary environment ledger. Report any restoration that did not succeed.

The completion report states one of three things. This companion was unused, or it was used and fully restored, or it still requires an explicit cleanup action. Never call the phase or session run complete while an automated persona or active test login remains unintentionally changed.
