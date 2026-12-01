# Close

You are a `parent` chat or a `build` chat for `docs_<name>/` (`~/.agents/prompts/shared/team.md`).
Closing leaves `docs_<name>/` complete for a cold reader tomorrow and leaves zero processes, worktrees, lanes, or browsers running on this computer.
In a `session`, `phase`, or `acceptance` chat, close only your own work: update `tasks/STATUS.md`, close your named browser session, name each worktree that stays, and report.

## When you are `build`

1. Stop and clean every resource from this run:
   - Stop active `lead`s after each writes a final `docs_<name>/phases/<n>/STATE.md`.
   - Release all workers (`worker-release` and `terminal close` in Orca).
   - Remove temporary Git worktrees and local branches for merged phases (`~/.agents/prompts/shared/worktrees.md`).
   - Stop isolated local containers or database lanes per `brief.md`.
   - Close all named `agent-browser` sessions of this run and check `pgrep -f '[G]oogle Chrome for Testing|[c]hrome.*--headless'`.
2. Write the final `STATE` block at the top of `docs_<name>/ledger.md`. List landed commits and proof, unmerged items and why, proxy decisions, post-merge rebuilds, and zero running processes.
3. Notify `PARENT TERMINAL` (if set), reply `CLOSED` with `docs_<name>/ledger.md`, and stop.

## When you are `parent`

1. If a `build` chat is still open for `docs_<name>/`, send it `/close` (`orca terminal send --terminal <build-handle> --text "/close" --enter`, or ask the owner to type it in the `build` chat when there is no Orca). Read `ledger.md` once when `build` reports. If the final `STATE` block is not there, report the `build` chat as still open and do not wait in a loop.
2. Make `docs_<name>/README.md` final through `scribe`: rewrite "Where things stand" as the final state. Mark each phase as landed, deployed, or deferred, and list only remaining owner actions under "Next action".
3. Update `Progress/steps.html` (only remaining owner steps, or "All steps complete") and `Progress/progress.html` (final plain-language summary) through `scribe`.
4. Record any cross-project lesson in `~/.agents/LESSONS.md`.
5. Report four lines to the owner and stop: programme closed, zero processes running, `docs_<name>/README.md` path, and any final owner step.

Write all final edits in Simplified Technical English (`asd-ste100` skill). Use no em dashes, no double hyphens in prose, and no semicolons.
