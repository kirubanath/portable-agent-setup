# Machine setup

Do this one time per computer. It sets up Claude Code, Codex, the browser tools and the safety guards.
Replace every `<PLACEHOLDER>` with your own value. Never put a token in this kit.

## (a) Tools

| Tool | Version here | Used for | Install |
|---|---|---|---|
| claude | 2.1.332 | The main agent chat | `curl -fsSL https://claude.ai/install.sh \| bash` |
| codex | 0.167.1 | Worker agent that writes code | `npm i -g @openai/codex` |
| orca | 1.4.232 | Desktop app that runs agent terminals and worktrees | Install the Orca desktop app from its vendor |
| agent-browser | 0.36.0 | Browser tests, screenshots, also an MCP server | `npm i -g agent-browser` then `agent-browser install` |
| node | 24.22.0 | Runs npx tools and MCP servers | `https://nodejs.org` or a version manager |
| npm | 11.19.1 | Installs the tools above | Comes with node |
| gh | 2.102.0 | Pull requests and GitHub from the shell | `sudo apt install gh` |
| git | 2.43.0 | Version control | `sudo apt install git` |
| python3 | 3.12.3 | Scripts and the STE linter. Use a `.venv` per project | `sudo apt install python3 python3-venv` |
| go | 1.27.3 | Only if the product code is Go | `https://go.dev/dl` |
| docker | 29.9.1 | Local lanes and images | `https://docs.docker.com/engine/install` |
| jq | 1.7 | The status line and JSON checks | `sudo apt install jq` |
| rg | 14.1.0 | Fast search | `sudo apt install ripgrep` |
| ccusage | 20.0.19 | Token and cost report | `npm i -g ccusage` |
| uv | 0.13.1 | Python installs and tools | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| earlyoom | present | Kills the biggest job before memory runs out | `sudo apt install earlyoom` |

## (b) MCP servers

Run these once. They go to the user scope, so every project sees them.

| Server | Command |
|---|---|
| playwright | `claude mcp add --scope user playwright -- npx -y @playwright/mcp@latest` |
| agent-browser | `claude mcp add --scope user agent-browser -- agent-browser mcp` |
| asana (optional) | `claude mcp add --scope user --transport http asana https://mcp.asana.com/v2/mcp --client-id <ASANA_CLIENT_ID> --callback-port 8080` |

- playwright and agent-browser need no sign-in.
- asana: start `claude`, type `/mcp`, pick asana, choose Authenticate and finish the login in the browser. Keep the OAuth client id and secret in a private file, never in the kit.
- `ENABLE_CLAUDEAI_MCP_SERVERS=false` in the settings turns off the connectors that the claude.ai account adds on its own.

## (c) Plugins

Add each marketplace once, then install the plugin. Type these inside `claude`.

| Plugin | Marketplace and install | What it gives |
|---|---|---|
| frontend-design | `/plugin marketplace add anthropics/claude-plugins-official` then `/plugin install frontend-design@claude-plugins-official` | Design guidance for new UI |
| mattpocock-skills | same marketplace, `/plugin install mattpocock-skills@claude-plugins-official` | Skills for diagnosis, TDD, review, grilling, research |
| diagram-design | `/plugin marketplace add cathrynlavery/diagram-design` then `/plugin install diagram-design@diagram-design` | Branded diagrams as HTML, SVG, PNG |
| slack | `/plugin marketplace add slackapi/slack-skills-plugin` then `/plugin install slack@slack` | Slack skills and the Slack MCP tools. Sign in with `/mcp` |
| cc-plugin-you-should-know | Built in. The settings only switch it on | A built-in tips plugin |

The template already lists these plugins and the diagram-design marketplace, so Claude offers to install them on first start. Add the slack marketplace by hand with the command in the table.

## (d) Settings explained

Copy `claude/settings.template.json` to `~/.claude/settings.json`.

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
| `hooks` | One hook for each of 13 events (SessionStart, UserPromptSubmit, Stop, StopFailure, SubagentStart, SubagentStop, TeammateIdle, PreToolUse, PostToolUse, PostToolUseFailure, PermissionRequest, PostCompact, SessionEnd). Each one calls the Orca hook script if it exists, else does nothing. Orca reads these to show agent state. Orca rewrites them itself, so skip them if you do not use Orca |

Other files:
- `claude/statusline-command.sh` : shows `[model] ctx N% effort X`. It also passes the data on to Orca if Orca exists. Needs `jq`.
- `claude/project-settings.template.json` : goes to `<WORKSPACE>/.claude/settings.json`. It starts with no rules. Add the rules your project needs.
- `shell-profile-snippet.sh` : adds `~/.local/bin` first on the path, a UTF-8 locale, and optional desktop and Asana lines.

## (e) Codex

Copy `codex/config.template.toml` to `~/.codex/config.toml`, `codex/AGENTS.md` to `~/.codex/AGENTS.md` and `codex/hooks.json` to `~/.codex/hooks.json`.

What the config does:
- Runs with no sandbox (`danger-full-access`) and never asks for approval. The guard below stops the common forms of the risky commands only.
- Model `gpt-6.1-sol` at xhigh effort. Subagents use the same model.
- `check_for_update_on_startup = false` stops the "Update available" screen from blocking a worker. Keep this line.
- Memories on. Hooks on. `[shell_environment_policy.set]` sets `CODEX_GUARD=1` in every Codex shell.
- `hooks.json` reports Codex state to Orca on 9 events. It does nothing outside Orca.
- `AGENTS.md` holds the same working-style rules as the Claude global file, plus the subagent model rule.

The guard has two layers. Both refuse with exit code 77 or "forbidden":
1. Rules: copy `codex/guards/guard.rules` to `~/.codex/rules/guard.rules`. Forbids `git push`, `git stash`, `gh pr merge`, `glab`, `ssh` to production or staging, `aws ssm`, Docker volume and system prune, `make teardown` and `make db-reset`.
2. Wrappers: copy `codex/guards/{git,docker,make,ssh,aws}` to `~/.local/bin` and `chmod +x` them. Each one checks `CODEX_GUARD=1` and otherwise runs the real tool. `git` refuses `push` and `stash`. `docker` refuses `volume rm`, `volume prune`, `system prune` and `push` as the first words only. `make` refuses `teardown`, `db-reset`, `migrate` and `deploy*`. `ssh` refuses the two hosts. `aws` refuses `ssm`. No wrapper exists for `gh pr merge` or `glab`. The guard stops the common forms only, for example not `docker image push`. They only work when `~/.local/bin` comes before `/usr/bin` on the path.

Replace `<PROD_HOST>` and `<STAGING_HOST>` in `guard.rules` and in `guards/ssh`. Each wrapper resolves the real binary dynamically on `PATH` (skipping its own folder), so the same wrapper works on macOS and Linux.
Test it: `CODEX_GUARD=1 git push` must print REFUSED and exit 77.
