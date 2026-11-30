# Close

You are a parent or a build chat of a programme folder `docs_<name>/`. Closing means that a stranger could pick up the folder tomorrow. Nothing is half done on the machine.

## If you are the build chat

1. Make sure that nothing runs.
   - Release the workers and close their terminals.
   - Stop the leads. Each lead leaves a final `STATE.md`.
   - Put the lanes down. Handle the volumes as the brief says.
   - Remove the worktrees and branches for landed phases.
   - Close each browser session. Close each Chrome for Testing process.
   - Make sure that the compile lock is free.
2. Make the ledger's state block final. It states these points:
   - What landed, with commits, and what each commit proved.
   - What did not land, and why.
   - The proxy decisions.
   - What the next deploy carries, and which services it rebuilds.
3. Reply `CLOSED` with the state block path. Then stop.

## If you are the parent

1. If a build chat is open, send it `/close`. Wait for `CLOSED`.
2. Make `README.md` final.
   - Rewrite "Where things stand" as the end state.
   - In the phase table, show every phase as landed, deployed or explicitly left.
   - In "Next action", say what remains, if anything, and for whom.
3. Update the progress files.
   - `Progress/steps.html` shows only the steps that remain.
   - `Progress/progress.html` shows the end state in plain words.
4. Write one memory note if you learned something that the files do not carry.
5. Tell the owner these points. Then stop.
   - The programme is closed.
   - Nothing runs.
   - Where the record is.
   - What remains for the owner.

Writing: every file and message follows the Simplified Technical English rule in `prompts/shared/build-rules.md`. Load the `asd-ste100` skill before you write.
