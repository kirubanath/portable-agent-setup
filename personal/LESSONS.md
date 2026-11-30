# Lessons

Lessons that hold in any project. Each has one rule, one reason and one way to apply it. Read them at session start. Add a lesson here when a project lesson proves general.

## 1. Working with the owner

**Take the obvious reading over the clever one.**
Why: users trust a number or a screen that behaves as they expect, and lose trust in a precise one they cannot reconcile.
How to apply: when a plan's literal definition and the obvious reading disagree, say so, recommend the obvious one, and take it unless the owner says otherwise.

**Do not over-engineer. Refine, never rebuild or disable.**
Why: most wasted effort goes into machinery and controls nobody asked for, and a confusing surface is a presentation problem, not proof that the capability should go.
How to apply: every task names the smaller alternative it rejected. Build only what was asked. A new safety step, tool or refinement goes on a "later ideas" line, not into the build.

**Finish the agreed scope before adding gates.**
Why: a checkpoint that could shrink or skip an agreed task is scope reduction in disguise.
How to apply: note ideas for later. Raise a gate only when it blocks a correct build.

**Never narrow the owner's scope, and never report "coded" as "done" while a named test has not run.**
Why: a brief that quietly bounded the scope left gaps open while the report said all was done.
How to apply: copy the owner's scope into the brief word for word. List any proposed cut as a decision for veto. Count a finding closed only when every gap in it is closed.

**Existing values the owner set encode constraints you cannot see.**
Why: overwriting dates, labels or seeds with estimates destroys intent that is invisible from the repo.
How to apply: read what is there, ask what it encodes, and propose a correction that keeps it. Treat a seed label, original test or phase document as owner intent and restore it before proposing alternatives.

**After a second rejection in the same area, restate the concept from zero.**
Why: repeated pushback on sibling questions usually rejects the premise they share, not the options.
How to apply: stop asking option questions, explain in plain words what the thing is for, get that confirmed, then converge again.

**Read a request from the point of view of the person who asks.**
Why: a request from one unit for "admin access" meant admin of that unit, and the company-wide role gave reach into another unit.
How to apply: before you recommend a grant or a feature, find the form that covers only the scope of the people who ask. Check that the grant sets that scope.

**Build the owner's rule exactly. A stricter guard is a decision.**
Why: an extra condition that nobody asked for skipped real people and made a second run necessary.
How to apply: implement the stated rule as written, and name any extra condition to the owner before you build it.

## 2. Questions and decisions

**Open every question with plain meaning, then the proposal, then the options.**
Why: a question that starts from IDs and mechanism reads as noise even when every fact is right.
How to apply: first one or two sentences on what the thing is, then what is proposed in everyday words, then options that a non-engineer could act on.

**Group a long list of decisions into one numbered batch.**
Why: one question per turn is too slow when there are many small and medium decisions.
How to apply: take the one or two decisions that reshape the rest singly, then batch the rest by theme with a recommendation each and a one-line way to answer "all as recommended". Never fold a side decision into another.

**The proxy decides small calls and reports them for veto.**
Why: the owner wants to be interrupted only for what is truly theirs.
How to apply: decide small wording and simple choices, record the reason in the ledger, and list them in the next digest as "decided, veto if you disagree". Stop for signed decisions, changes that cannot be built as planned, writes to staging or production, and every deploy.

**Scope a stop rule by consequence, not by category.**
Why: autonomous runs that stopped on every "product decision" lost whole nights of work over choices that cost minutes to correct.
How to apply: let the run decide when a wrong choice costs one document edit and one edit to dark code. Stop only for changes to what a live user receives, irreversible actions, an invariant nothing can satisfy, or an environment refusal. Repeat each pre-authorization where it is used.

**Do not invent counts, days or thresholds.**
Why: a number nobody required makes a plan look more complicated and carries no meaning.
How to apply: state a "done when" as what must be true, such as "compare, and when the figures match, move", not as a number of clean days or slices.

