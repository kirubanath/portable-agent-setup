# Handover

You are a `parent` chat or a `build` chat for `docs_<name>/` (`~/.agents/prompts/shared/team.md`).
A handover writes every active fact into `docs_<name>/` and starts a fresh successor session so long runs stay sharp with zero context loss.

## When handover triggers

Run this procedure in any of these cases:

- **Explicit command:** the owner (or `parent` talking to `build`) sends `/handover`.
- **Automatic `build` self-handover (run without asking):** finish the phase landing in flight (or park active leads cleanly into `STATE.md`), then run `/handover` automatically when:
  1. `agent-kit context` reports `used_percentage >= 65` (around 130k tokens).
  2. Your chat compacted once.
  3. Your chat passed about 100 turns.
- **Semi-automatic `parent` handover:** tell the owner when `agent-kit context` reaches `used_percentage >= 65`, after one compaction, or around 60 turns. Ask if one quick item comes first, and start the successor on "start" (or immediately on `/handover`).

When all programme work finishes and needs no successor, run `~/.agents/prompts/close.md` (`/close`) instead.

## Step 1: write the complete file checkpoint

### When you are `parent`

1. Rewrite `docs_<name>/README.md` through `scribe`: numbered decisions, phase table, "Where things stand", "Next action", and "Open questions".
2. Update `Progress/progress.html` and `Progress/steps.html` through `scribe` and remove finished steps.
3. If the owner asked to refresh a running `build` chat too, send `/handover` to `build` first and record its new session name from `ledger.md`. Otherwise leave `build` running so your successor reads `ledger.md`.
4. Update `docs_<name>/brief.md` if new phases release next, and leave zero helper processes of your own running.

### When you are `build`

1. Stop active `lead`s cleanly after each writes `docs_<name>/phases/<n>/STATE.md`. Leads cannot cross chats. Your successor starts fresh `lead`s from `STATE.md`.
2. Release finished workers (`worker-release` plus `terminal close` in Orca) and close all named `agent-browser` sessions.
3. Rewrite the `STATE` block at the top of `docs_<name>/ledger.md`. List commits, open PRs, phase statuses (`done`, `in-progress at phases/<n>/STATE.md`, `waiting`, or `blocked`), proxy decisions, surprises, models run, and live handles passed on.
4. Update build-owned cards on `Progress/steps.html` via `scribe` and keep `brief.md` current.

## Step 2: start the successor session

1. Pick the next session name in sequence (for example `docs_auth-build-2` or `docs_auth-parent-2`).
2. Run `agent-kit spawn` (which reads `~/.agents/models.md` and `~/.agents/runners.md`):
   ```bash
   agent-kit spawn <parent|build> docs_<name> --session "<next-session-name>" --successor-of "<your-session-name>"
   ```
   Pass `--parent-terminal "<handle>"` as well when handing over a `build` chat linked to an Orca `parent` terminal.
3. **What `agent-kit spawn` does:**
   - **Inside Orca:** opens a new Orca tab on the role's model from `~/.agents/models.md`. It waits 3 seconds, checks the screen once, and prints the new handle.
   - **Inside `tmux` (without Orca):** opens a new `tmux` window running the successor command and prints the window name.
   - **Plain standalone terminal (or `parent` waiting for "start"):** prints `READY TO CLOSE` plus the exact one-line `agent-kit start` command for the owner.
4. **Loop guard:** if spawning fails once, retry at most once. On a second failure, record the error in `ledger.md` or `README.md`, notify `parent` or the owner, and stop. Never retry in a loop.
5. Record the successor session name, terminal handle, and UTC timestamp (`date -u`), then end your turn immediately.

## Step 3: successor's first turn (adoption handshake)

When your kickoff prompt contains `SUCCESSOR OF <prev-name>`:

1. Read `docs_<name>/README.md` in full. When you are `build`, also read `docs_<name>/brief.md` and the `STATE` block at the top of `docs_<name>/ledger.md`.
2. Write `Adopted from <prev-name> at <UTC time>` (`date -u`) as the first line of your dated section in `ledger.md` (`build`) or in `README.md` (`parent`).
3. When you are `build`, notify `PARENT TERMINAL` (when set) in two lines that you are up and name the phases you adopted. When you are `parent`, greet the owner in five lines with status and today's first action.
4. Immediately continue `brief.md` (starting fresh `lead`s from any unfinished `docs_<name>/phases/<n>/STATE.md`) or today's planning work.

Write all checkpoint edits in Simplified Technical English (`asd-ste100` skill). Use no em dashes, no double hyphens in prose, and no semicolons.
