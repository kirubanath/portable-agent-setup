# Machine setup

Do this one time per computer. It sets up Claude Code, Codex, Cursor, the browser tools and the safety guards.
Replace every `<PLACEHOLDER>` with your own value. Never put a token in this kit.

## (a) Tools

| Tool | Used for | macOS install | Linux install |
|---|---|---|---|
| claude | The main agent chat | `curl -fsSL https://claude.ai/install.sh \| bash` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| codex | Worker agent that writes code | `npm i -g @openai/codex` | `npm i -g @openai/codex` |
| cursor | Editor with global rule support | Install from `https://cursor.com` | Install from `https://cursor.com` |
| orca | Desktop app for agent terminals and worktrees | Install from the Orca vendor | Install from the Orca vendor |
| agent-browser | Browser tests, screenshots, MCP server | `npm i -g agent-browser` then `agent-browser install` | `npm i -g agent-browser` then `agent-browser install` |
| node and npm | Runs npx tools and MCP servers | `brew install node` | `https://nodejs.org` or a version manager |
| gh | Pull requests and GitHub from the shell | `brew install gh` | `sudo apt install gh` |
| git | Version control | `brew install git` | `sudo apt install git` |
| python3 | Scripts and the STE linter. Use a `.venv` per project | `brew install python` | `sudo apt install python3 python3-venv` |
| go | Only if the product code uses Go | `brew install go` | `https://go.dev/dl` |
| docker | Local lanes and images | `brew install --cask docker` | `https://docs.docker.com/engine/install` |
| jq | The status line and JSON checks | `brew install jq` | `sudo apt install jq` |
| rg | Fast search | `brew install ripgrep` | `sudo apt install ripgrep` |
| ccusage | Token and cost report | `npm i -g ccusage` | `npm i -g ccusage` |
| uv | Python installs and tools | `brew install uv` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| earlyoom | Linux only: stops the biggest job before memory runs out | Not needed on macOS | `sudo apt install earlyoom` |

## (b) MCP servers

Run these one time. They go to the user scope, so every project sees them.

| Server | Command |
|---|---|
| playwright | `claude mcp add --scope user playwright -- npx -y @playwright/mcp@latest` |
| agent-browser | `claude mcp add --scope user agent-browser -- agent-browser mcp` |
| asana (optional) | `claude mcp add --scope user --transport http asana https://mcp.asana.com/v2/mcp --client-id <ASANA_CLIENT_ID> --callback-port 8080` |

- playwright and agent-browser need no sign-in.
- asana: start `claude`, type `/mcp`, pick asana, choose Authenticate and finish the login in the browser. Keep the OAuth client id and secret in a private file, never in the kit.
- `ENABLE_CLAUDEAI_MCP_SERVERS=false` in the settings turns off the connectors that the claude.ai account adds on its own.

## (c) Plugins

Add each marketplace one time, then install the plugin. Type these inside `claude`.

| Plugin | Marketplace and install | What it gives |
|---|---|---|
| frontend-design | `/plugin marketplace add anthropics/claude-plugins-official` then `/plugin install frontend-design@claude-plugins-official` | Design guidance for new UI |
| mattpocock-skills | same marketplace, `/plugin install mattpocock-skills@claude-plugins-official` | Skills for diagnosis, TDD, review, grilling, research |
| diagram-design | `/plugin marketplace add cathrynlavery/diagram-design` then `/plugin install diagram-design@diagram-design` | Branded diagrams as HTML, SVG, PNG |
| slack | `/plugin marketplace add slackapi/slack-skills-plugin` then `/plugin install slack@slack` | Slack skills and the Slack MCP tools. Sign in with `/mcp` |
| cc-plugin-you-should-know | Built in. The settings only switch it on | A built-in tips plugin |

The template already lists these plugins and the diagram-design marketplace, so Claude offers to install them on first start. Add the slack marketplace by hand with the command in the table if you use Slack.

## (d) Claude Code, Cursor, and Orca settings

`./install.sh machine --apply` copies `claude/settings.template.json` to `~/.claude/settings.json` and installs `cursor/working-style.mdc` at `~/.cursor/rules/working-style.mdc`. On macOS, if Orca is present, the installer also links `LESSONS.md`, `agents`, and `skills` into each active Orca profile under `~/Library/Application Support/orca/claude-profiles/`.

