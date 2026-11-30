# Build rules

Read this before you write any code. The design and its reasoning are in the design document that the phase file names. The status board and phase index are in `tasks/STATUS.md`. The workspace root `AGENTS.md` is the single source for the repository rules and git addressing. Do not relearn them here.

## The rules

- Work tasks in dependency order. Make one commit per task. Use the conventional format (`feat:`, `fix:`, `test:`) that the repository's `AGENTS.md` sets.
- Every product acceptance checkbox becomes one test. Name each test as a plain claim. Verify as `prompts/shared/verification.md` directs. Run focused tests while you build. Run the full gates once before landing. Do not invent synthetic tests for Git or checklist claims. Sometimes the evidence of a task is a real command (migration replay, generation, UI walkthrough). Then run that command. Add a focused regression test for every product defect before you fix it.
- For any task flagged as a silent failure, write the regression test **first**. Watch it fail before you change anything. If it passes before your fix, the test is wrong.
- Stay inside the surface that your contract assigns. Fix what you find on it and beside it. A defect is yours in each of these cases. It is on a path your change touches. It is in a test you run. It is on a screen you verify. It is in a helper you edit. Give it its own test and its own commit. Use `tasks/BUGS.md` only in three cases. The defect is genuinely unrelated to your work. Or it needs a product decision that your contract does not settle. Or it is in code that another running lane owns. Say which case applies. Never leave a found defect filed and unfixed when you could have fixed it.
- If a design decision seems ambiguous, stop and ask. The design document settled most edge cases. If you feel that something is open, you usually have not found the section.
- A scenario script asserts only after it waits for the event it depends on. It waits through the wait helpers of the test library. It never asserts after a fixed pause or a poll that happens to be slow. A script that reads before its event lands fails outright at fast test intervals. When a speed-up makes a test fail, suspect the order of the test first.
- A guide or prompt names a command only after the command exists on `<BASE_BRANCH>`. A phase that adds a make target, a script or a flag adds the guide line in the same commit. It never adds the line before.
- A change to observable behavior follows the testing handoff contract of the project. The contract requires named deterministic fakes, scenarios, inspectable state and a walkthrough. Contained verification requires no provider key. Explicit real-provider acceptance has its own procedure.

**Verify against code, not markdown.** The markdown in a product repository can be wrong about live behavior. Every `file:line` in the task files was checked when written, but code moves. Check each against real code. If it moved, re-verify the underlying claim and correct the task file.

**The product owner does not read code.** The owner has only two ways to judge this work. One is the verification command passing. The other is clicking through the UI. For this reason, test names must read as plain English claims. For this reason, the walkthrough duties in your session contract are not optional.

## Repository traps: fill in for <PROJECT>

List here the traps that caused real failures in `<REPO>`. One line each: the trap, and the command or rule that prevents it. Keep only traps that happened. Examples of the kind of line:

- **Run tools from the module, not the repository root.** <state which directory holds the build files>.
- **Treat generated code as part of the change.** <state the generate command, the check command, and what CI runs>.
- **Prove migrations in both directions.** Run up, then down, then up.
- **A new test file needs <the registration step>.** <state the check that catches it>.
- **A subagent inside a repository loads that repository's `AGENTS.md` without this contract.** Restate the landing mode in every subagent prompt. State that state lives in `tasks/`. State which workflow rituals of that file do not apply. Its technical rules always stand.

## General traps

- **An UPDATE that matches zero rows is a success, not an error.** The database returns "UPDATE 0", and many query layers drop the row count. So the error is nil on every failed call. Where a statement must affect exactly one known row, use the variant that returns the row count and assert it.
- **A successful image build is not a running feature.** Recreate every affected service. Apply migrations. Wait until containers report healthy before you hand off.
- **Prove migrations in both directions.** Run up, then down, then up. When you replace a function that reads a new column, restore the old function before you drop that column in the down step.
- **Audit generated diffs before you keep them.** Keep only changes that your design made. Never reserialize single-line JSON files.
- **Validate resolved behavior through every write path.** Raw config strings can hide invalid values. Normal activation is not the only path. Check create, update, batch, clone, version and rollback paths too.
- **Keep one canonical runtime source and snapshot it deliberately.** Propagate a policy through every path that copies it. If you do not, authoring values and in-flight behavior silently diverge.
- **Separate baseline failures from your verification.** A broader suite can have unrelated failures. Record the exact command and failure. Do not treat the whole change as verified. `prompts/shared/verification.md` sets the timing. While you build, run the narrowest thing that answers the question. Run the full set once before landing.
- **Size a CI job before it moves to a runner.** Before a job runs on a self-hosted runner, read its peak memory and disk need and the memory and free disk of the runner. A heavy job gets a runner with its own label and room to spare. Every job on a self-hosted runner clears its caches first.
- **An owner script checks every input before its first write.** It lists every input it needs (files, variables, secrets, branch heads). Its preflight reads them all, by name only, before any write. A missing input stops the run at the start with one line that names it.
- **An owner script reads every input column that its header check requires.** A column that the header check requires and that the script never reads is a fault. The rehearsal has a case for each allowed value of each input column, and each case asserts the result of that value.
- **A rehearsal runs every script by the same path and mode as the real run.** An owner script calls every other script as `bash "$path"`. Each rehearsal stand-in keeps the file mode of the real file, and a check refuses exit 126. A rehearsal of a script that wraps other scripts runs each real wrapped file one time, by dry run or to its first refusal.
- **Send one deploy dispatch for each commit.** Never dispatch a deploy by hand while the dispatch job for that commit is queued or running. A script that finds the deploy run of a commit takes a successful run first. Else it takes the newest run in progress. It never takes a failed run when a successful run exists.
- **Write every cloud identity trust for the exact subject that the provider sends.** A role that trusts only one form of the subject refuses the other. Each repository owns its image and deploy roles in its own code.

