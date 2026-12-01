# Phase <n>: <title>

Copy this file to `tasks/phase-<n>-<slug>.md` or `docs_<name>/phases/<n>-<slug>.md`.
Write every section in Simplified Technical English (`asd-ste100` skill).
Status: written `<DATE>`. `thinking:` not set (add the line `thinking: high` only when this phase requires `lead_high` in `~/.agents/models.md`).

| Field | Value |
|---|---|
| Repository | `<REPO>` (worktree `feat/<slug>` off `origin/<BASE_BRANCH>`) |
| Depends on | `none` or the exact prior phase and shared `file:line` |
| Landing | Draft pull request after passing landing gates |
| Migrations | `none` or reserved migration block |
| Checklist | `tasks/todo.md` |
| Review summary | `tasks/phase-<n>-review-summary.md` |
| Read first | Exact files and sections the lead reads first |

## Core idea

Write three to six plain sentences. State what this phase builds, why it matters, and what works differently when it lands.

## How the parts fit

```mermaid
flowchart LR
  Client[Client] --> Handler[Handler]
  Handler --> Store[Storage]
```

## Tasks

### T1: <title>

- **Goal:** requirement or design decision this task delivers.
- **Files and changes:** exact files and behavior to change.
- **Acceptance claims (each becomes one test):**
  - [ ] Claim 1
- **Checks:** fast per-task command and final landing gate command.
- **Known traps:** prior edge cases or invariants on this surface.
