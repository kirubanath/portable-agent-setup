---
name: handover
description: Checkpoint this parent or build chat and start its successor chat itself in a new Orca terminal: state written to the programme folder, pages current, successor named and confirmed up. Use when the owner types /handover, when the chat reaches its limit (parent about 60 turns or one compaction; build chat about 100 turns or about 150k tokens), or when the parent relays "restart the build chat".
---

# Handover

You are a parent or a build chat of a programme folder `docs_<name>/` (your entry prompt says which). A handover leaves nothing in your head: the next chat starts from the files, and one procedure covers every trigger.

## Triggers

This procedure runs when the owner types /handover, when the chat reaches its limit (a parent at about 60 turns or one compaction; a build chat at about 100 turns or about 150k tokens of context), or when the parent relays the owner's words "restart the build chat" (the parent sends the build chat /handover) or a build chat relays "the parent should hand over". A build chat runs it without asking. A parent chat at its limit first tells the owner it has reached its limit and asks whether anything should be done first; the owner's "start", or a typed /handover, is the go. /close is the one ending with no successor.

A build chat runs until the brief has no work left. It never stops at a clock time. At the checkpoint time in the brief it writes the report and continues. It restarts itself at its limit. It stops early only when something is broken that a restart cannot cure, or when the parent or the owner says stop. It holds a landing while the owner is looking at a lane (the parent says so) and keeps the load rule.

## Checkpoint

### If you are the parent

1. Rewrite `docs_<name>/README.md`: decisions, the phase table, "Where things stand", "Next action", "Open questions". Make `Progress/progress.html` and `Progress/steps.html` current; finished steps off the page; the first card clear.
2. If a build chat is running and the owner wants it refreshed too, send it one message: `/handover`. Wait for its report (it carries the ledger's state block and its successor's name). If the build chat keeps running, skip this; the new parent reads the ledger.
3. If a run should follow, make `brief.md` current.
4. Nothing of your own is left running except what the README hands over.

### If you are the build chat

1. Finish the part in flight or park it: every lead writes its state file and hands back (leads cannot be adopted; the successor starts fresh leads from those files); every worker is released and its terminal closed unless the state block hands it over; lanes down except the ones the brief keeps; no browser session; the compile lock free.
2. Rewrite the state block at the top of `docs_<name>/ledger.md` for a successor (what is on `main` with commits, each item done or waiting on whom or blocked, proxy decisions, surprises, the velocity line). It names every Codex worker, Orca run, terminal and lane by id with what each is doing. Cards you own on `Progress/steps.html` current; the brief current.
3. Nothing of your own is left running except what the state block hands over.

## Start the successor

1. Name the successor: the next number in the series (build chat 9, parent chat 5), written as `SESSION NAME: <PROGRAMME>-build-9` on the kickoff line and as the Orca terminal's title.
2. Start it yourself: a new Orca terminal in the workspace root (orca-cli skill), the same kickoff command and permission mode as your own, read from your own process arguments and never guessed, followed by `SUCCESSOR OF <your name>: adopt the running work in the state block; message <your name> and the parent chat <parent name> when the README and state block are read` (a parent's successor messages the owner instead with its five opening lines).
3. Then end your turn; do not hold a shell open waiting. The successor's message arrives as your next turn: write your final ledger or README line naming the successor's name, terminal id and time, and stop.
4. If the successor has not reported within 15 minutes of the kickoff, or the start failed, record what happened, tell the parent (or the owner), and carry on yourself; do not retry more than once.

## Successor's first turn

Read README.md whole (parent) or README.md and the ledger state block (build); write your name as the first line of your ledger section or README resume note; message your predecessor and the parent (or the owner) that you are up and what you adopted; then continue the brief or the day.

## Fallback: the owner starts it

Only when the successor is not started (the parent without "start", or a failed start), tell the owner, in this shape and nothing more: what to check (the steps page); the line to start the new parent: `claude --model fable '@prompts/parent.md PROGRAMME: docs_<name>'`; the line to start the new build chat if one is due: `claude --model opus '@prompts/build.md @prompts/workers-codex.md PROGRAMME: docs_<name>'`, with `workers-claude.md` in place of `workers-codex.md` only when the brief names it; which tabs to close. A build chat in this case replies with `READY TO CLOSE`, the path of the state block and its kickoff line. Then stop.

## Scenarios

- Parent refresh only: parent checkpoint, then start the successor; the build chat keeps running.
- Both: parent step 2 first, then the parent's own successor.
- Build refresh only: the build chat runs it without asking and tells the parent.
- End of the work: use `/close` instead.