| Setting | What it does |
|---|---|
| `model`, `effortLevel`, `modelSettings` | Default model is sonnet at xhigh effort. Per model overrides: fable high, opus high, sonnet medium |
| `env.CLAUDE_CODE_SUBAGENT_MODEL` | Every subagent runs on this model unless an agent file says otherwise |
| `env.ENABLE_CLAUDEAI_MCP_SERVERS` | `false` keeps account connectors out |
| `permissions.defaultMode` | `auto` lets a classifier approve safe actions |
| `permissions.additionalDirectories` | Extra folder the agent may use. `~/artifacts` holds local page sources |
| `permissions.allow` | Empty. Add rules for scripts you trust |
| `autoMode.environment` and `autoMode.allow` | Tells the auto classifier where the source control is and what is pre-approved. It allows feature branch pushes and draft pull requests. No push to `<BASE_BRANCH>`, no force push |
| `enabledPlugins`, `extraKnownMarketplaces` | The plugins in section (c) |
| `statusLine` | Runs `statusline-command.sh` to show model, context percent and effort |
| `cleanupPeriodDays` | Keeps old sessions for 3650 days |
| `idleCompaction` | `false`. No automatic compaction while idle |
| `agentPushNotifEnabled`, `theme`, `tui`, `verbose` | Notifications on, dark theme, default screen, quiet logs |
| `hooks` | One hook for each of 13 events. Each hook calls the Orca script if it exists, else does nothing. Orca rewrites these hooks itself, so skip them if you do not use Orca |

Other files:
- `claude/statusline-command.sh` : shows `[model] ctx N% effort X`. It also passes the data on to Orca if Orca exists. Needs `jq`.
- `claude/project-settings.template.json` : goes to `<WORKSPACE>/.claude/settings.json`. It starts with no rules. Add the rules your project needs.
- `cursor/working-style.mdc` : goes to `~/.cursor/rules/working-style.mdc` so Cursor loads `~/.claude/CLAUDE.md` and `~/.claude/LESSONS.md` in every workspace.
- `shell-profile-snippet.sh` : adds `~/.local/bin` first on the path and sets a UTF-8 locale (`en_US.UTF-8` on macOS, `C.UTF-8` on Linux). On macOS, place this block at the bottom of `~/.zshrc`, after Homebrew and conda setup, so `~/.local/bin` stays ahead of `/opt/homebrew/bin` and `/usr/bin`.

## (e) Codex and safety guards

`./install.sh machine --apply` copies `codex/config.template.toml` to `~/.codex/config.toml`, `codex/AGENTS.md` to `~/.codex/AGENTS.md`, `codex/hooks.json` to `~/.codex/hooks.json`, `codex/guards/guard.rules` to `~/.codex/rules/guard.rules`, and `codex/guards/{git,docker,make,ssh,aws}` to `~/.local/bin`.

What the config does:
- Runs with no sandbox (`danger-full-access`) and never asks for approval. The guard below stops the common forms of the risky commands.
- Model `gpt-6.1-sol` at xhigh effort. Subagents use the same model.
- `check_for_update_on_startup = false` stops the update screen from blocking a worker. Keep this line.
- Memories on. Hooks on. `[shell_environment_policy.set]` sets `CODEX_GUARD=1` in every Codex shell.
- `hooks.json` reports Codex state to Orca on 9 events. It does nothing outside Orca.
- `AGENTS.md` holds the same working-style rules as `~/.claude/CLAUDE.md`, plus the Codex subagent model rule.

The guard has two layers. Both refuse with exit code 77 or "forbidden":
1. Rules: `~/.codex/rules/guard.rules` forbids `git push`, `git stash`, `gh pr merge`, `glab`, `ssh` to production or staging, `aws ssm`, Docker volume and system prune, `make teardown` and `make db-reset`.
2. Wrappers: `~/.local/bin/{git,docker,make,ssh,aws}` check `CODEX_GUARD=1` and otherwise run the real tool. Each wrapper finds the real binary dynamically on `PATH` while skipping its own folder, so the same wrapper works on macOS and Linux. `git` refuses `push` and `stash`. `docker` refuses `volume rm`, `volume prune`, `system prune` and `push` as the first words. `make` refuses `teardown`, `db-reset`, `migrate` and `deploy*`. `ssh` checks `CODEX_FORBIDDEN_SSH_REGEX` or the edited host list. `aws` refuses `ssm`. The wrappers work only when `~/.local/bin` comes before `/opt/homebrew/bin` and `/usr/bin` on `PATH`.

Replace `<PROD_HOST>` and `<STAGING_HOST>` in `guard.rules` and in `~/.local/bin/ssh`, or remove the host rule if you have no remote staging or production servers.
Test the guard: `PATH="$HOME/.local/bin:$PATH" CODEX_GUARD=1 docker system prune --dry-run` must print `REFUSED` and exit `77`.
