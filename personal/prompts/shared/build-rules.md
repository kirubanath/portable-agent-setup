# Build rules during implementation

Follow these rules whenever you edit product or test code.

## Small, clean commits

- Keep one logical task per commit with a clear imperative subject line.
- Touch only files required for the current task. Revert stray formatting or debug logs before committing.
- Never commit secrets, `.env` files, local SQLite scratch files, or temporary screenshots unless a phase explicitly stores baseline artifacts.
- Never run `git stash` and never discard unknown edits that existed before your task.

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

## Guard exits and machine safety

- Exit code `77` (`REFUSED`) from any guard wrapper (`git`, `docker`, `make`, `ssh`, `aws`) is a hard stop. Report the exact message and wait for the owner.
- Wrap heavy builds or wide test runs in `heavy -- <command>` when `heavy` sits on `PATH`.
