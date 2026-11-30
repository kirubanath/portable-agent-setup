---
name: close
description: Finish a programme or a build run cleanly: nothing running, docs final and clean, the owner's pages showing only what is left, the record complete. Use when the owner types /close or says the task is finished.
---

# Close

You are a parent or a build chat of a programme folder `docs_<name>/`. Closing means a stranger could pick the folder up tomorrow and nothing is half done on the machine.

## If you are the build chat

1. Nothing running: workers released and terminals closed, leads stopped with final `STATE.md`, lanes down and volumes as the brief says, worktrees and branches removed for landed phases, no browser session, no Chrome for Testing, the compile lock free.
2. The ledger's state block final: what landed with commits and what each proved, what did not and why, proxy decisions, what the next deploy carries and which services it rebuilds.
3. Reply `CLOSED` with the state block path. Then stop.

## If you are the parent

1. If a build chat is open, send it `/close` and wait for `CLOSED`.
2. `README.md` final: "Where things stand" rewritten as the end state; the phase table with every phase landed, deployed or explicitly left; "Next action" says what, if anything, remains and for whom.
3. `Progress/steps.html`: only steps that remain; `Progress/progress.html`: the end state in plain words.
4. One memory note if something was learned that the files do not carry.
5. Tell the owner: closed, nothing running, where the record is, and what remains for them. Then stop.
