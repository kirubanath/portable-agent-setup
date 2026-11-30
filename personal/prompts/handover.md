# Handover

You are a `parent` chat or a `build` chat for `docs_<name>/`.
A handover writes all state into `docs_<name>/` so a fresh chat continues with zero context loss.

## Triggers

Run this procedure when any of these happens:

- The owner types `/handover` or asks to hand over.
- A `parent` chat compacts once or reaches about 60 turns (tell the owner first and ask if anything must finish before starting the successor).
- A `build` chat compacts once, reaches about 100 turns, or passes about 120k context tokens (finish the current landing, then run without asking).
- A `parent` chat sends `/handover` to a running `build` chat on the owner's word.

Use `~/.agents/prompts/close.md` (`/close`) instead when the programme finishes and needs no successor.

## Step 1: write the checkpoint

### When you are `parent`

1. Update `docs_<name>/README.md` through `scribe`: numbered decisions, phase table, "Where things stand", "Next action", and "Open questions".
2. Update `Progress/progress.html` and `Progress/steps.html`. Remove completed steps.
3. Update `docs_<name>/brief.md` if a build run continues or follows.
4. Leave no background process of your own running unless explicitly handed over in `README.md`.

### When you are `build`

1. Let active leads write their `docs_<name>/phases/<n>/STATE.md` and stop them cleanly. Release finished workers and close their terminals and named browser sessions.
2. Rewrite the state block at the top of `docs_<name>/ledger.md`. List commits, open PR branches, phase states, proxy decisions, surprises, models run, and any running handle passed to the successor.
3. Update your step cards on `Progress/steps.html` and keep `brief.md` current.

## Step 2: start or print the successor

1. Pick the next session number (for example `docs_auth-parent-2` or `docs_auth-build-2`).
2. Look up your role (`parent` or `build`) in `~/.agents/models.md` and build the start command per `~/.agents/runners.md` (or `agent-kit start <parent|build> docs_<name>`).
3. **When Orca is active** and the rules allow auto-start (`build` always, `parent` on `/handover` or owner's "start"): open a new Orca terminal tab with that command plus `SUCCESSOR OF <your-name>: read docs_<name>/README.md and ledger.md state block and continue`. Record the new terminal ID and timestamp (`date -u`), then end your turn.
4. **Fallback when Orca is not active** (or when `parent` waits for the owner): print these three items and stop:
   - What to check on `Progress/steps.html`.
   - Exact one-line command to start the new `parent` (and `build` if due) resolved from `~/.agents/models.md` and `~/.agents/runners.md`.
   - `READY TO CLOSE` with the path to `docs_<name>/README.md` or `docs_<name>/ledger.md`.

Write all checkpoint edits in Simplified Technical English (`asd-ste100` skill). No em dashes, no double hyphens in prose, and no semicolons.
