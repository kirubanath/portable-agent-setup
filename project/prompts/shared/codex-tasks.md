# Codex tasks: the split, the recipe and the monitor

Codex writes the ordinary code and runs the long, checkable jobs. Claude writes and checks the critical code and decides. A Codex worker follows a written recipe well. A Codex worker does not work one out. So every Codex task is a recipe with literal steps and literal pass lines. The orchestrator writes the recipe, starts the worker, watches it and checks its proof. Use Codex only where it saves Claude tokens and time. Do small or judgement work directly. Match checks to risk (a second check for what lands, reaches staging or production, or goes to people; none for small read-only work).

```mermaid
flowchart LR
  Orch[Claude orchestrator] -->|recipe file| Worker[Codex worker, Orca]
  Worker -->|runs steps| Lane[Lane worktree and stack]
  Worker -->|report with real outputs| Report[(Report file in tasks)]
  Orch -->|check every 20 to 30 min, async| Worker
  Report --> Check[Claude check against pass lines]
  Check -->|pass| Accept[Accepted]
  Check -->|fail or drift| Orch
```

## 1. What goes to Codex, what stays with Claude

Standing rule: the orchestrator is the planner model and thinks. One Claude lead per phase breaks the phase into parts. The lead hands the parts to Codex one at a time. Codex writes most things. Claude writes the corrections. A check comes only where needed. The expensive thing is a long-lived Claude agent with a fat context, not the code it writes.

| Codex (writes and runs, one part at a time) | Phase lead (breaks down, checks, corrects) | Planner orchestrator | Check agent (only when needed) |
|-|-|-|-|
| **Every part that can be stated as steps with pass lines**, critical ones included: owner scripts, data moves, locks, send and hold rules, money figures, screens, settings, commands, tests, migrations, rigs, fixtures | Splits the phase into Codex-sized parts; writes each recipe naming the spec section, the research lines, the files it may touch, the test to add, the pass lines | Plans, specs, judges results from reports, decides what is next | Critical code: anything that could send a wrong email, change a live client's figures, lose or corrupt data, or touch staging or production |
| Running test suites, landing gates, lane bring-ups, rebuilds, rehearsals, captures, reporting the result lines | Waits on the worker with one blocking call; reads the report and the diff; checks the part against the pass lines | Screen words and anything sent to other people | Anything that lands on `<BASE_BRANCH>`; anything that reaches staging, production or people |
| Research reads, code maps, log digs, inventories, summarized to a file | **Starts one `fix` agent for a wrong Codex result**, for the smallest correction. It reruns Codex once only for an environmental failure (a port, a tool, a lock) | Squash, push and landing on `<BASE_BRANCH>` | Reads the diff and the report only; one brief, one verdict, then closed |
| Regenerating generated code, renumbering migrations, rebasing with a given conflict rule | Hands over the next part; at the end has Codex run the gates and reads the result | Writes it up for the owner when a part fails after the lead's correction | Never writes code |
| Checking an ordinary result against its recipe's pass lines when the lead asks | Keeps `<PROGRAMME>/phases/<n>/STATE.md` current (done, left, exact next commands) and hands over to a fresh lead when its context passes about 60k tokens | | |

A lead never polls a worker. A lead never reads the worktree while a worker runs. A lead never reads a large file (a Codex worker summarizes it). A lead never babysits a lane, a suite, a capture run or a rehearsal. Codex overcomplicates. It adds machinery, options and abstractions that a task did not ask for. So every recipe says "the smallest change that meets the pass lines, nothing beyond the named files", and the check rejects anything added beyond the task. Never accept a Codex result on its own report.

## 2. The recipe (copy into `tasks/codex/<phase>-<task>.md`)

