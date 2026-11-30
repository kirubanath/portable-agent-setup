# Prompts map

Attach or invoke one entry prompt for your task. Never preload prompts at session start.
Local `./prompts/<name>.md` in a repository overrides `~/.agents/prompts/<name>.md` when present.

```mermaid
flowchart LR
  Ask[Owner request] --> Mode{How started}
  Mode -->|Slash or attach in chat| Current[Current chat model runs contract]
  Mode -->|Agent starts child or successor| Lookup[Read models.md and runners.md]
  Current --> Team[Read shared/team.md and named guides]
  Lookup --> Team
  Team --> Proof[Check and report]
```

## Two-mode model rule

- **Direct prompt in an open chat:** typing `/session`, `/parent`, `/build`, `/phase`, `/handover`, `/close`, or `/acceptance` in any open chat runs immediately on the model already active in that chat.
- **Starting another chat or subagent:** whenever an agent starts a child chat, successor chat, subagent, or code worker, it reads `~/.agents/models.md` and `~/.agents/runners.md` first.

## Entry and lifecycle prompts

| Prompt | Slash command | Purpose |
|---|---|---|
| [session.md](session.md) | `/session` | Daily interactive work: analysis, planning, implementation, debugging, or starting a programme |
| [parent.md](parent.md) | `/parent` | Plan and steer a multi-phase programme in `docs_<name>/` |
| [build.md](build.md) | `/build` | Run `docs_<name>/brief.md` through phase leads and an independent checker |
| [lead.md](lead.md) | Role `lead` | Own one phase, split it into worker recipes, check pass lines, and hand back |
| [phase.md](phase.md) | `/phase` | Run one standalone phase file end to end in two stages |
| [handover.md](handover.md) | `/handover` | Write a full file checkpoint and start or print the successor chat |
| [close.md](close.md) | `/close` | Finish a programme or build run cleanly with nothing left running |
| [acceptance-loop.md](acceptance-loop.md) | `/acceptance` | Run a resumable end-to-end check sweep across completed phases |

## Shared guides (read when an entry prompt names them)

| Guide | Purpose |
|---|---|
| [shared/team.md](shared/team.md) | Complete role graph, vertical/peer/successor links, and common subagents (`scribe`, `check`, `fix`, `helper`) |
| [shared/planning.md](shared/planning.md) | Two-pass discovery, decision framing, coherent phases, and dependency waves |
| [shared/recipes.md](shared/recipes.md) | Worker recipe format, self-rulings, hard stops, startup screen check, and cleanup |
| [shared/build-rules.md](shared/build-rules.md) | Task commits, regression tests, surface fixes, `tasks/BUGS.md`, and environment revert ledger |
| [shared/verification.md](shared/verification.md) | Fast per-task checks, single landing pass, and exit-code rules |
| [shared/review-summary.md](shared/review-summary.md) | Nine-section `tasks/phase-<id>-review-summary.md` handoff format |
| [shared/debugging.md](shared/debugging.md) | Pipeline-first diagnosis, reproduction, and root-cause fixes |
| [shared/worktrees.md](shared/worktrees.md) | Single-repo Git worktree flow and optional multi-repo `repos.md` cards |

## Optional companions (apply only when attached in the same turn)

| Companion | Host prompt | Purpose |
|---|---|---|
| [companions/unattended.md](companions/unattended.md) | `phase.md` | Pre-approves Stage 1 with strict stop conditions and Morning items |
| [companions/wait-for-lanes.md](companions/wait-for-lanes.md) | `phase.md` | Waits for prerequisite phases (`WAIT_FOR`) on remote base branch and ledger |
| [companions/owner-permissions.md](companions/owner-permissions.md) | `parent.md` | Bounded `parent`-only permission grants recorded in exact owner words |
| [companions/client-request.md](companions/client-request.md) | `session.md` | Turns a client spec or notes into a scoping page and full plan |
| [companions/design-review.md](companions/design-review.md) | `session.md`, `phase.md` | Visual audit measurements, real-app captures, and before-and-after pages |
| [companions/login-automation.md](companions/login-automation.md) | `session.md`, `phase.md` | Bounded local test-login rules in named `agent-browser` sessions |
| [companions/lanes-and-migrations.md](companions/lanes-and-migrations.md) | `build.md`, `lead.md`, `phase.md` | Isolated local Docker database lanes and parallel migration blocks |
