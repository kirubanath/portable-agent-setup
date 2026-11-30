# Command center

This is the owner's daily paste-ready menu. Attach one entry prompt and give the ask. Keep the existing attachments below. Agents follow the full contract of that entry. They do not follow this menu. [The complete map](README.md) lists every prompt.

## Big work: one programme folder, three kinds of chat

To start a programme in one step, use this line. The session copies the template and starts the parent chat:

```
@prompts/session.md Start a new programme for <feature>
```

Copy `docs_template/` to `docs_<name>/` once. Then start each chat below in a fresh chat (the README of the folder is the memory):

```
claude --model fable '@prompts/parent.md PROGRAMME: docs_<name>'
claude --model opus '@prompts/build.md @prompts/workers-codex.md PROGRAMME: docs_<name>'
```

Start a parent chat per morning. The parent plans and writes `brief.md`. It hands you the build kickoff line with the config for that run. Start a build chat per run from that line. The build chat starts the leads. The leads start the engineers. Attach `workers-claude.md` instead of `workers-codex.md` only on the owner's word. Attach `owner-permissions.md` to a parent chat when it holds permissions of the owner.

Use /handover in any programme chat. It makes a checkpoint and starts the successor chat itself. A build chat always starts its successor itself. A parent starts its successor itself on the owner's word. If you say "restart the build chat" to the parent, the parent does the same for the build chat. /close ends a programme with no successor.

## Interactive work

```
@prompts/session.md Fix <what is broken>.
```

```
@prompts/session.md Think through <topic> with me. No code changes.
```

```
@prompts/session.md <paste the error or describe the odd behavior>
```

```
@prompts/session.md Clean up tasks/.
```

Clean task state only when no phase agent is mid-run. Preserve STATUS and todo continuity.

### Local login when evidence requires it

```text
@prompts/session.md @prompts/login-automation.md Fix <authenticated UI problem> and verify it as the required persona.
```

```text
@prompts/session.md @prompts/login-automation.md <paste the authenticated UI error or describe the odd behavior>
```

The attached companion grants only the minimum required local login and persona capability. Backend or unauthenticated work leaves it unused. Fresh third-party authentication remains an owner action.

### Client request to a shared plan page

```text
@prompts/session.md @prompts/client-request.md @<requirement files> Scope this.
```

```text
@prompts/session.md @prompts/client-request.md @prompts/login-automation.md @<requirement files> Full plan and shared page.
```

"Scope this" gives the overview (what was asked, what exists today, size of the build) and the questions. Then it stops. "Full plan" continues after your answers. It covers how it works, mockups, reviews and the published page. If an ask is unclear, the agent asks one question first.

## Execute or resume a phase

```
@prompts/phase.md PHASE_FILE: tasks/phase-<NN>-<name>.md
```

The default landing is a worktree. Add `LANDING: main-direct` for same-day work without a concurrent stream. Use `LANE` and `MIGRATION_START` for parallel phases. To resume from the checkpoint, re-send the same kickoff. The agent does not repeat the approved Stage 1.

```text
@prompts/phase.md @prompts/login-automation.md PHASE_FILE: tasks/phase-<NN>-<name>.md
```

### Unattended execution

```text
@prompts/phase.md @prompts/login-automation.md @prompts/unattended.md PHASE_FILE: <path>
```

The unattended attachment pre-approves Stage 1. A material plan contradiction still stops the run cleanly. An owner-only setup need still stops the run cleanly. Completion starts with Morning items. Release remains separate. Keep the login companion when the run may need authenticated evidence. It does nothing when unused.

### Wait for prerequisite lanes

```text
@prompts/phase.md @prompts/login-automation.md @prompts/unattended.md @prompts/wait-for-lanes.md PHASE_FILE: <path> WAIT_FOR: <lane labels, comma separated>
```

Use actual lane labels. `WAIT_FIRST` and `WAIT_EVERY` override the four-hour first sleep and the thirty-minute polling interval. Polling is bounded at twelve hours. The companion derives current proof values and waits in one background command. It resumes Stage 1 only on its explicit gate-open result. It grants no additional execution authority.

Migration blocks sit above every in-flight branch, not only worktrees. Use `git branch -r`. Inspect the highest migration on every unmerged branch. Allocate one block per lane. The phase that lands second renumbers to the newest on `<BASE_BRANCH>` plus one before its squash.

## Acceptance

```
@prompts/acceptance-loop.md Run the acceptance loop.
```

Acceptance resumes its findings board. It preserves its own owner-sign-in rule. Do not attach the login, unattended and wait companions to acceptance.

## Everyday checks

Status of the code repo (always use `-C`. Plain `git` here hits the outer planning repo):

```bash
git -C "<REPO_PATH>" status --short --branch
```

Inspect recent commits on the base branch:

```bash
git -C "<REPO_PATH>" log --oneline -10
```

For every other entry, use [README.md](README.md).
