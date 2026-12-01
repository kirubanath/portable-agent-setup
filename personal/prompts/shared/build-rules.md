# Build rules during implementation

Follow these rules whenever you edit product or test code.

## Small, clean commits

- Keep one logical task per commit with a clear imperative subject line.
- Touch only files required for the current task. Revert stray formatting or debug logs before committing.
- Never commit secrets, `.env` files, local SQLite scratch files, or temporary screenshots unless a phase explicitly stores baseline artifacts.
- Never run `git stash` and never discard unknown edits that existed before your task.
- Do not rely on `cd` to select a repository or worktree. Put `git -C <path>` on every git command. If a git command reports a branch that you did not expect, you addressed the wrong checkout: stop and check the path. Never switch the branch of the primary checkout.

## Test discipline

- **Bug fixes:** write a test that fails against the unfixed code first, apply the root-cause fix, and see the test pass.
- **Features:** cover the main path and the key failure or boundary condition. Name tests after the real behavior they prove.
- **No mock theater:** test real module logic and real query shapes where practical instead of asserting that a mock called itself.

## Surface defects vs out-of-scope defects

- **On your touched surface:** fix any clear bug you spot in an edited file or its direct caller. Put that fix in its own regression test and separate commit.
- **Outside your surface:** do not detour into unrelated modules. Record the defect in `tasks/BUGS.md` with symptom, `file:line`, and why it stayed out of scope.

## Reversible local environment ledger

When local checking requires a temporary config tweak, seed record, or feature flag flip:

1. Record the change in `tasks/env_ledger.md` **before** applying it: timestamp, file or table touched, reason, and the exact command to restore the original state.
2. Restore every entry in `tasks/env_ledger.md` and check `git status` before landing or handing back.

## Owner scripts (`docs_<name>/owner/`)

When writing a script for `Progress/steps.html`, start from `~/.agents/docs_template/owner/owner-script.template.sh`:

1. Never prompt for interactive `yes`. Check all inputs by name first, rehearse read-only checks before the first write, read back after writing, and end with `OK: ...`, `NOT NOW: ...`, or `FAILED: ...`.
2. Rehearse the script once up to its first remote write (including a clean `env -i PATH="$PATH" HOME="$HOME"` check) and pass one `check` subagent before placing it on `steps.html`.
3. Never edit an owner script in place while a run may use it. Write `script.sh.next`, check it, and let `parent` swap it when idle.

## Guard exits and machine safety

- Exit code `77` (`REFUSED`) from any guard wrapper (`git`, `docker`, `make`, `ssh`, `aws`) is a hard stop. Report the exact message and wait for the owner.
- Close only your own named browser session (`agent-browser --session <name> close`). Never run `agent-browser close --all`, because it closes the sessions of other agents.
- Use cloud commands only to read: give an explicit profile and region, and use only describe, get, and list calls. Never call a secrets service, never read a decrypted parameter, and never list the names of credential variables.
- Wrap heavy builds or wide test runs in `heavy -- <command>` when `heavy` sits on `PATH`.
