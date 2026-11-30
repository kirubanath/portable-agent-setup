# Handover

You are a parent chat or a build chat of a programme folder `docs_<name>/`. Your entry prompt says which. A handover leaves nothing in your head. The next chat starts from the files. One procedure covers every trigger.

## Triggers

This procedure runs in these cases:

- The owner types /handover.
- The chat reaches its limit. A parent chat reaches its limit at about 60 turns or one compaction. A build chat reaches its limit at about 100 turns or about 150k tokens of context.
- The parent relays the owner's words "restart the build chat". The parent sends the build chat /handover.
- A build chat relays "the parent should hand over".

A build chat runs the procedure without asking. A parent chat at its limit first tells the owner that its limit is reached. The parent chat then asks whether anything should be done first. The owner's "start" is the go. A typed /handover is also the go. /close is the one command that ends the work with no successor.

A build chat runs until the brief has no work left. It never stops at a clock time. At the checkpoint time in the brief it writes the report and continues. It restarts itself at its limit. It stops early only when something is broken that a restart cannot cure, or when the parent or the owner says stop. In the day it holds a landing while the owner is looking at a lane (the parent says so) and keeps the load rule.

## Checkpoint

### If you are the parent

1. Rewrite `docs_<name>/README.md`: decisions, the phase table, "Where things stand", "Next action", "Open questions". Make `Progress/progress.html` and `Progress/steps.html` current. Take finished steps off the page. Make the first card clear.
2. If a build chat is running and the owner wants it refreshed too, send it one message: `/handover`. Wait for its report. The report carries the ledger's state block and its successor's name. If the build chat keeps running, skip this step. The new parent reads the ledger.
3. If a run should follow, make `brief.md` current.
4. Leave nothing of your own running, except what the README hands over.

### If you are the build chat

1. Finish the part in flight or park it. Do these things:
   - Every lead writes its state file and hands back. Leads cannot be adopted. The successor starts fresh leads from those files.
   - Release every worker and close its terminal, unless the state block hands it over.
   - Put lanes down, except the ones the brief keeps.
   - Leave no browser session.
   - Leave the compile lock free.
2. Rewrite the state block at the top of `docs_<name>/ledger.md` for a successor. The state block lists what is on `main` with commits. It lists each item as done, waiting on whom, or blocked. It lists proxy decisions, surprises, and the velocity line. It names every Codex worker, Orca run, terminal and lane by id, with what each is doing. Make the cards you own on `Progress/steps.html` current. Make the brief current.
3. Leave nothing of your own running, except what the state block hands over.

## Start the successor

1. Name the successor. Use the next number in the series (build chat 9, parent chat 5). Write it as `SESSION NAME: <PROGRAMME>-build-9` on the kickoff line. Write it also as the Orca terminal's title.
2. Start it yourself. Open a new Orca terminal in the workspace root (orca-cli skill). Use the same kickoff command and permission mode as your own. Read them from your own process arguments and never guess them. Then add `SUCCESSOR OF <your name>: adopt the running work in the state block; message <your name> and the parent chat <parent name> when the README and state block are read`. A parent's successor messages the owner instead, with its five opening lines.
3. Then end your turn. Do not hold a shell open to wait. The successor's message arrives as your next turn. Write your final ledger or README line that names the successor's name, terminal id and time. Then stop.
4. The successor can fail to report within 15 minutes of the kickoff, or the start can fail. In that case, record what happened. Tell the parent (or the owner). Carry on yourself. Do not retry more than once.

## Successor's first turn

1. Read README.md whole (parent). Or read README.md and the ledger state block (build).
2. Write your name as the first line of your ledger section or README resume note.
3. Message your predecessor and the parent (or the owner). Say that you are up and what you adopted.
4. Then continue the brief or the day.

## Fallback: the owner starts it

Use this fallback only when the successor is not started (the parent without "start", or a failed start). Tell the owner in this shape and nothing more:

- What to check (the steps page).
- The line to start the new parent: `claude --model fable '@prompts/parent.md PROGRAMME: docs_<name>'`.
- The line to start the new build chat if one is due: `claude --model opus '@prompts/build.md @prompts/workers-codex.md PROGRAMME: docs_<name>'`. Use `workers-claude.md` in place of `workers-codex.md` only when the brief names it.
- Which tabs to close.

In this case, a build chat replies with `READY TO CLOSE`, the path of the state block and its kickoff line. Then stop.

## Scenarios

- Parent refresh only: do the parent checkpoint, then start the successor. The build chat keeps running.
- Both: do parent step 2 first, then the parent's own successor.
- Build refresh only: the build chat runs it without asking and tells the parent.
- End of the work: use `/close` instead.

Writing: every file and message follows the Simplified Technical English rule in `prompts/shared/build-rules.md`. Load the `asd-ste100` skill before you write.
