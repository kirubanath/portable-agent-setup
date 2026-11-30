# Machine setup

Run this setup once per computer. It configures `~/.agents/`, Claude Code, Codex, Cursor, Gemini CLI, Orca profiles, `heavy`, and the safety guards.
Never put tokens, passwords, or private keys in this repository.

## (a) Required and optional tools

| Tool | Purpose | macOS install | Linux install |
|---|---|---|---|
| `claude` | Primary interactive, parent, build, and subagent CLI | `curl -fsSL https://claude.ai/install.sh \| bash` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| `codex` | Optional worker or daily CLI | `npm i -g @openai/codex` | `npm i -g @openai/codex` |
| `cursor` | Editor with global rule and slash commands | Install from `https://cursor.com` | Install from `https://cursor.com` |
| `gemini` | Optional Gemini CLI bridged to `~/.agents/` | `npm i -g @google/gemini-cli` | `npm i -g @google/gemini-cli` |
| `orca` | Optional desktop app for agent terminals and worktrees | Install from the Orca vendor | Install from the Orca vendor |
| `agent-browser` | Repeatable browser checks, screenshots, and MCP server | `npm i -g agent-browser && agent-browser install` | `npm i -g agent-browser && agent-browser install` |
| `node` and `npm` | Runs `npx` tools and MCP servers | `brew install node` | Install from `https://nodejs.org` |
| `gh` | Pull requests and GitHub CLI | `brew install gh` | `sudo apt install gh` |
| `git` | Version control and worktrees | `brew install git` | `sudo apt install git` |
| `python3` | Runs `agent-kit` helpers and the STE linter | `brew install python` | `sudo apt install python3 python3-venv` |
| `jq` | Formats the Claude status line and JSON checks | `brew install jq` | `sudo apt install jq` |
| `rg` | Fast code search | `brew install ripgrep` | `sudo apt install ripgrep` |
| `uv` | Fast Python virtual environments and tools | `brew install uv` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| `ccusage` | Token and cost export | `npm i -g ccusage` | `npm i -g ccusage` |
| `docker` | Optional local containers and database lanes | `brew install --cask docker` | Install from `https://docs.docker.com/engine/install` |
| `earlyoom` | Linux memory guard | Not needed on macOS | `sudo apt install earlyoom` |

## (b) Global `~/.agents/` home and tool bridges

`agent-kit setup` creates a vendor-neutral `~/.agents/` directory with direct symlinks into `personal/` so edits show immediately in `git diff`:

- `~/.agents/{WORKING-STYLE.md, LESSONS.md, models.md, runners.md, prompts, roles, docs_template}` point directly to `personal/`.
- `agent-kit setup` writes `~/.agents/machine.md` locally with your hostname, CPU core count, and scratch path (`/private/tmp` on macOS, `/tmp` on Linux).
- `~/.claude/CLAUDE.md` imports `@~/.agents/WORKING-STYLE.md`, `@~/.agents/LESSONS.md`, and `@~/.agents/machine.md`.
- `~/.codex/AGENTS.md` and `~/.gemini/GEMINI.md` link directly to `~/.agents/WORKING-STYLE.md`.
- `~/.cursor/rules/working-style.mdc` points Cursor to `~/.agents/WORKING-STYLE.md`, `LESSONS.md`, and `machine.md`.
- Zero-token slash commands (`/session`, `/parent`, `/build`, `/phase`, `/handover`, `/close`, `/acceptance`) install into `~/.claude/commands/`, `~/.cursor/commands/`, and `~/.gemini/commands/`.
- On macOS, active Orca profiles under `~/Library/Application Support/orca/claude-profiles/` receive links to `LESSONS.md`, `agents`, `commands`, and `skills`, plus synced `settings.json` and `statusline-command.sh`.

## (c) Changing models in one place

Edit `~/.agents/models.md` and run `agent-kit models`. That command updates:

1. `~/.claude/agents/{lead,check,fix,scribe}.md` YAML frontmatter.
2. `~/.claude/settings.json` (`model`, `effortLevel`, `modelSettings`, and `env.CLAUDE_CODE_SUBAGENT_MODEL`) without touching your hooks or plugins.
3. `~/.codex/config.toml` when `daily` or `worker` uses `codex`.
4. Active macOS Orca profile `settings.json` copies.

## (d) User MCP servers and plugins

Register user-scoped MCP servers once:

| Server | Command |
|---|---|
| `playwright` | `claude mcp add --scope user playwright -- npx -y @playwright/mcp@latest` |
| `agent-browser` | `claude mcp add --scope user agent-browser -- agent-browser mcp` |
| `asana` (optional) | `claude mcp add --scope user --transport http asana https://mcp.asana.com/v2/mcp --client-id <ASANA_CLIENT_ID> --callback-port 8080` |

Recommended Claude plugins (`settings.template.json` pre-enables them): `frontend-design@claude-plugins-official`, `mattpocock-skills@claude-plugins-official`, and `diagram-design@diagram-design`.

## (e) Shell `PATH`, `heavy`, and safety guards

Place `machine/shell-profile-snippet.sh` at the bottom of `~/.zshrc` (macOS) or `~/.bashrc` (Linux) so `$HOME/.local/bin` stays ahead of `/opt/homebrew/bin` and `/usr/bin`.

`~/.local/bin/` holds:

- `agent-kit`: global CLI for setup, model sync, repo init, programme creation, role launch, and health checks.
- `heavy`: cross-platform CPU load guard (`heavy -- <command>` and `heavy --alone -- <command>`).
- `{git,docker,make,ssh,aws}`: guard wrappers active when `CODEX_GUARD=1`. They resolve the real binary dynamically on `PATH` and exit `77` (`REFUSED`) on forbidden destructive commands. Set `CODEX_FORBIDDEN_SSH_REGEX` in your shell environment to block SSH to staging or production hosts.

Run `agent-kit doctor` at any time to check every link, command, and guard.
