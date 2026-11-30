# Verification gates

Run the cheapest signal that would catch the class of mistake you can make right
now. At this point, do not run the full gate, and do not run nothing.

Full gates are for landing, not for task boundaries. Running one after every task
is the most common waste. The same suite passes eight times. That tells you almost
nothing that the first pass did not. To identify a failure inside a large gate, run
the affected module or a name pattern again. Never run the whole gate again. Run
only the gates that your change touches. Regenerate contracts or replay migrations
only when the change requires it.

## Cadence

The list below is grouped by *when*. An unlabelled list of commands gets
run in full at every opportunity, regardless of what the prose above it says.

| When | What | Why this and not more |
|---|---|---|
| Per task, before each commit | Does it still compile, and do the things you touched still pass. Typecheck, lint on the changed files only, the tests for what you touched, from the affected module. Seconds, not minutes | Keeps the build green so the next task is not written blind. A break found five tasks later means five tasks built on a wrong assumption |
| Per landing, once | The full gate set for the surfaces your change touched, from the list below | This is the pass that decides whether the work ships |
| Never mid-task | Production builds, repo-wide suites, another lane's tests, or any gate for a surface your change never touched | Cost with no signal |

Two things stay per task. They cost nothing and nobody can recover them later:

- Prove every regression test against unfixed code.
- Make a commit only when the build is green.

A gate earns its place by answering a question that it can still answer. Some gates are already red on the base branch. Some look at something other than the product. Some repeat a proof that a cheaper check already gives. Repair or remove such a gate. Do not run it again and again with "the failures are the same" as its result.

A landing must answer only four questions. Every gate row in a
phase file names the one that it answers:

1. Does the new behavior work? The task tests and the scenarios that the phase adds answer this.
2. Did we break what worked? The suites against their recorded baseline answer this.
3. Does it deploy? Migrations up, down, up and any data guard against production answer this.
4. Do the changed screens look right? One look at each screen answers this.

Do not run a pass that answers a question that is already answered on the same source. This rule applies to whoever does the verifying. When two agents verify one phase, the host contract fixes the split. Repeat nothing unless the source changed in between. The receipt says whether the source changed.

## The gates

These are the **landing** gates. For per-task gates, see the cadence table above.

- Run focused tests first. Then run the affected package or feature suite.
- Web changes: typecheck, strict lint, the affected tests and a production build. Only the typecheck belongs at a task boundary. The others are landing gates. Never use a lint command that tolerates failure as lint proof.
- A change under the UI components: the visual proof is one look at every screen that the change alters. Look at the real page in the browser. The agent captures each screen and looks at it. Do this in a single walkthrough at the end of the build. Scope it to the question:
  - Capture a screen as one login that reaches it. Capture it as a second login only where that role sees something different.
  - Take a before capture only when the change alters a screen that exists today and the review needs the pair. Never take a before capture for a new screen or a words-only change. The proof for those is the after capture plus the unit test that pins the words.
  - A change that reaches no rendered screen (a hook, a type, a test) needs no capture at all.

  The walkthrough happens once per phase, on the final build. A second agent does not repeat it. Re-capture a screen only when its source changed after the capture. Refresh a baseline only in a phase that intends the visual change.
- The production build gate is the default build command of the web app. If the sandbox cannot run it, run it outside the sandbox. If that is not possible, record it as not run. Name the CI build job of the landing commit as the check that the owner reads before deploying.
- Backend changes, from the affected module: the test, vet and build commands of the module. For broad backend changes, use the repository-wide commands.
- A change in another repository: run the landing gates that its card in `prompts/shared/repos.md` names. The cadence above still applies: the narrowest signal per task, the gates of the card once at landing.
- New migration: prove up, down, up against the intended local database.

## Disciplines

- A verification command's exit code must be its own. Never end its pipeline with `tail`, `grep`, or `head`. The status of the pipeline becomes the status of the filter. A truncated summary can then report a real failure as green. Run the command bare. Or run `cmd > <file> 2>&1; echo EXIT=$?`, then read the summary lines from the file.
- When parallel agents edit one worktree, the agents change source files only. Dependency vendoring or generation runs ONCE after the last agent finishes. Never edit, stash, checkout, or reset in a tree where a subagent is still working. A passing test that you observe mid-flight proves nothing.
- **An interrupted or incomplete gate is nonpassing.** Preserve its actual exit, completed assertions, failed cases, logs and skipped or unrun cases. Exit 137, a timeout or heap exhaustion may be an environment failure and not a product defect. Establish that cause. Do not assume it. Recover the affected check on a quiet, correctly configured stack. A focused pass does not make the original aggregate green. Broader repetition requires a changed baseline, shared-path impact or another reason in the governing contract.
- **Wait on a long gate by its process, never by its name.** Start a long gate (a full scenario run, a repo-wide suite, a build) as a background job. Wait for its completion notification. Or record its pid and wait with `while kill -0 <pid> 2>/dev/null; do sleep 30; done`. Never wait with `pgrep -f "<text>"`. The command line of the waiting shell contains that text. The wait matches itself and never ends. Do not rerun a gate whose wait went wrong. Read its saved result first. Rerun only what that result shows as failed or unrun. An orchestrator checks the processes of a long silent gate after 30 minutes. It does not assume progress.
- Audit generated diffs before you keep them. The structural diff must match the contract change that you intended.

