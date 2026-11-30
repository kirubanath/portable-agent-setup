# Worker config B: engineers are Codex workers

Attach with `prompts/build.md`.
Every part that a lead hands out runs as a Codex worker through Orca from a recipe.
No Claude subagent writes code, except a lead's own correction of a wrong part.
This is the default config. It is where the token saving is.

## The recipe

The lead writes the recipe into `tasks/codex/<phase>-<part>.md` from the template in `prompts/shared/codex-tasks.md` section 2.
The recipe contains these items:

- the files the worker may read
- the files the worker owns
- the worktree
- numbered steps, each with an exact command and a literal pass line
- the report file with real output
- the finish command from the dispatch preamble

The recipe carries the two standing blocks from that template.
The first block is **Rulings you take yourself**.
It lists the recurring snags with their answers: `SHELL=/bin/bash`, `make` reading `.env`, a missing tool linked from the main checkout, a port clash, a taken migration number, the `DATABASE_URL` of the lane, a pass line off by wording, the compile lock.
The second block is **Hard stops**.
It lists these cases: a guard refusal, a pass line still failing after its retry, a change outside the owned files, anything that pushes, deploys, sends or writes to staging or production.
In these cases, the worker escalates and waits for the reply without ending the turn.

## Running it

- Start: `orca orchestration worker-start --spec "$(cat recipe)" --worktree <path> --agent codex --json`. Use one worker per part. Workers in one folder own disjoint files.
- Wait: `orca orchestration check --wait --types "worker_done,escalation,question" --timeout-ms 1800000 --json` as a background Bash call that wakes you when it returns. Answer within minutes. Do one wait at a time.
- Accept only against the pass lines of the recipe and the diff. Never accept on the own report of the worker. Codex overcomplicates: reject anything added beyond the task.
- Close: `orca orchestration worker-release --dispatch <id>`, then `orca terminal close --terminal <handle>`. The release alone can leave the terminal retained as "user_owned". Clear what the worker left. Record it. No finished worker stays open.
- A worker can fail twice on one part. In that case, the lead corrects the part itself. Do not write a third recipe.

## Model

The Codex model and reasoning effort are those in `~/.codex/config.toml`, recorded in `prompts/shared/models.md`.
A worker overrides them only when that table says so.

## Codex on this machine

The Codex start screen "Update available" must never stop a worker.
That screen once stopped every Codex worker of a day: the screen waited for a key, the recipe that Orca sent went into the screen, and the worker sat at an empty prompt.
`~/.codex/config.toml` carries `check_for_update_on_startup = false` as its first line. Keep this line.
After a worker start, the lead reads the worker's screen once (`orca terminal read --terminal <handle> --screen`).
If the screen shows "Update available", send `3` (Skip until next version), never `1` (it changes the global install during a run).
If the screen then shows an empty prompt, the recipe is lost: release the dispatch and start the worker again from the same recipe.

Codex has full access with the guard.
The guard consists of these parts: `~/.codex/config.toml` with `danger-full-access` and `approval_policy = "never"`, the rules in `~/.codex/rules/<PROJECT>-guard.rules`, and the wrappers in `~/.local/bin`.
The guard refuses these actions with exit 77: push, stash, merge, deploy, ssh to staging or production, the production-read wrapper, volume removal and teardown.
A worker may build images, run lanes and tests, take captures and commit on its branch. A suite run or a rerun on a lane the lead brought up is a worker's part. The teardown after it is the lead's one command.
It never reads `.env`, keys, ids or customer values.
Search only the named files and folders. Do not run a broad search of the worktree. Each `grep`, `rg` or `find` excludes `.env` files (for example `rg --glob '!*.env*'`). Never print the content of an `.env` file. A worker once printed a credential-shaped value from a broad search.

Before every heavy job (a test suite, a build, an image build, a lane bring-up) run `free -g` and `uptime`. Start only when available memory is above 32 GB and the 1-minute load is under `<CORES>`. If not, wait and read again. The heaviest test suite of the project runs with nothing else heavy beside it. Limit the parallelism of test runs (for example `GOFLAGS=-p=4` for Go tests). earlyoom runs on the machine and kills the largest compiler, test binary or Node build when free memory drops below 6 percent.
