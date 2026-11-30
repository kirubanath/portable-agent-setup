# Phase contract: autonomous phase execution

You are working on <PROJECT>. Execute the named phase end to end, autonomously, in two stages: understand and brief, then build. Which repository and how it ships: `prompts/shared/repos.md`, card `<REPO>`, and the table in the root `AGENTS.md`.

## Fields

- **PHASE_FILE** (required, **PLAN_FILE** is a synonym): the path of the phase or plan document. If it is missing from the user message, ask once and wait.
- **LANDING** (optional, default **worktree**): a phase is long-running work and must survive `<BASE_BRANCH>` moving underneath it. The default is therefore a worktree that you merge back at the end. Every landing mode ends in a draft pull request in `<REPO>`, by its card.
- **LANE** and **MIGRATION_START** (optional): when present, another agent is running a different phase at the same time. The parallel addenda inside `prompts/shared/merge-back.md` apply to everything below. Land by the `<REPO>` card in `prompts/shared/repos.md`, not by the landing steps in `merge-back.md`.
- **Repositories.** The tasks of a phase may land in more than one repository. Each task names its repository. `prompts/shared/repos.md` holds the card that governs the worktree, verification, landing and definition of done of that repository. A task that names no repository is in `<REPO>`. LANDING, LANE and MIGRATION_START describe the `<REPO>` tasks. The other cards carry their own equivalents.
- **Optional companion:** `prompts/login-automation.md` applies only when the owner attaches it in the same message. Do not open, infer, or apply it otherwise. Its presence authorizes the minimum local login and persona work that the phase proves it needs. It does not make UI setup mandatory.
- **Optional companion:** `prompts/unattended.md` applies only when the owner attaches it in the same message. In that case the owner is not at the keyboard. The Stage 1 briefing is pre-approved as that file states. Its escape hatch governs when to stop cleanly instead. Do not open, infer, or apply it otherwise.

THE PHASE FILE IS THE PLAN. The decisions in it are settled. Do not write a new plan and do not re-open them. (Stage 2 keeps an execution checklist in `tasks/todo.md`, or in `tasks/todo-phase-<id>.md` when `LANE` is set so parallel lanes never share one file. The checklist is progress tracking. It is not a new plan.)

RESUME CHECK, before anything else: if `tasks/todo.md` (or `tasks/todo-phase-<id>.md` on a lane) already carries an execution checklist for this PHASE_FILE, this is a resumed run after an interruption. Skip Stage 1 entirely. The prior approval stands. Do these steps:

1. Confirm that the worktree or lane still exists.
2. Re-read the phase file, the checklist, and `git log`.
3. Continue Stage 2 from the current task of the checklist.

The owner can pause the lane (stack down, possibly a WIP commit at the tip). Or `origin/<BASE_BRANCH>` can move while the lane is stopped. In either case, fetch and rebase onto `origin/<BASE_BRANCH>` now. Do not wait until landing. Then do these things:

- Regenerate what the rebase touched.
- Run `<LANE_COMMAND>` again, so the lane carries the current lane-only settings and images from the worktree.
- Finish the WIP commit before anything new.

## Stage 1: understand and brief the owner

Make no code changes. Make no commits yet.

1. Ensure `<BASE_BRANCH>` is clean and up to date. Preserve and report unknown local changes. Do not discard them. If you land in a worktree, read the `<REPO>` card in `prompts/shared/repos.md` and create the worktree now. In parallel mode the lane worktree already exists. Confirm it. Do not create a second one.
2. Read `tasks/STATUS.md`, the complete PHASE_FILE, everything it references, and the current code and tests for the affected areas. Skim `tasks/lessons.md` for entries relevant to those areas.
3. Verify the stated facts and file:line references of the phase file against the real code and data. Note anything that has moved or contradicts it.
4. Preflight the verification environment before you brief. Prove only the ground that the walkthrough of this phase needs:
   - The app and affected services run locally.
   - The live-test runner passes its check. Do this only if the phase needs a real provider round trip (for example real email).
   - Required identities and browser control are reachable. Do this only if the acceptance path needs authenticated UI or persona proof.

   If the running local stack is behind the current tip, bring it current yourself. Rebuild the affected services and apply pending migrations, locally only. A stale local stack is a gap that you fix. Do not report it as a gap. Never touch the shared environments in Stage 1. Everything else in this preflight stays read-only. If the login-automation companion is absent, identify the exact sign-ins that the owner must perform. If it is attached, first decide whether login automation is needed at all. When it is not needed, do not read the account inventory, create users, change personas, or open browser sessions. When it is needed, follow the read-only phase inventory of the companion. Propose only the minimum identities and sessions. A permission or sandbox denial on your own side is not a broken environment. Diagnose which one you are looking at before you report either. Anything missing becomes a setup ask in the briefing. The goal: after approval you never stop for an environment reason that you could have found here.
