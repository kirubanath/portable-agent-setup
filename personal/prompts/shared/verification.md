# Checking and landing gates

Check every change with real command output before claiming completion.

## Two-speed cadence

1. **Per-task check (fast):** after each task, run only the typecheck, linter, and unit or integration tests that cover the files you changed. Fix failures immediately before moving to the next task.
2. **Landing pass (once per branch tip):** when all tasks finish and rebase onto the current remote base branch, run the project's full landing gates once.

## Discovering project gates

Read `./AGENTS.md` first for exact build, lint, typecheck, and test commands. When `./AGENTS.md` is absent, detect from repository files:

- **Go (`go.mod`):** `go build ./...`, `go vet ./...`, and `go test ./...` (wrap full-repo runs in `heavy --`).
- **Node or TypeScript (`package.json`):** run configured `typecheck`, `lint`, `test`, and `build` scripts with the repository lockfile's package manager (`pnpm`, `npm`, `yarn`, or `bun`).
- **Python (`pyproject.toml`):** run configured `ruff`, `mypy` or `pyright`, and `pytest` via `uv run` or the project virtual environment.
- **Rust (`Cargo.toml`):** `heavy -- cargo check --all-targets` and `heavy -- cargo test`.

## Exit-code rules

- Check the real exit code of every command. Never pipe test runners through `tail` or `grep` without `set -o pipefail`, because that hides non-zero exit codes.
- Treat warnings on lines you touched as items to fix when the project enforces clean lints.
- Never skip hooks (`--no-verify`) or disable tests to make a gate green.
- A gate that stopped early, timed out, or did not run all its cases did not pass. Keep its exit code and log, and name the cases that did not run. An exit code `137` or a timeout is not proof of a product defect.

## UI proof when screens change

- Rebuild or restart the local service so the running app matches `HEAD`.
- Open one named `agent-browser` session, exercise the changed states, and check console errors. Save screenshots when requested, and close that session before reporting.

## Review summary file

For phase runs (`phase.md` or `lead.md`), write `tasks/phase-<id>-review-summary.md` following `~/.agents/prompts/shared/review-summary.md` before pushing the branch.