```markdown
# Codex task <phase>-<task>: <one line>

Read-only context (do not change): <files to read, with paths>
You own only: <exact files or folder you may write>. Touch nothing else.
Worktree: <absolute path>, branch <name>. Work there only. Put `git -C <path>` on every git command.

## Steps
1. `<exact command>`
   PASS when the output contains: `<literal line>`
   If not: <exact action, or "take the ruling below", or "hard stop">
2. ...

## Write the report
File: tasks/codex/<phase>-<task>-report.md, with:
- each step number, the command, the last 20 lines of its real output, PASS or FAIL
- every file changed, with `git -C <path> diff --stat`
- anything that did not match a PASS line, quoted
Write the recipe and the report in Simplified Technical English: active voice, one instruction or one fact per sentence, under 20 words, no semicolons, no phrasal verbs.

## Finish
Send `worker_done` exactly once, with the exact command your dispatch preamble gives you (never the old `worker-done` form), with `--outcome succeeded` or `--outcome failed` and `--report-path <report file>`. Then end your turn and idle.

## Rulings you take yourself (decide, record, continue; never stop for these)
Write each one you used under "Rulings taken" in the report, then carry on. The orchestrator fills this list with the known environment faults of the project. Examples of the kind of ruling:
- A build tool is missing from the worktree: link it from the main checkout, then rerun the step.
- A host port is in use when an environment comes up: bring that environment down, wait until no container of it runs, wait 30 seconds, bring it up once more. Twice in a row is a hard stop.
- A migration number is already applied on the lane: take the next free number inside your block (file rename only) and say so.
- A test needs a database URL: use the URL of the lane, never the shared database.
- A PASS line differs only in wording, a count or a timestamp while the thing it checks plainly passed: quote the real line, mark the step PASS with that note.
- The smallest change does not fit the named files: make it anyway inside the named files if one more line in one of them settles it. Only a change outside your files is a hard stop.

## Hard stops (ask, and keep waiting for the answer)
Only these: a command refused by the guard (exit 77) that the step needs; a PASS line that still fails after the step's own retry; a change needed outside the files you own; a step that would push, deploy, send, or write to staging or production. Then: write the question at the top of the report, send it as an escalation with the exact command your dispatch preamble gives you, and **wait for the reply without ending your turn**: run `orca orchestration check --wait --timeout-ms 3600000` and, if it times out with no reply, run it again. Keep waiting until the reply arrives, then continue from the step you stopped at. Never guess on a hard stop, never improvise a different command, never "fix" something outside your files.

## Rules (always)
- Make the smallest change that meets the pass lines. No new options, helpers, abstractions, fallbacks or files the steps did not name. If the smallest change seems not to fit, take the ruling above or hard stop. Do not design around it.
- Do not start nested workers, runs or subagents.
- Never push, deploy, squash, merge to `<BASE_BRANCH>`, or write to staging or production.
- Never read or print .env files, keys, tokens, company ids or customer values.
- Never `git stash`, never switch the branch of the outer workspace repository.
- Before every heavy job (a test suite, a build, an image build, an environment bring-up) run it through `bash "<WORKSPACE>/scripts/heavy" -- <command>`. The wrapper waits for room on the machine.
- A branch with a new migration uses its lane database, never the shared database.
- Browser: one `agent-browser` session, closed before you finish. None left running.

## 3. How the orchestrator runs it

1. **Start.** Run `orca skills get orchestration` once per session for the current commands. Write the recipe file. Then start the worker with a spec that points at it: `orca orchestration worker-start --spec "<Target, Change, Constraints, Ownership, Observable acceptance; full recipe in tasks/codex/...>" --worktree <lane> --agent codex --json`.
2. **Wait in the background, and make its return wake you.** Run `orca orchestration check --wait --types "worker_done,escalation,question" --timeout-ms 1800000 --json` as a background Bash call (`run_in_background`). The call re-invokes you when it exits. Never use a plain shell background job, because nobody sees its return. Ack heartbeats. Answer questions with `reply` within minutes. Correct drift with `send`. Run one wait per orchestrator at a time. Start the next wait as soon as one returns.
3. **Look every 20 to 30 minutes.** Read the report file of the worker so far. Run `git -C <lane> log --oneline -3` and `git -C <lane> status`. If the worker is off the recipe, send one correcting message. After two corrections, release it and give the task to a Claude subagent.
4. **Check the proof.** A small Claude check compares the real output of each step with its PASS line. It also compares the diff with the owned files. For a short report, the orchestrator can do this itself. Only then is the task accepted.
5. **Close it.** Once the result is accepted or rejected, release the worker (`orca orchestration worker-release --dispatch <id>`). Close its terminal. Bring down or remove anything it left (a lane, a worktree, a browser session). Never leave a finished worker open. It holds a lane, clutters Orca and confuses the next read. Record the release in the ledger.

## 4. Known traps and the safe fallback

- **Check the squashed tip.** The gate of a lane branch can pass while the squashed commit on `<BASE_BRANCH>` fails after a rebase onto the changes of another team. Every landing runs the generation and check commands on the squashed tip before the push. The orchestrator reads the CI result of the commit before it tells anyone about it.
- **No approval pauses** (`approval_policy = "never"` in `~/.codex/config.toml`): a worker never waits for an approval. A command that the guard forbids fails with exit 77. That failure is a hard stop, never a retry.
- **Codex runs without a sandbox on this machine** (`sandbox_mode = "danger-full-access"` in `~/.codex/config.toml`, the owner's decision). So a guard stops the dangerous commands. The guard rules file forbids for every Codex session: `git push`, `git stash`, merge commands, remote-shell commands to staging or production, the production-access wrappers, volume removal and database resets. Prefix rules match the leading words only. So a second layer catches wrapped commands: wrappers for `git`, `ssh`, `docker`, `make` and `aws` in `~/.local/bin` refuse the same actions whenever the marker variable `<PROJECT>_CODEX_GUARD=1` is set. Codex sets this marker in every shell it runs. The rules of the recipe still stand as the third guard: never push, deploy, squash, merge, or touch staging or production.
- **The "Update available" prompt of Codex** blocks startup. Then `worker-start` fails with `agent-update-prompt`. Only the owner can answer it. With the owner away: run that task as a Claude subagent instead. Note it in the handoff and keep going.
- **A terminal that the owner typed into** becomes `user_owned`. Leave it.
- **Workers in one folder** must own disjoint files.
- **The finish command can change between versions of the tool.** A worker finishes with the exact `worker_done` command in its dispatch preamble. Read a worker that cannot finish through `worker-read`. Judge it on its report. Release it.
- **`.env` files:** no rule can forbid reading them by prefix. So the recipe says it, and the check reads the report for it.
