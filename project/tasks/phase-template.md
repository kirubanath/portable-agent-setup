# Phase <n>: <title>

Use: copy this file to `tasks/phase-<n>-<slug>.md` (or `<PROGRAMME>/phases/<n>-<slug>.md` in a programme). The lead breaks it into parts. Each task has checkbox acceptance that becomes tests.
Format: the header table, the core idea, the pieces, then tasks. Write in Simplified Technical English.

Status: written <DATE>. thinking: medium (write "thinking: high" only for a phase that needs the stronger lead model).

| Execution field | Value |
|---|---|
| Repositories | `<REPO>` (worktree `<REPO>-<task>` off `origin/<BASE_BRANCH>`) |
| Depends on | What must be on `<BASE_BRANCH>` first |
| Landing | By the card of the repository |
| Migrations | None, or the block that is reserved |
| Services rebuilt | Which services need a rebuild |
| Stacks | The lane stack, and the browser session limit |
| Checklist | `tasks/todo.md` |
| Review output | `tasks/phase-<n>-review-summary.md` |
| Reads first | Files and sections the lead reads before anything else |

## The core idea

Three to six lines in everyday language. What this phase does, why it matters, and what is visibly different when it lands.

## How the pieces fit

A mermaid diagram of client, backend, storage and external services. One edge per line.

## Tasks

### T1: <title>

- Requirement and design section it serves.
- Concrete changes (files, behavior).
- Acceptance:
  - [ ] One checkbox for each claim. Each becomes one test.
- Verification: the narrow command, and the gate at landing.
- Traps: what went wrong before on this surface.