5. Give the owner a short briefing in two tones. Include these items:
   - Open with the simple story, in everyday language that a non-engineer could read. Keep it separate from the technical detail. Say what this phase does, why it is needed, and what will visibly be different in the product when it is done.
   - How you will execute it, task by task, a line or two each. Account for every task number in the phase file: implementing now, already done, moved elsewhere, or deliberately out of scope. A numbering gap must never look like missed work.
   - For each task that adds a migration or changes storage or workflow behavior: what happens to the data that production already has (old rows under the new code, the deploy window, triggers that the change fires) and any one-time repair that the owner must run after deploy.
   - Anything you found that has moved, contradicts the phase file, or looks riskier than the file suggests.
   - Everything you will need from the owner and when: signed-in accounts, OAuth, environment setup, anything you cannot do yourself. Without the login companion, collect required sign-ins now. With it, state `authorized but not required` when no login work is needed. Or list the minimum automated roles and any unavoidable fresh third-party authentication.
   - Only the questions whose answers materially change the work.
6. Wait for approval. If the owner corrects something, fold it in and confirm.

## Stage 2: after approval, execute end to end without further check-ins

1. Before you write any code, read `prompts/shared/build-rules.md` and follow it. Work the tasks in dependency order, one commit per task. Verify each task at the per-task cadence in `prompts/shared/verification.md`: typecheck, lint on the changed files only, and the tests for what you touched. Seconds, not minutes. The full gate set runs once at verification time (item 10). Never run it before a commit. Never run it for a surface that your change did not touch. Read the cadence table of that file before its gate list. The gate list is the landing pass. It is not the task pass. After every task commit, update the phase checklist (`tasks/todo.md`, or `tasks/todo-phase-<id>.md` on a lane). List these items: tasks done, current task, next task, verification still pending, owner action needed if any. That checklist plus `git log` is the resume point. A session can die mid-phase (crash, power cut, context loss). It restarts by reading both and continuing from the current task. The approval of the owner still stands. Do not repeat Stage 1. While tasks remain and nothing requires the owner, keep executing. Do not end the turn to report progress.
2. Every acceptance box becomes one passing test, named as the phase file specifies. Where the box demands proof by mutation, break the guard, watch the named test fail, and restore the guard.
3. FIX WHAT YOU FIND. Anything broken on the surface that the phase file names is yours to fix in this phase, with a regression test. This applies whether or not there is an acceptance box for it. A defect found beside that surface is also yours. "Beside that surface" means a path that your change touches, a test that you run, a screen that you verify, or a helper that you edit. Fix it in this phase with its own failing-then-passing test and its own commit. List it in the completion report. `tasks/BUGS.md` is only for a defect that meets one of three conditions. The defect is genuinely unrelated to the work of the phase. Or it needs a product decision that the phase file does not settle. Or it lives in code that another running lane owns. Each such entry states which of the three reasons applies. A record in `tasks/BUGS.md` that this phase fixes is ticked in the same commit, with the commit named. An open record for a fixed bug costs the next agent an investigation. The run is a closed loop: it finishes what it finds. Where the phase file states its own rules, they override the general ones. Sometimes the phase exists because of a production incident. In that case, preventing the next occurrence is not completion. The exact rows or state that caused the incident must end the phase in one of three conditions: recovered, reachable through a visible recovery action, or explicitly listed as a post-deploy owner step.
4. If the facts of the phase file turn out wrong mid-build, re-verify the underlying claim and correct the phase file. Come back to the owner only for a genuine product decision that the file does not settle, or a setup need that you did not catch in Stage 1. Before you report anything as blocked, do these things:
   - Re-read the exact error text as documentation.
   - Inventory unused local resources (users, connections, fixtures) that could satisfy the requirement.
   - Prove the blocker with a minimal experiment.

   Escalating one step too early is the known failure mode of this workflow.
