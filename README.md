# Portable agent setup (`v2.0.0`)

This repository packs a complete, vendor-neutral way of working with AI coding agents on macOS and Linux.
It installs one global `~/.agents/` home bridged across Claude Code, Codex, Cursor, Gemini CLI, and Orca.
Session startup loads zero prompt bloat.
The kit includes `~/.agents/models.md`, 111 lessons, 56 skills, 4 roles, 18 prompt guides, `agent-kit`, and safety guards.
It holds zero secrets and zero company-specific data.

## Quick start with an agent

Clone this repository, open Claude Code, Cursor, Codex, or Gemini CLI in it, and send one prompt:

- **Set up this computer:** `Read README.md and run the "For agents: install protocol" to set up my computer.`
- **Scaffold a repository:** `Run agent-kit init <folder> and fill the project commands in <folder>/AGENTS.md.`

## Architecture in one picture

```mermaid
flowchart TB
  Repo[portable-agent-setup repo] -->|direct symlinks| Home[~/.agents global home]
  Home --> Startup[Loaded at startup: WORKING-STYLE + LESSONS + machine.md]
  Home --> OnDemand[0 startup tokens: prompts + models.md + runners.md + docs_template]
  Startup --> Claude[Claude Code + Orca]
  Startup --> Codex[Codex CLI and App]
  Startup --> Cursor[Cursor IDE]
  Startup --> Gemini[Gemini CLI]
  OnDemand -->|slash commands or agent-kit start| Roles[session / parent / build / lead / check / fix / scribe]
```

## How roles divide big work

A folder `docs_<name>/` on disk holds the durable memory of a programme instead of chat history.

```mermaid
flowchart LR
  Owner([Owner]) --> Parent[parent chat]
  Parent --> Docs[(docs_name folder)]
  Docs --> Build[build chat]
  Build --> Lead[phase lead]
  Lead --> Worker[code workers]
  Worker --> Lead
  Lead --> Check[independent check]
  Check --> Build
  Build --> PR([Draft pull request])
```

| Role | Responsibility | Hard boundary |
|---|---|---|
| `parent` | Plans in two passes with the owner, writes phases and `brief.md` | Writes no product code |
| `build` | Runs `brief.md` through phase leads and `check`, lands verified branches | Reads concise diffs and reports only |
| `lead` | Splits one phase into small recipes, dispatches workers, checks pass lines | Does not rewrite the phase plan |
| `worker` | Implements one recipe and its tests in an isolated worktree | Never pushes or deploys |
| `check` | Audits the diff and phase pass lines cold (`PASS` or `FAIL`) | Never reads phase chat history |
| `fix` | Makes the smallest correction to a failed worker part | Touches nothing outside the recipe |
| `scribe` | Updates `README.md`, `ledger.md`, and `Progress/*.html` | Makes zero product decisions |

## Two-mode model rule and `~/.agents/models.md`

- **Direct prompt in an open chat:** typing `/session`, `/parent`, `/build`, `/phase`, `/handover`, `/close`, or `/acceptance` in any open chat runs immediately on the model already active in that chat.
- **Starting another session or subagent:** whenever an agent starts a child session, successor session, subagent, or worker, it reads `~/.agents/models.md` and `~/.agents/runners.md`.
- **Switch models in one place:** edit `~/.agents/models.md` (100% Claude by default, or swap `worker` to `codex` or `gemini` in one row) and run `agent-kit models`.

## Daily commands (`agent-kit`)

`agent-kit` installs into `~/.local/bin/agent-kit` and works from any directory:

```bash
agent-kit setup --update          # link ~/.agents, skills, slash commands, bridges, and guards
agent-kit models                  # sync ~/.agents/models.md into Claude, Codex, and Orca
agent-kit doctor                  # check guards (exit 77), git passthrough, heavy, links, placeholders
agent-kit init .                  # add starter AGENTS.md, CLAUDE.md, and tasks/ to a repo (optional)
agent-kit programme auth-v2       # create ./docs_auth_v2/ from ~/.agents/docs_template
agent-kit start parent docs_auth_v2
agent-kit start build  docs_auth_v2
agent-kit start session
```

