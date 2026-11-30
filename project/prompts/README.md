# Prompts

Attach one entry prompt, add the ask, and work as before. The entry is the session contract and names the guides it needs. Shared guides are supporting documents, not extra entry prompts. [commands.md](commands.md) is the human's paste-ready menu.

Which repository and how it ships: `prompts/shared/repos.md`, card `<REPO>`, and the table in the root `AGENTS.md`.

```mermaid
flowchart LR
    Ask[Owner request] --> Entry[One entry contract]
    Entry --> Method[Applicable shared method]
    Entry --> Companion[Actually attached companion]
    Method --> Proof[Verification and handoff]
    Companion --> Proof
```

## Everyday entry prompts

| File | Use it for |
| --- | --- |
| [session.md](session.md) | Interactive questions, planning, implementation or debugging. The ask selects the route |
| [phase.md](phase.md) | One agent builds one phase interactively (small phases). For programme runs the lead's contract is `lead.md` and the verification stages of `phase.md` are its checklist |
| [parent.md](parent.md) | Big work: plan a programme in its `docs_<name>/` folder, decide with the owner, write phases and the brief, keep the owner's two pages and the handovers. Fresh chat every morning from the folder's README |
| [build.md](build.md) | Run the brief. One lead per phase (`lead.md`), one check per landing. Land, push and keep the ledger. Attach exactly one worker config. Fresh chat every run |
| [lead.md](lead.md) | The lead's contract (started by the build chat, not by the owner): break the phase into parts, hand them to engineers per the config, check, correct, hand back |
| [acceptance-loop.md](acceptance-loop.md) | Resumable acceptance sweep, findings, narrow fixes and re-verification. The owner establishes required sign-in |

Every parent and build chat answers to two commands. They are the global skills `/handover` and `/close`. The same text is kept here as [handover.md](handover.md) and [close.md](close.md). The first does a checkpoint and hands over to the next chat with the kickoff lines. The second finishes cleanly with the docs final.

The programme folder template is `docs_template/`.

## Optional companions

Attachment grants only the documented capability of the companion. Leave it unused when the task does not require that capability. Preserve already granted host approval.

| Companion | Attach to | Changes |
| --- | --- | --- |
| [login-automation.md](login-automation.md) | session.md, phase.md | Minimum needed local login and persona automation. No third-party credential entry, real email or production change |
| [unattended.md](unattended.md) | phase.md | Pre-approves only Stage 1. The escape hatch and Morning items remain |
| [wait-for-lanes.md](wait-for-lanes.md) | phase.md with WAIT_FOR | Gates startup on proven landing plus final marker, with a bounded background wait. Grants no extra authority |
| [client-request.md](client-request.md) | session.md (with login-automation.md for mockups) | Client requirement to a durable plan and one shared plan page. Stage 1 scoping and questions, Stage 2 on request. Analysis only, no product change or push |
| [workers-codex.md](workers-codex.md) | build.md (default) | Engineers are Codex workers through Orca from recipes: the rulings, hard stops, close every worker |
| [workers-claude.md](workers-claude.md) | build.md (on the owner's word) | Engineers are Claude subagents, short-lived, two at once at most |
| [owner-permissions.md](owner-permissions.md) | parent.md | The record of what the owner allowed a parent chat to run, in the owner's words |

Unattended and wait can compose with a phase. The login attachment can also accompany it. Acceptance is not a login-companion host. It keeps owner sign-in. Current AGENTS governs models, one browser per agent, machine-wide session and load limits and cleanup.

## Shared guides

Read the applicable guide through the entry contract. Do not load every guide at session start.

| File | Concern |
| --- | --- |
| [shared/models.md](shared/models.md) | Which role runs on which model, and where the setting lives. The one place that names a model |
| [shared/planning.md](shared/planning.md) | Understand, converge, approve, then write coherent areas, phases, dependency waves and continuity |
| [shared/design-review.md](shared/design-review.md) | Measurements, actual-page illustrations, source-driven reviews and demonstration evidence |
| [shared/repos.md](shared/repos.md) | One card per repository a task can land in: worktree, verification, landing, done, owner-run steps, which of their rules stand |
| [shared/build-rules.md](shared/build-rules.md) | Implementation conventions, repository traps, live-data impact and definition of done |
| [shared/debugging.md](shared/debugging.md) | Pipeline-first diagnosis, bounded fix versus handoff and retest |
| [shared/verification.md](shared/verification.md) | Focused task checks, required landing gates, scenario cohorts and truthful failure receipts |
| [shared/merge-back.md](shared/merge-back.md) | Worktree and lane setup, rebase and generated artifacts, authorized landing and cleanup |
| [shared/env-ledger.md](shared/env-ledger.md) | Immediate environment-change record, exact revert and restoration proof |
| [shared/review-summary.md](shared/review-summary.md) | Durable nine-section reviewer handoff, `tasks/phase-<id>-review-summary.md` |
| [shared/codex-tasks.md](shared/codex-tasks.md) | Which work goes to Codex workers and which stays with Claude, the recipe template, the monitor, the proof check and the safe fallback |

## Context and output homes

- Update reusable rules in their existing shared guide. Keep entry prompts focused on their route and authority.
- Store generated reports, payloads and browser state in the evidence home that the relevant procedure names. Do not store them beside prompt contracts.
- A change to attachment paths or supported combinations needs coordinated updates to this map, the menu and their callers.