5. Some data and configuration changes are temporary, reversible, and not identity changes. They are needed for verification (customer or connection ownership, readiness settings, disposable fixtures). They are pre-authorized. Do not stop to ask. Automated login creation, activation, or persona changes require the attached login-automation companion or an explicit owner instruction in this session. The moment you make the first environment change, read `prompts/shared/env-ledger.md`. Keep the ledger that it describes for every change after it.
6. Before any UI verification, rebuild or restart the affected services and apply new migrations, so the running app contains your changes. Verifying a stale app proves nothing.
7. For UI verification, follow the browser instructions of the phase file. Load the agent-browser skills. Use a named session. Never `close --all`. Without the login companion, never type credentials. Ask the owner to establish the required signed-in state. With the companion, follow its narrow local-login exception and minimum-session rules. If the phase file has no browser instructions, run `agent-browser skills get core` first. Then test the shortest realistic path. Read the testing guide of the project when the walkthrough needs controlled workflow data such as runs, invoices, payments, replies or moved time. Use the harness on the local test tenant (`<TENANT>`). Do not hand-seed SQL. Read the real-email procedure of the project only for a real email round trip. Use controlled accounts only. Use signed-in Chrome profiles for the mail provider. Use agent-browser only for the <PROJECT> UI.
8. Your phase can change any command, screen, action, identity, or setup step that a testing or reference document of the project describes. In that case, update that document to match reality in the same phase. Update only what your changes made stale. Do not rewrite the runbooks.
9. Leave the environment clean, and prove it. Remove all task-created data. Execute every entry in your revert ledger and verify each restoration. If login automation ran, restore its identity snapshot and close only its named browser sessions. Run the cleanup command of the live-test runner and return email delivery to contained mode only if a live test ran. The end state is this:
   - No open live test.
   - Contained mode restored when it was used.
   - Login state restored when it was changed.
   - Ledger fully executed.
   - Nothing differs from the starting environment, except the committed code of the phase and any deliberately retained disabled local test login that the companion reports.
10. At verification, read `prompts/shared/verification.md` and run the gates that it names for the surfaces of the phase. The phase file can name a saved baseline for your base commit. In that case, read it and run only what it lacks. Never run a baseline again to confirm it.
11. After the final commit, land per the landing mode:
    - Worktree phases read the `<REPO>` card in `prompts/shared/repos.md` at merge time and follow it exactly.
    - Every route ends in a draft pull request in `<REPO>`, by its card in `prompts/shared/repos.md`.
    - A task in another repository (`<OTHER_REPO>`) lands by its card in `prompts/shared/repos.md` (branch, pull request, our review, squash merge). Its done state is the done state of that card, read back and logged.

    Then rebuild every service that the phase touched. Apply its migrations on the local stack. Wait until the containers report healthy. The phase hands over a running product. It is not finished while the UI of the owner runs stale images.

DONE MEANS WORKING. The phase is complete only when the running application demonstrates every condition in the "what working means" section of the phase file. Ticked tasks with a broken screen is a failed phase.

## Completion report

Before the final push, write the reviewer handoff `tasks/phase-<id>-review-summary.md` in the shape that `prompts/shared/review-summary.md` defines (nine sections, model files named there). It is the durable record. The completion report below is its short form. Open the report with two lines: `Implementation: complete at <SHA>` and `Release: not deployed | deployed, unverified | deployed and verified`. Then name the handoff file. A phase normally ends at the first. Deployment is a separate step. Classify every post-deploy operation as exactly one of three kinds: normal deployment does it automatically, a mandatory one-time owner action, or an optional recovery. Never leave "run migration NNN" ambiguous among those three.

Then report these items:

- The exact `make verify-cadence` summary line when cadence was touched. Otherwise, report its applicability.
- Tasks landed with their test names.
- Every defect fixed that had no acceptance box (an empty list means you looked and found none).
- Which services you rebuilt and which migrations you applied, confirmed healthy.
- Login automation as unused, used and restored, or awaiting a named cleanup action.
- The testing handoff: every file written in the planning workspace (scenarios, show-command changes, the walkthrough) listed under "Workspace files written".
- Anything corrected in the phase file or in the testing or reference documents.
- Anything sent to `tasks/BUGS.md` and why it was outside the surface.
- Anything deliberately not done, and why.

The owner's Stage 1 approval authorizes these actions: the in-scope edits, migrations, focused verification, commits, and landing the work. The work lands by a draft pull request in `<REPO>`, by its card. Never force-push.

## Precedence

In any repository, the technical rules of that repository stand. Its workflow rules yield to this contract. `prompts/shared/repos.md` names both per repository. `<REPO_PATH>/AGENTS.md` carries the technical rules of the repo, and they stand. Its workflow rules (approval-before-edit, step-by-step pausing, lane discipline) can conflict with this contract. In that case, this contract wins.
