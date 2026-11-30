# Companion: isolated database lanes and migrations

Attach alongside `build.md`, `lead.md`, or `phase.md` when parallel worktrees run database-backed tests or add numbered schema migrations.

## Isolated local database lanes

- Never run destructive test suites or new migrations from two worktrees against the same local database name or port.
- Give each active phase lane its own database name (`<app>_lane_<n>`) or isolated Docker Compose project (`COMPOSE_PROJECT_NAME=<app>-lane-<n>`) on non-overlapping local ports.
- Record every started lane container or temporary database in `tasks/env_ledger.md` or `docs_<name>/ledger.md`, and stop or drop temporary lanes when the phase closes.
- Respect Docker guard exits (`77`): never prune shared volumes or stop containers that belong to another project or lane.

## Parallel migration numbering

- When two parallel phases add sequential migrations, assign disjoint number blocks in `brief.md`. Renumber cleanly during rebase onto the base branch before running landing gates.
- Test both forward migration (`up`) from the current base schema and clean rollback or idempotency per the project's migration tool before opening the pull request.
