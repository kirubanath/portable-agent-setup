# Portable agent setup

This repository holds a complete way of working with AI coding agents on macOS and Linux. It packs personal rules, 111 cross-project lessons, 58 skills, 4 subagent roles, project prompt contracts, and machine safety guards into one installer. It holds no secret and no company data.

## Quick start with an agent

Anyone can install this setup by pointing an AI coding agent (Claude Code, Cursor, or Codex) at this `README.md`. Clone the repository first, then send one of these prompts to your agent:

- New computer setup: `Read README.md in this repository and follow the section "For agents: install protocol" to install the personal and machine layers on my computer.`
- New project setup: `Read README.md in this repository and follow the section "For agents: install protocol" to install the project layer into <folder>.`

## The idea in one picture

A few long-lived chats think and decide. Cheap workers write the code. An independent check inspects every change before it lands. A folder on disk holds the memory, not the chat.

```mermaid
flowchart LR
  owner([Owner]) --> parent[Planning chat]
  parent --> folder[(Programme folder)]
  folder --> build[Build chat]
  build --> lead[Phase lead]
  lead --> worker[Code workers]
  worker --> lead
  lead --> check[Independent check]
  check --> build
  build --> pr([Draft pull request])
  pr --> owner
```

| Role | Does | Never does |
|---|---|---|
| Planning chat | Plans and decides with the owner. Writes the phases | Writes code |
| Build chat | Starts one lead for each phase. Lands each phase | Reads large files |
| Phase lead | Splits a phase into small recipes. Checks each part | Writes the phase |
| Code worker | Writes the code for one recipe | Pushes or deploys |
| Independent check | Gives one verdict on a change | Reads the history |

## Three layers

Each layer installs into a different place, so each layer has its own command.

```mermaid
flowchart TB
  kit[This kit] --> personal[personal: goes with you everywhere]
  kit --> machine[machine: one time for each computer]
  kit --> project[project: one time for each project]
  personal --> home1[(Home folder: rules, skills, agent roles)]
  machine --> home2[(Home folder: Claude, Codex, Cursor, guards)]
  project --> proj[(Project folder: prompts, templates, task files)]
```

| Folder | What is in it | Start with |
|---|---|---|
| `personal/` | Working rules (`CLAUDE.md`), 111 lessons (`LESSONS.md`), 58 skills, 4 agent roles | `personal/CLAUDE.md` |
| `machine/` | Claude Code settings, status line, Cursor global rule, Codex config and worker guards, tool list, MCP servers, plugins, and `machine/DEV-MACHINE.md` | `machine/MACHINE.md` |
| `project/` | Prompt contracts, shared guides, programme folder template, task files, worked examples, starter `AGENTS.md` | `project/HOW-IT-WORKS.md` |

## Manual install commands

`./install.sh` prints its plan by default. It writes files only when you pass `--apply`. By default it keeps any file that already exists. Pass `--update` to replace kit-owned files and skills.

```bash
chmod +x ./install.sh
./install.sh personal                   # show the plan
./install.sh personal --apply           # rules, lessons, skills, agent roles
./install.sh personal --update --apply  # refresh existing rules and skills from the kit
./install.sh machine --apply            # Claude, Codex, Cursor rule, status line, guards
./install.sh project ~/my-project --apply
```

To test safely without touching your home folder, add `--home /tmp/kit-test`. Remove `/tmp/kit-test` when finished.

## For agents: install protocol

Follow these six steps in order when the owner asks you to install this repository on a computer or into a project. Never print tokens, keys, or secret files in commands or chat.

### Step 1: Inspect the computer

1. Run `uname -s` and `hostname -s` to read the OS and computer name.
2. Read the CPU core count (`sysctl -n hw.ncpu` on Darwin, `nproc` on Linux).
3. Identify the active shell profile (`~/.zshrc` on macOS with zsh, `~/.bashrc` on Linux with bash).
4. Check which tools from `machine/MACHINE.md` section (a) are already on `PATH`.
5. Run `./install.sh personal` and `./install.sh machine` without `--apply` to see which files are new and which files already exist in `~/.claude`, `~/.codex`, `~/.cursor`, `~/.agents/skills`, and `~/.local/bin`.

### Step 2: Ask before overwriting existing config

1. Give the owner one short summary of what already exists and what the install will add or merge.
2. If `~/.claude/settings.json` or `~/.codex/config.toml` already exists, do not overwrite local MCP servers, local plugins, or Orca hook state blindly. Merge the kit settings into the existing file after the owner approves.
3. Ask one standalone question if you need approval to install missing system packages or replace existing rules.

### Step 3: Install the personal and machine layers