Inside any open chat in Claude Code, Cursor, or Gemini CLI, type `/session`, `/parent`, `/build`, `/phase`, `/handover`, `/close`, or `/acceptance` directly with zero per-project copying.

## Repository layout

| Path | Contents |
|---|---|
| `bin/agent-kit` | Global CLI (`setup`, `models`, `init`, `programme`, `start`, `doctor`) |
| `install.sh` | Backwards-compatible wrapper that delegates to `bin/agent-kit` |
| `personal/` | `WORKING-STYLE.md`, `CLAUDE.md`, `LESSONS.md` (111 lessons), `models.md`, `runners.md`, `roles/` (4 roles), `prompts/` (18 prompts and guides), `docs_template/`, and `skills/` (56 domain skills) |
| `machine/` | `MACHINE.md`, `DEV-MACHINE.md`, `bin/heavy`, shell `PATH` snippet, Claude/Codex/Cursor templates, and safety guards |
| `project/` | Optional repo starter files (`AGENTS.template.md`, `CLAUDE.template.md`, and `tasks/`) |

## For agents: install protocol

Follow these five steps in order when the owner asks you to set up a computer or repository. Never print tokens, keys, or secret files.

### Step 1: Inspect the computer and preview

1. Run `uname -s`, `hostname -s`, and read the CPU core count (`sysctl -n hw.ncpu` on Darwin, `nproc` on Linux).
2. Check which tools from `machine/MACHINE.md` section (a) exist on `PATH`.
3. Run `bash ./bin/agent-kit setup --dry-run` and summarize for the owner what already exists and what `setup` will link or create.

### Step 2: Install missing tools (with owner approval)

1. Ask one standalone question before installing missing system packages (`jq`, `rg`, `gh`, `uv`, `agent-browser`, `claude`, `codex`). Skip `earlyoom` on macOS.

### Step 3: Run `agent-kit setup` and shell `PATH` setup

1. Run `bash ./bin/agent-kit setup --update` (keeps existing `~/.claude/settings.json` hooks/MCPs and `~/.codex/config.toml` intact while syncing `~/.agents/` symlinks, 56 skills, 7 slash commands, guards, and `models.md`).
2. Ensure the block from `machine/shell-profile-snippet.sh` sits at the bottom of `~/.zshrc` or `~/.bashrc` so `$HOME/.local/bin` precedes `/opt/homebrew/bin` and `/usr/bin`.
3. Register `playwright` and `agent-browser` MCP servers from `machine/MACHINE.md` section (d) if not already registered.

### Step 4: Optional project scaffolding (only when requested)

1. Run `agent-kit init <folder>` and fill `<INSTALL_CMD>`, `<DEV_CMD>`, `<TYPECHECK_CMD>`, `<LINT_CMD>`, `<TEST_SINGLE_CMD>`, and `<FULL_GATE_CMD>` in `<folder>/AGENTS.md` from the repository's real config files.

### Step 5: Prove setup with `agent-kit doctor`

Run `agent-kit doctor` and report all six checks (`core files`, `0 broken symlinks`, `guard exit 77`, `git passthrough`, `heavy wrapper`, and `0 raw <PLACEHOLDER> tags`) before reporting done.

## Maintaining this kit

Because `~/.agents/` links directly into `personal/`, edits to `WORKING-STYLE.md`, `LESSONS.md`, `models.md`, `runners.md`, `roles/`, or `prompts/` appear immediately in `git status` inside this repository.
Before committing any Markdown change, run `python3 personal/skills/asd-ste100/scripts/ste-lint.py <file>` (`0` hard violations required) and update `CHANGELOG.md`.