## Live production data

The product is deployed and holds real customer data. So every change lands on rows that already exist:

- **A migration or behavior change must account for existing data.** Think through old rows under the new code. Think through the new schema under the old app during the deploy window. Think through whether a deploy-time job invokes your changed path automatically. If a one-time repair is needed after deploy, it is a named owner action in your report. It is never an implication.
- **A new status or state value defines the fate of every row already in the old states.** Each legacy row must end in one of three ways. It is migrated, or it is reachable through a visible operator or user action, or it is explicitly documented as intentionally left. Test rows that sit in old states with historical counters. Do not test only freshly created rows.
- **Before you mutate data, read the triggers and stored functions the mutation fires.** Test the whole transaction, not only the table you touched. A measurement can differ in window, method, or scope. Do not attach such a measurement to an incompatible historical lineage just because it is the newest row.

## Definition of done

A product task is done when three things are true. Its acceptance boxes are ticked. Each box has a matching passing test. The affected services run the change (rebuilt, migrated, healthy). Compilation alone is never sufficient. Such a phase also does these things:

- Its phase document's testing task names three things. It names the scenarios the phase adds. It names the views or columns the phase extends. It names the detectors or time-driven jobs the phase adds.
- The applicable scenario gates run after their required reset under `prompts/shared/verification.md`. Preserve actual failures and narrow repair receipts.
- Every changed command or screen is reflected in the testing guide in the same phase. The completion report lists the workspace files written, for the owner to commit.

Update the status board in `tasks/STATUS.md` as each task lands. It is the cross-phase board that the owner and future sessions read. (The within-phase resume point is the `tasks/todo.md` checkpoint that your contract keeps.)

- An owner script is the smallest script that does the step: one command, one last good line, no best-effort procedure and no printed rollback. A fix goes forward through a landing and a new deploy.
- Ask for nothing that we could do ourselves. Write the pull request to their repository yourself. The ask is only the apply, the secret value and the click that we cannot make.

## Landing in `<REPO>`

- The `<REPO>` card in `prompts/shared/repos.md` names what still goes to the owner.
- Push once, when the change is ready. Push no second commit while tests wait. Keep at most two of our test runs in the queue.
- Hold the push while the owner works on a runner or looks at a lane.

## Owner scripts on dev and staging

- Run an owner script on dev or staging only as a parent background job, after a rehearsal and one check. Never hand over while one runs.
- In a merge script, pin a full SHA for each pull request. Merge only when the required CI job is green on that SHA. Give NOT NOW to a red, pending, moved or conflicting pull request, and continue with the others. Never update a branch. Add no production step. Undo a merge with a revert pull request.

## Investigations end in a record, never in a question

An investigation task is finished when it has an outcome. Examples are to reproduce a filed failure, to find why a test left rows behind, and to measure whether a report is real. Every outcome is recorded and moved past:

- **Reproduced:** fix it as the task says.
- **Not reproducible** after a fair attempt on the current tip (the original conditions, the original database shape, at least ten runs, real workers where the report involved them). Close it as not reproducible. Keep any diagnostic assertion you added. Then a recurrence names its cause. Write the attempt (runs, conditions, last-seen commit, candidate fixing commits) under the original entry in `tasks/BUGS.md`. Then continue.
- **Real but out of the reach of the task** (needs a migration that the phase forbids, belongs to another lane): file it with the evidence. Continue with the rest of the task.

None of these is a product decision. A product decision is a choice between two behaviors that a user would notice. The absence of a cause, a test that now passes, or a choice between equivalent engineering options are not product decisions. They never stop a run. They never wait for the owner.

## Reporting

Your entry contract owns the completion report. One thing from these rules must always reach it: **which services need rebuilding and whether you added a migration**. Name them explicitly. The UI of the owner can run from prebuilt images. So unrebuilt work is invisible on screen. If neither is needed, say so. For a testing task, also follow the testing handoff contract, including the "Workspace files written" list. Leave planning-workspace changes uncommitted. Preserve its branch. Read-only Git inspection remains available.

## Heavy jobs and memory

Before every heavy job (a test suite, a build, an image build, an environment bring-up) run `free -g` and `uptime`. Start only when the available memory is above `<MEMORY_FLOOR>` GB and the 1-minute load is under `<CORES>`. If not, wait and read again. A suite that needs the machine to itself runs with nothing else heavy beside it. Run these jobs through `bash "<WORKSPACE>/scripts/heavy" -- <command>`.

## Writing: Simplified Technical English

Every text that an agent reads or follows is written in Simplified Technical English. Load the `asd-ste100` skill first. These texts include prompts, recipes, phase files, briefs, ledger state blocks, state files, reports, handover documents and messages between chats and agents. An agent without the Skill tool reads `~/.agents/skills/asd-ste100/references/writing-rules.md` instead. Use the strict mode of the skill. Every file that a person reads and that we produce is written in the STE-flavored mode of the skill. These files are the owner's two pages, documents in `sent/`, artifacts and pages, READMEs and plans. Run the linter of the skill (`~/.agents/skills/asd-ste100/scripts/ste-lint.py`) on a finished file before you report it. A message between agents follows the rules without the linter. These items are outside the rule. They are chat replies to the owner (core idea first, by the working style of the owner). They are on-screen product words (the owner approves those). They are material quoted from other teams. The house style stays on top: no em dashes, no semicolons, plan voice, neutral tone.

Chat limits: a lead hands back at about 60k tokens. The build chat reports landings and blockers only, never parts, and restarts at about 100 turns or 120k tokens.