1. Install any missing required tools from `machine/MACHINE.md` section (a) (`jq`, `rg`, `gh`, `uv`, `agent-browser`, `claude`, `codex`). Skip `earlyoom` on macOS.
2. Run `./install.sh personal --apply` (add `--update` only if the owner asked to refresh existing kit files).
3. Run `./install.sh machine --apply` for a fresh computer. If `~/.claude/settings.json` or `~/.codex/config.toml` already existed, merge the settings from `machine/claude/settings.template.json` and `machine/codex/config.template.toml` while keeping the owner's local MCP servers, trusted project paths, and Orca hook hashes.
4. Create `~/artifacts` with a short `README.md` so `permissions.additionalDirectories` points to a real folder.
5. Register the user MCP servers from `machine/MACHINE.md` section (b) (`playwright` and `agent-browser`). Leave `asana` and `slack` optional unless the owner asks for them.

### Step 4: Configure the shell profile and replace placeholders

1. Add the lines from `machine/shell-profile-snippet.sh` at the very bottom of `~/.zshrc` or `~/.bashrc`, after Homebrew, conda, or version-manager setup, so `$HOME/.local/bin` stays first on `PATH`.
2. Replace `<MACHINE>` with the hostname and `<CORES>` with the core count in `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`.
3. In section 13 of `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`, set the 1-minute load start limit to `<CORES>` and the stop limit to `2 * <CORES>`. On macOS, replace `/tmp` with `/private/tmp` if needed.
4. In `~/.claude/settings.json`, replace `<GIT_HOST>`, `<ORG>`, and `<BASE_BRANCH>` with the owner's git host (`github.com`), GitHub username or org, and default branch (`main`), or remove unused entries.
5. In `~/.codex/rules/guard.rules` and `~/.local/bin/ssh`, replace `<PROD_HOST>` and `<STAGING_HOST>` with real host patterns if the owner has staging or production servers. If the owner has none yet, remove the placeholder `ssh` rule from `~/.codex/rules/guard.rules` so no raw `<PLACEHOLDER>` string remains.

### Step 5: Install the project layer (when requested)

1. Run `./install.sh project <folder> --apply`.
2. Inspect `<folder>` (`git remote -v`, default branch, package files, Makefile, test runner).
3. Fill `<PROJECT>`, `<WORKSPACE>`, `<REPO>`, `<REPO_PATH>`, and `<BASE_BRANCH>` in `<folder>/AGENTS.md` and `<folder>/prompts/shared/repos.md`.
4. List any remaining project placeholders (`<LANE_COMMAND>`, `<DEPLOY_PATH>`, `<TEST_ENV_FILE>`) for the owner if the repository does not define them yet.

### Step 6: Run verification before reporting done

Run all four checks and report the exact results to the owner:

1. Guard check: run `PATH="$HOME/.local/bin:$PATH" CODEX_GUARD=1 docker system prune --dry-run`. It must print `REFUSED` and exit with code `77`.
2. Passthrough check: run `PATH="$HOME/.local/bin:$PATH" git --version`. It must print the git version and exit with code `0`.
3. Symlink check: run `find "$HOME/.claude" "$HOME/.agents/skills" -type l ! -exec test -e {} \; -print`. It must return zero broken links.
4. Placeholder check: run `grep -rn '<[A-Z_]*>' "$HOME/.claude/CLAUDE.md" "$HOME/.claude/settings.json" "$HOME/.codex/AGENTS.md" "$HOME/.codex/config.toml" "$HOME/.codex/rules" "$HOME/.local/bin"`. It must return zero matches.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `<PROJECT>` `<WORKSPACE>` | The project name and the path of the planning workspace |
| `<REPO>` `<REPO_PATH>` `<BASE_BRANCH>` | The product code repository, its path, and its base branch |
| `<OTHER_REPO>` | A repository of another team |
| `<PROGRAMME>` | A programme folder, `docs_<name>` |
| `<MACHINE>` `<CORES>` | The computer name and its core count. The load limits come from the core count |
| `<DEPLOY_PATH>` | How a change ships to production |
| `<PROD_HOST>` `<STAGING_HOST>` | Hosts that a code worker must never reach |
| `<MIGRATIONS_PATH>` `<LANE_COMMAND>` | Where migrations live and the command that starts an isolated local database |
| `<TEST_CREDENTIAL>` `<TEST_ENV_FILE>` | The local test login and its file |

## What the kit does not hold

- No token, key, password, or sign-in file. Keep local keys in a `chmod 600` file outside git, such as `~/.secrets.env`.
- No company-specific repository path or private server name.
- Third-party skills are copies from the date in `CHANGELOG.md`. `personal/skills/SKILLS.md` lists the upstream source of each skill.

## Keep it current

When a project teaches a lesson that holds everywhere, add it to `personal/LESSONS.md`. When a prompt contract improves in a project, copy the general improvement back into `project/prompts/`. Run `python3 personal/skills/asd-ste100/scripts/ste-lint.py` on every edited markdown file, update `CHANGELOG.md`, and commit.