**Verify the premise of an ask before you send it, and send only blocking asks.**
Why: asking another team for something that already exists, or sending courtesy notes, wastes their time and costs trust.
How to apply: check the live state first (does it exist, is it merged, did the file arrive). Write the verification time next to each ask. Do what you can with access you already have, and ask only for what needs their ownership.

**Fix a fault in another team's code with a test and a pull request, not a note.**
Why: a note costs them a diagnosis, and a reproducing test with a fix hands them the cause at once.
How to apply: write the failing test, the fix and a full explanation in the pull request body. Never merge it yourself. Write a note only when code cannot fix it.

**Tenant-side or customer-side steps are theirs, not our dependencies.**
Why: our job ends at a built and tested feature. What the customer connects or switches on is their decision and timing.
How to apply: state such a step once as theirs, keep it out of the dependency list, and test with your own means.

**A decision that removes a capability goes to the owner.**
Why: a proxy removed a path because of an older rule, and the current intent of the owner was the opposite.
How to apply: decide values inside a settled plan as proxy. Put a removal, or a step that keeps a person in a loop, in the next batch for the owner.

**A reply to another team is a proven handover, not a question.**
Why: a draft with "most likely" and "can you run this check" moves our diagnosis to the other team.
How to apply: change each guess and each request for a check into a read that you do first. Then send what it is, the proof, the fix and their one remaining step.

**Notes from another team are direction, not fact.**
Why: handoffs and meeting notes can be wrong, and a future plan that they share for feedback is not planned work.
How to apply: label such content as direction, check each claim against the code, and give feedback only until the owner starts the planning.

## 3. Planning

**Framing stage stays framing.**
Why: mixing architecture, engineering detail and small choices into the first pass buries the thing to agree.
How to apply: deliver the problem in plain words, a clear user story, one flow diagram and a check of each step against the code (there, partly there, not there). Park larger topics as a task of their own in one short list.

**Planning deliverables are documents, not build phases.**
Why: build machinery wrapped around review pages or mockups adds cost and reads as starting an unapproved build.
How to apply: only build tasks after the owner's go become phase files. Pages, mockups and research are written by a subagent, reviewed, and shown to the owner.

**A task breakdown lists engineering tasks only.**
Why: business steps such as price, contract, legal review or choosing a first customer are not tasks and bloat the list.
How to apply: take only the build steps as tasks. Name the business steps in one short note under the list at most.

**Reuse the proven loop before adding machinery.**
Why: every new contract is a cognitive tax, and the existing loop often covers the need with a differently shaped document.
How to apply: before writing a new workflow, check whether a bigger or differently scoped document run by the unchanged command does the job.

**Size for where the value is heading, not where it is today.**
Why: a fix that restores today's fit fails again silently when the data grows.
How to apply: measure the headroom and report it as a multiple. Check what the rest of the product already does with the same kind of value before inventing a new way.

**Queue order is not a dependency.**
Why: a slip announced from queue position is a false signal to people who act on dates.
How to apply: before saying a phase will slip, name the real blockers and who holds each. Run unrelated phases side by side.

**Pilot on a varied sample, then switch everyone, then check totals.**
Why: the code path is the same for every record, so a full per-record comparison before switching wastes time.
How to apply: choose a sample that covers the variety of cases, keep a cheap whole-population totals check after the switch, and keep a way back.

**Build the general capability. A named customer is a proof, never a special case.**
Why: special-casing one demo or proof makes the product fit one company and fail the next fifty.
How to apply: ask "does this work for the next fifty customers with no hand step?" Word decisions as general rules. State the end state of any rollout list or switch.

**Follow the signed method. A new harness or a new gate is a decision.**
Why: a run that replaced its checklist with a home-made harness spent its hours and its evidence on the harness, not on the work.
How to apply: use the checklist as written. Put a new harness or gate to the owner before you build it. Make verification proportional to the risk of each step.

## 4. Running agents

**The orchestrator orchestrates. It does no hands-on work.**
Why: the main context is for judgment, and query output and file dumps fill it and get lost.
How to apply: send every database read, code trace or file comparison to one focused subagent with a self-contained brief and a 150-word summary. Touch code only after a subagent failed twice on the same step.