## The scenario suite: smoke and area per lane, the full run once per group

The full scenario suite is a group landing gate because it drives end-to-end behavior through the clock of the product. Use the smoke set and a per-area run as focused gates. Current membership comes from the roster file of the suite. Derive the selected roster and count from it, including newly landed scenarios. Do not copy historical tables. Use complete scenario stems where short prefixes match several scripts. Verify checkout, tenant, database, container project and state directory before you reset.

Clock advances walk every relevant milestone. They wait for asynchronous consequences. Assertions wait for their dependent event with the condition polls of the harness. A fixed pause cannot prove that the event arrived. A timeout can leave an advancing clock that contaminates the next case. Restore the governing reset before its cohort rerun. Shortening waits, bypassing drains or jumping milestones changes what a scenario proves. Shared clocks and fixtures also prevent blind parallel sharding. Any isolation or polling change needs a scoped change and fresh proof.
- **Mid-build, any lane:** run every scenario that the lane adds or edits, each after a reset. Run it once when it is written. Run it again only if its code changes. The smoke set is a mid-build signal only when the phase has changed a path that other scenarios cross and its scenarios land one at a time over days. Do not run the smoke set on a source that an area or the full suite will run on anyway.
- **Before landing, each lane, once:** run either the lane's own area plus the smoke set plus the scenarios that it adds, or the full suite. Never run both on the same source. Scenarios that another running lane added are not this lane's. Exclude them. The full suite replaces the area pass when the lane changed shared harness code or product code on a path that every area crosses. When the full suite is the landing gate, no smoke or area pass runs between the last code change and the full suite.
- **When sibling draft scripts share the planning workspace:** pin the landed set with a roster file that lists one scenario stem per line. Record the roster and count with the gate result. Then unlanded scripts do not masquerade as failures.
- **On a failure:** fix the fault. Then rerun only the failed scenario and its "must rerun together" row and reset cohort. Retain the original nonpassing aggregate. Label the narrow receipts separately. Never repeat a whole run for a narrow fix.
- **A harness fault never holds a landing.** Classify every failure as product, harness or environment from the logs. A failure is harness when the service logs show that the product action happened and the own wait, query, clock or ordering of the scenario is what failed. Write up a harness failure with its evidence line. File it in `tasks/BUGS.md`. A fix lane on the harness fixes it the same day. The phase lands on the rest of its proof. Only a failure where the product action is missing or wrong in the log is a product regression. Only that failure holds the landing. Make the classification from the log lines around the failing wait. Save those log lines with the receipt before any reset. "The same failure as the baseline" is not a classification. "A sibling failed for a harness reason" is not a classification. Record a failure that nobody has read in the log as unclassified. Never record it as baseline, harness or expected to pass.
- **The full suite's receipt chain:** compare a full run test by test with the newest full-run receipt whose source is an ancestor of the branch base. That comparison is the regression proof. A full run on a branch rebased onto `<BASE_BRANCH>` at landing is the receipt for the tip that it lands as. The next phase starts from that receipt. A fresh baseline run before any code is needed in only two cases. The first case: no receipt covers the base. The second case: the base branch changed a shared path since the newest receipt without a full run of its own. Record the source SHA, roster and count of every receipt where the phase names. Point to it from the baseline or acceptance file of the phase, so the chain is findable. A later receipt can find a failure on `<BASE_BRANCH>`. The lane that owns the area repairs it on `<BASE_BRANCH>` with the same narrow rerun.
- **A scenario that fails in the full run but passes alone** may have an ordering fault in the harness. Inspect the event and clock sequence. Fix the boundary. Rerun the case and its peers before you count it as passed.
- **Report** the count of the run with failed cases named, each narrow rerun with its result, and the elapsed minutes, so the testing guide stays current.

## Full-run ownership, lock and receipts

The coordinator names one integration owner for the full suite. A full run starts only when these conditions are true: the landed roster and current stack are settled, no other heavy job runs, and the load limits of the workspace `AGENTS.md` are satisfied. Acquire the lock for the full run atomically with `mkdir` on a lock directory that the testing guide names. If another run holds it, wait or report the owner. Do not remove the lock of another run. Record the owning run and roster. Release only your lock on normal completion or handled interruption. Establish that an owner is gone before you resolve a stale lock.

Save the reset and suite outputs to a durable workspace evidence path that the phase or group names. Stop if the prerequisite reset fails. Run the suite without an output-filter pipeline. Capture its own exit immediately. Inspect the saved log afterwards. The receipt includes these items: source SHA, stack and fixture identity, landed roster and count, elapsed time, actual exit, passed, failed, skipped and unrun cases and each exact narrow rerun command and result. A narrow repair reruns the failed scenario, current shared-fixture peers and reset cohort. Continue independent assertions only while their prerequisites remain sound. Shared mutable database fixtures serialize even when CPU headroom allows independent jobs. A shared harness repair or changed baseline can require a fresh broader gate. Record why.
