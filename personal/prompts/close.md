# Close

You are a `parent` chat or a `build` chat for `docs_<name>/`.
Closing leaves `docs_<name>/` complete on disk and zero processes, worktrees, or browsers left behind on the computer.

## When you are `build`

1. Stop and clean every resource from this run:
   - Stop any active leads after they write final `STATE.md` files.
   - Release all workers and close their terminals.
   - Remove temporary worktrees and local branches for merged phases (`~/.agents/prompts/shared/worktrees.md`).
   - Stop any isolated local containers or lanes per `brief.md`.
   - Close all named `agent-browser` sessions and check `pgrep -f '[G]oogle Chrome for Testing'`.
2. Write the final state block at the top of `docs_<name>/ledger.md`: landed commits and proof, anything left unmerged and why, proxy decisions, and confirmation that nothing runs.
3. Reply `CLOSED` with `docs_<name>/ledger.md` and stop.

## When you are `parent`

1. If a `build` chat is still open, send it `/close` and wait for `CLOSED`.
2. Make `docs_<name>/README.md` final through `scribe`: rewrite "Where things stand" as the final state. Mark each phase as landed, deployed, or deferred, and list only remaining owner actions under "Next action".
3. Make `Progress/steps.html` show only remaining owner steps (or "All steps complete") and `Progress/progress.html` show the final summary.
4. Record any cross-project lesson in `~/.agents/LESSONS.md`.
5. Report four lines to the owner and stop: programme closed, zero processes running, the `docs_<name>/README.md` path, and any final owner step.

Write all final file edits in Simplified Technical English (`asd-ste100` skill). No em dashes, no double hyphens in prose, and no semicolons.