**A fresh agent knows only its brief.**
Why: agents that infer from a contract drift, and Codex-style workers execute exactly what is written.
How to apply: write the brief as a numbered procedure, one command per step, the literal pass line under each step, the files to write, and what to do on each failure. Say "the smallest change that meets the pass lines, nothing beyond the named files".

**Keep long chats thin and fixed in model.**
Why: long chats that re-read their own context were the largest cost.
How to apply: the planner chat plans and decides, the build chat runs phases, leads break phases into parts, cheap models do the reads, a strong model checks. Models and effort come from one file, never from a brief. Hand over after a compaction or the stated turn count.

**One check verdict for anything critical, from an independent agent.**
Why: a fix read by the agent that wrote it is not a check, and a single spot grep is not a check.
How to apply: scripts that touch production, keys or writes, text that another team will use against a live system, and every landing get one check agent that reads only the diff and report. A fix after a FAIL gets another verdict.

**A second report of the same finding is not corroboration.**
Why: the same finding can travel by a second route and look like independent evidence.
How to apply: ask where each report came from. Before filing a defect from a static read, read the failure path's own comments and tests.

**Check a code claim before it reaches a decision.**
Why: an owner decision built on a wrong code fact costs a second round and can put false words on a screen.
How to apply: run one `git grep` on the base branch before a lead's claim becomes the basis of a decision. For a claim about what a screen shows, trace it from the screen component to the query, not from a file and line.

**Never run the blocked action yourself. Give the agent a bounded grant.**
Why: the agent must carry its own evidence, and a proxy result breaks that chain and does not stop the next block.
How to apply: draft a short grant the owner can paste (what is allowed, what is not, the pattern, "continue without re-approval"). If the permission layer denies an action, never work around it or ask a peer to do it.

**Never use `git stash` in a lane, and read the stash list before and after.**
Why: all worktrees of one repository share one stash stack, and a stash pop can drop someone else's work.
How to apply: put "never git stash, set work aside with a temporary commit" in every brief and compare `git stash list` before and after a lane runs.

**Close every finished worker, lead, lane and browser.**
Why: leftovers cost resources and hide state.
How to apply: release the worker, close its terminal, clear its lane, worktree and browser session, and record it.

**Name one owner for each shared resource in the brief.**
Why: two agents used one test lane at the same time, and a teardown destroyed the lane of another programme.
How to apply: read every running state before you name a lane, a port or a database. Name one owner. A second agent waits for the word of the orchestrator.

**Read the screen of each worker once after it starts.**
Why: an update prompt waited for a key, and every worker of that day sat idle while its status said "running".
How to apply: switch off update checks in the worker configuration and read each worker screen once after start.

**Wait for a resumed agent, or stop it, before a fresh agent takes its task.**
Why: two agents on one task duplicate the work and compete for the same files and runs.
How to apply: wait for the hand-back of a resumed agent. Or stop the old agent and release its work before you start a fresh one.

**When a rule keeps breaking, fix the shape of the document.**
Why: agents followed an unlabelled list of commands and ignored the prose caveat above it.
How to apply: write each cadence as a labelled list of commands, and remove a second contract that repeats the first.

## 5. Verification and honesty

**Run the cheapest signal that would catch the mistake. Not the full gate, and not nothing.**
Why: agents that ran the whole list at every task burned time, because a prose caveat loses to a concrete command list.
How to apply: per task run typecheck, lint on changed files and the tests of what was touched. Per landing run the full gate once. Re-run only the failing module, never the whole gate. Write the cadence as labelled lists of commands.

**Before a push, run the whole module you touched and the gate tests.**
Why: a run of only the changed package passed while sibling packages and a naming gate failed in CI.
How to apply: put the full-module run and the gate tests as pass lines in every recipe, fix brief and check. Never name a customer in a production code comment.

**Verify a changed setting or planner switch on real requests at real scale.**
Why: a statement timed with convenient parameters proves nothing, and a session-wide setting changes the whole app.
How to apply: replay the heavy statements with a real user id on production-scale data before and after, watch request times for ten minutes after deploy, and prefer per-statement fixes over session settings.

**Static analysis needs live verification.**
Why: a sweep that says "no writer" or "column is empty" misses writers hidden in string literals, hooks and finalizers.
How to apply: before filing a data defect, query live data, look for other writers, and find a control group that passes through the same path.

**An empty result is not a fact.**
Why: a silently failed query printed nothing, and a false cause about infrastructure reached the owner.
How to apply: run one positive control that must return something before concluding, and name the source of each cause in the message.

**An unknown value is written "not known", never guessed.**
Why: a guessed time or figure in a message to others has to be corrected with them later.
How to apply: every time and number in an outgoing message needs a source (a log line, a read, the owner's words). Take stamps from `date` run in that turn, never from the pace of the conversation.

**Rewrite a stale test to current behaviour. Do not log it and land around it.**
Why: a red test left in place hides real failures.
How to apply: find the commit that changed the behaviour, rewrite the test with a plain claim, and keep the bug list for real defects.

**Before running a gate, ask what question it answers.**
Why: a gate that is already red on the base branch cannot tell you whether your change broke anything.
How to apply: propose removing a red, degraded or redundant gate. Use real-page before and after captures as the visual proof.

**Existing data corrections ship inside the deploy as guarded migrations.**
Why: a script run by hand after deploy can be done on one environment and forgotten on the other.
How to apply: guard each step on the expected state, do nothing and say so when the state is absent, use the product's own functions for computed data, and keep customer financial data out of the migration.

**Fakes prove control flow. A real request proves the wire.**
Why: tests on fakes passed while the real API refused the schema, and a mocked test could not see a stale cache.
How to apply: when a key exists, make one real request part of acceptance. A pass line for a data path names a test that drives the real request.

**Capture the exit code before you filter output.**
Why: a command piped through `tail` or `grep` hid a failed test for hours.
How to apply: save the exit status of the command itself, because an empty `grep` or a successful `tail` proves nothing.

**A pass line names the figure that the user sees.**
Why: "dry run sends 0" passed while the notices that users see fell to zero in production.
How to apply: write each pass line on an outcome that a user sees, never on an internal counter alone.

**Classify a failure only from its logs.**
Why: failures filed by inference as "harness" or "same as before" hid a real fault.
How to apply: save the log lines around the failing step before any reset. Write a failure with no log as unclassified. A proof that a figure moved names the input that moved it.

**Trace the path that runs before you state how something behaves.**
Why: an agent quoted a query with the right filter as proof, but the feature used a different query.
How to apply: follow the feature from its trigger to its output and cite each step. Existing code is not running behaviour until you find a live caller.

**A uniform value on every row means a repeating writer.**
Why: one timestamp on every row looked like a single incident but was a nightly overwrite.
How to apply: check whether the pattern recurs on the next run, and compare with a table that goes through the same path.

**Measure a blocker where it applies, and check every identity before you say access is missing.**
Why: a timeout measured from the wrong machine went to another team twice, and a "no access" claim checked one profile only.
How to apply: test from the environment that the claim is about, list every configured identity, and test the action read-only.

**Read the records before you accept a reported count.**
Why: "only three got the email" came from one person's sent folder, and the records showed many more sends.
How to apply: get the real number from the records first, then explain the view of the person who reported it.

**Test a guard against what matched in production, not against a stub.**
Why: a read guard passed its check on a stub and matched nothing in production.
How to apply: compare a new guard with a guard that already matched the real data.

**A ready line names only what the run printed.**
Why: a claim that a pull request showed only its own diff was false, and five files conflicted in the merge.
How to apply: take every claim from a read, not from memory, and run `git merge-tree` for each stacked merge before the ready line.

## 6. Owner scripts and pages

**Give the owner one clubbed command, not a sequence.**
Why: each extra command is another chance to stop half way, and the owner does not want to babysit.
How to apply: one wrapper script that rehearses, runs the pieces in order, stops at the first failure, prints its last good line and reads back after writing. Running the script is the go, so there is no "type yes" prompt.

**Run every owner script for real, as far as its first write, before it is handed over.**
Why: most owner stops came from our own scripts, not from the system.
How to apply: before placing a step, ask "did this exact command run once from this machine?" If not, say so on the step. Add a clean-environment case (`env -i` with only PATH and HOME) and set defaults with an assigning form, never `${X-default}` alone.

**Never edit an owner script in place.**
Why: the shell reads a script while it runs, so an in-place edit during a run breaks the end of the run.
How to apply: write the new version beside it as a `.next` file, check it, and let the parent swap it when no run is active. Write this rule in every brief that touches an owner script.

**A step on the owner's page stands alone.**
Why: the owner acts from the page alone, often after stepping away.
How to apply: write what and why in plain words, where to run it, the exact command, how long it takes, what good looks like and what to do if it fails. Never point to another file. Only one chat edits the page.

**Order a progress page by step, with the current ask on top.**
Why: the owner returns to act, not to reread settled material.
How to apply: a progress strip, one "needs you now" block with each ask standing alone and a recommendation, then one section per step with finished steps folded shut and a growing "decided" list.

**Send one complete message, not a stream.**
Why: partial messages make the owner reassemble the state.
How to apply: wait for all background agents, then send one clear message. Do not send "still running" lines. When a note goes to another chat, make it list everything since the previous note.

**Run long work as a visible background task, never detached.**
Why: the owner follows progress through the task panel, and a detached job looks like an idle session.
How to apply: use the background option of the shell tool or a subagent, never `nohup` or `&`. If a job is truly detached, say so and give the log path.

**Keep ids and keys in one private file.**
Why: hunting old chats for an id costs time and risks leaks.
How to apply: store them in a private file with restricted permissions outside every repository, read from it without printing, add new ones at once, and name only the file in documents.

**No push without the owner's go when the owner asks for it, and no push that starts runs the owner needs idle.**
Why: a push starts a CI run that takes runners the owner was about to use, and a held-back go covers only the change it was given for.
How to apply: show what changed and wait. Push nothing while an owner step that needs idle runners is pending. Say plainly where ready work sits.

**Anything the owner pastes comes from a short script, not from the chat.**
Why: long pasted lines wrapped in the terminal and ran as fragments, once on a production host.
How to apply: put every command longer than one short line in a script file. Show only `bash <path>` and the line that a good run prints.

## 7. Design, screens and pages

**Look at the rendered result yourself before every push or publish.**
Why: an agent reports what it built against its brief, not whether the page reads right.
How to apply: take your own screenshot, read it, and check the empty, zero and first-day states and every kind of user the change reaches. Send it back if it reads wrong.

**The look gate checks words and actions, not only layout.**
Why: matching a board proves nothing when the board has the same faults.
How to apply: on every crop check that the same fact reads the same everywhere, every word is in the approved vocabulary, sample data is derived from what is on screen, and the primary action is visible without scrolling and named the same everywhere.

**Show new on-screen words to the owner before building.**
Why: a blunt factual sentence reads as unfinished to the reader.
How to apply: show each version as it will read, with a recommendation first. An empty state is a short heading plus one supporting line in the screen's own vocabulary.

**Plan the screens as well as the rules.**
Why: backends usually land right, while screens are improvised by the building agent and disappoint.
How to apply: list per task the screens it touches. A new screen gets a mockup from the product's own components beside today's screen. A change to an existing screen is marked on its screenshot.

**Use the user's vocabulary, not the engineering premise.**
Why: users coming from other products read names built from an engineering view as insults or instructions.
How to apply: write the user's mental model in their words first and derive names from it. Keep the competitor idiom where one exists.

**Draw every figures screen in three states: full, first day, and before the record began.**
Why: leadership meets a new screen on its first day, when it is empty, and a wall of zeros reads as a fault.
How to apply: never draw a zero as a figure. Say once that there is nothing yet, or name the period and the start. Main cards always show honestly, even with one point.

**One headline number per metric.**
Why: two numbers for one metric confuse people.
How to apply: the headline equals what the graph ends on and is the same on every screen. The other reading sits below as a smaller labelled line.

**Symmetry outranks fill. Never remove a column to fit.**
Why: readers compare dividers before words, and a vanished column reads as lost information.
How to apply: use one row height for paired cards and scroll long lists. Solve table width by folding, pinning and scrolling. Remove a column only when its content moved to another visible element, as its own decision.

**Default from what the run already knows.**
Why: a guard that hands the reviewer a blank list to fill turns a gap into a chore.
How to apply: before refusing because something is missing, ask what the system already knows that could fill it. Refuse only when nothing can be inferred.

**Computed styles can lie. Prove visuals with pixels.**
Why: some browsers ignore a shadow on collapsed-border table cells even though the computed style shows it.
How to apply: draw pinned-edge effects with a pseudo-element and prove them with a pixel read across the edge.

**Artifacts and shareable pages: light mode, neutral voice, build blockers only.**
Why: pages go to customers and colleagues on light screens, and a shareable page that addresses people or narrates process leaks internals.
How to apply: define a light palette on `:root` with no dark blocks. Address no one, name no clients or internal people, list open questions with options and a recommendation, keep cells to one or two sentences, and ask only what changes the build. A "what we need from outside" tab lists tools and things to get, nothing else.

**Owner looks are local HTML pages when the owner says so.**
Why: owners who switch accounts lose hosted pages, and what another team receives must be exactly the file in the folder.
How to apply: build a local page with images beside it, a contact sheet, before and after side by side and plain captions, look at every image first, and report the path.

**A check on model output refuses only harm.**
Why: strict checks refused good model output and pushed most calls to a weaker fallback.
How to apply: refuse broken form, junk, invented facts, threats and internal words, put style rules in the prompt, and count style misses.

**Every AI text has a plain fallback built from live data.**
Why: a model call can fail or go stale, and the user must still get a correct screen.
How to apply: design the fallback before the prompt, take every number from live data, show no error wording, and back off failed calls.

**Capture learning data silently.**
Why: a person who corrects AI output is already at a friction point.
How to apply: record both versions, the change and the next action, and add no reason box, field or click.

**Build a checker's allowed facts from the same object as the prompt.**
Why: a checker refused facts that the same code gave to the model.
How to apply: serialize one fact object for the prompt and the checker, and test an answer that repeats every allowed fact.

**When nobody depends on the current behaviour, the bar is "it works".**
Why: a heavy old-versus-new comparison protects nobody when there are no users yet.
How to apply: ask who depends on the behaviour today. If nobody does, prove good output on realistic data and keep prompts free of vendor-only features.

**Do not score people on what the product cannot see.**
Why: work done by phone or offline is invisible, and a figure that punishes it is not trusted.
How to apply: record the event under its honest name and keep it out of any figure that scores a person.

**Demo and test data come from the real machinery.**
Why: hand-written rows lacked the fields that the real writers fill, so the screens looked broken.
How to apply: seed the inputs, run the real jobs and readers, and word test inputs the way the extractor reads them.

## 8. Tool and machine traps

**Bracket the first letter in `pgrep` and `pkill` patterns.**
Why: the pattern appears in the shell's own command line, so it matches itself and fails silently.
How to apply: write `pgrep -f '[n]ode_modules/.bin/vitest'`, put wait loops in a script file, and check the process list or load after starting a background job before saying it runs.

**Limit browsers, not parallelism.**
Why: a freeze was caused by leftover browsers, and over-serialising everything cost hours for no safety.
How to apply: one browser session per agent, three on the machine, closed before the next and before reporting. Heavy jobs run side by side while load is under the core count and stop at twice the core count. A timing-sensitive suite runs alone. After an incident limit the cause that was found.

**Keep needed data out of `/tmp`.**
Why: a restart empties it, scratchpads included.
How to apply: keep run state and notes in the workspace, git-excluded when they hold customer data, and resume a lost run from its state file and `git log`.

**Headless browsers can hang on a failed desktop portal.**
Why: the browser blocks on a D-Bus portal call whenever a display and a session bus are set.
How to apply: start the browser tool with the display unset and the session bus disabled, and kill a daemon that started without that prefix by process id.

**A shell or a tool may refuse a production read in auto mode.**
Why: the permission layer's denial is a decision, and a worker or a peer session running it would launder the permission.
How to apply: prepare the read as one exact command with its output path and expected result, and hand it to the owner.

**Never restore a dump over a shared database.**
Why: a restore can silently drop constraints when the data holds rows that violate them, and leaves no clean way back.
How to apply: restore beside it, add the failed constraints back as not valid, compare schema and counts, then swap names and keep the old one. Treat the swap as the owner's command.

**Isolate migrations in a lane database, and check sibling worktrees for the next number.**
Why: a branch that migrates a shared database ahead of the base branch breaks everyone else's testing.
How to apply: run tests and migrations against a lane database, never the shared one, and find the highest migration number across every worktree before choosing yours.

**Skills live in one shared folder.**
Why: one copy used by every tool cannot drift.
How to apply: create a skill in `~/.agents/skills/<name>/SKILL.md` and symlink it into `~/.claude/skills/<name>`. Never keep a second copy and never edit a tool's managed folders.

**Codex without a sandbox needs guards.**
Why: a sandboxed worker stalls on docker, git and network, but a full-access worker can push or deploy.
How to apply: set full access with an approval policy that never pauses, install forbidden-command rules and wrappers that stop push, deploy and server access, and make recipes treat a guard refusal as a hard stop.

**Codex tends to overcomplicate.**
Why: workers add machinery, options and abstractions.
How to apply: every recipe says "the smallest change that meets the pass lines, nothing beyond the named files", and the check rejects anything added. After two failures rewrite the recipe from what the failures showed and run a fresh worker. A third failure goes to the owner.

**A source API can return an error inside a success status.**
Why: a provider answered deep pages with an error body in a 200 and silently capped the page count.
How to apply: treat an error body as an error, probe the page limit read-only, and use small windows that halve above the limit.

**A day rule uses the local day of the tenant and the lag of the source.**
Why: a rule on the UTC date silently dropped late records, and tests failed every day at the time-zone edge.
How to apply: use the tenant-local day and a window as wide as the known lag, and test at the time-zone boundary.

**A fresh database is not the server schema.**
Why: a migration passed on a fresh database and failed in production on a different column type.
How to apply: read the live column types of the tables that a migration touches and make the test database match.

**A local configuration can hide production-only bugs.**
Why: an absolute API base on laptops hid a doubled relative base that broke every export in production. Short test host names hid a length limit.
How to apply: test with the production shape and length of each setting, and read the failing request before you blame infrastructure.

**A proxy that resolves a name once keeps the old address.**
Why: after a script recreated a container, the proxy sent traffic to the old address until a manual restart.
How to apply: configure per-request name resolution and reload the proxy after you recreate a service behind it.

**Stopping a container does not end its database queries.**
Why: a migration waited on locks held by queries of a stopped service.
How to apply: end the sessions of the stopped service before a migration, so that the migration step owns the quiet that it needs.

**Know whether a settings write replaces or adds.**
Why: a list write replaced the whole list and switched a module off for every user, with no error.
How to apply: read the writer before you use it, and read the result back.

**A missing row is a setting.**
Why: a missing settings row resolved to a safe default, and an insert to fix it would switch on a risky mode.
How to apply: put new defaults only in the creation path. A read of a switch separates a missing row from an explicit off row.

**Before you copy product data, check whether a product job builds it.**
Why: a scheduled job did not find the copied rows under its computed ids and built a second set beside them.
How to apply: copy only what the product cannot rebuild, at the computed ids, and read the target again one job interval later.

**A test helper can fall back to a shared database.**
Why: a check ran database tests with no address, and a default sent them to the shared local database.
How to apply: in each brief that runs database tests, set the database addresses to a lane or to an unreachable address.

**A channel read from a start time misses new replies in old threads.**
Why: a new reply in an old chat thread does not show in a channel history read from the last look.
How to apply: search by author after the last look, then read each thread that the search names.

**Never print private configuration files.**
Why: a broad read and a broad search printed local secret values into a transcript.
How to apply: parse private files in memory, print only allowed field names or hashes, and search content only in known safe paths.
