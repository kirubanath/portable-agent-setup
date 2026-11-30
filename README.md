# Portable agent setup

This is my way of working with AI coding agents, packed so that I can use it on any computer and in any project. It holds the rules, the prompts, the agent roles, the skills and the settings. It holds no company detail and no secret.

## The idea in one picture

A few long-lived chats think and decide. Cheap workers write the code. An independent check looks at every change before it lands. A folder on disk is the memory, not the chat.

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

Each layer goes to a different place, so each has its own install command.

```mermaid
flowchart TB
  kit[This kit] --> personal[personal: goes with me everywhere]
  kit --> machine[machine: one time for each computer]
  kit --> project[project: one time for each project]
  personal --> home1[(Home folder: rules, skills, agent roles)]
  machine --> home2[(Home folder: settings, Codex guards)]
  project --> proj[(Project folder: prompts, templates, task files)]
```

| Folder | What is in it | Start with |
|---|---|---|
| `personal/` | My working rules (`CLAUDE.md`), 111 lessons (`LESSONS.md`), 58 skills, 4 agent roles | `personal/CLAUDE.md` |
| `machine/` | Claude Code settings, status line, Codex config and worker guards. Also holds the tool list, MCP servers, plugins and `machine/DEV-MACHINE.md` | `machine/MACHINE.md` |
| `project/` | The prompt contracts, the shared guides, the programme folder template, the task files, the starter `AGENTS.md` | `project/HOW-IT-WORKS.md` |

## Install

The installer shows its plan first. It copies only with `--apply`. By default it never replaces a file that is already there. Add `--update` to overwrite kit-owned files and skills.

```bash
./install.sh personal                   # show the plan
./install.sh personal --apply           # rules, lessons, skills, agent roles
./install.sh personal --update --apply  # refresh existing rules and skills from the kit
./install.sh machine --apply            # settings, status line, Codex config and guards
./install.sh project ~/my-project --apply
```

To try it safely, add `--home <test folder>`. The personal and machine layers go there. The project layer goes to the folder that you give. Use a new folder and remove it after the test. Your real home folder stays as it is.

## New computer: checklist

1. Install the tools in `machine/MACHINE.md`, section (a).
2. Run `./install.sh personal --apply` and `./install.sh machine --apply`.
3. Add the lines of `machine/shell-profile-snippet.sh` to your shell profile. `~/.local/bin` must come first on the path, or the guards do not work.
4. Add the MCP servers and the plugins: `machine/MACHINE.md`, sections (b) and (c). Sign in where a server needs it.
5. Fill the placeholders in `~/.claude/CLAUDE.md` (`<MACHINE>`, `<CORES>`) and in the guard files (`<PROD_HOST>`, `<STAGING_HOST>`).
6. Find the other placeholders: `grep -rn '<[A-Z_]*>' ~/.claude/settings.json ~/.codex ~/.claude/agents ~/.local/bin`. Fill each one.
7. Check it: start `claude` and type `/skills` and `/agents`. Then run `CODEX_GUARD=1 git push`. It must print REFUSED.

## New project: checklist

1. Run `./install.sh project <folder> --apply`.
2. Fill `AGENTS.md`: the repository table and the short document map.
3. Fill `prompts/shared/repos.md`: one card for each repository. It says how a change lands and ships.
4. Fill "Repository traps" in `prompts/shared/build-rules.md` as you find them.
5. Find what is left: `grep -rn '<[A-Z_]*>' AGENTS.md prompts`.
6. Read `prompts/examples/`: a filled brief, phase, recipe, state file and check verdict from one real phase.
7. Start work: attach `prompts/session.md` and say what you want. For big work, say "Start a new programme for <feature>". `prompts/commands.md` has the start lines.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `<PROJECT>` `<WORKSPACE>` | The project name. The path of the planning workspace |
| `<REPO>` `<REPO_PATH>` `<BASE_BRANCH>` | The product code repository, its path, its base branch |
| `<OTHER_REPO>` | A repository of another team |
| `<PROGRAMME>` | A programme folder, `docs_<name>` |
| `<MACHINE>` `<CORES>` | The computer name and its core count. The load limits come from the core count |
| `<DEPLOY_PATH>` | How a change gets to production |
| `<PROD_HOST>` `<STAGING_HOST>` | Hosts that a worker must never reach |
| `<MIGRATIONS_PATH>` `<LANE_COMMAND>` | Where migrations are. The command that starts a separate local database |
| `<TEST_CREDENTIAL>` `<TEST_ENV_FILE>` | The local test login and its file |

A few more appear one time each. Their meaning is clear from the line they are in.

## What the kit does not hold

- No token, key, password or sign-in file. Each tool asks you to sign in on the new computer.
- No project-specific helper. The prompts name a lane command, a login helper and some make targets. Each project supplies its own.
- Third-party skills are copies of the day this kit was made. `personal/skills/SKILLS.md` gives the source of each one, so you can update it.

## Keep it current

This folder is a git repository. When a project teaches a lesson that holds everywhere, add it to `personal/LESSONS.md`. When a prompt gets better in a project, copy the general part back to `project/prompts/`. Then commit, and note the change in `CHANGELOG.md`.

To make the zip again, commit first, then run `git archive --format=zip --prefix=portable-agent-setup/ -o ../portable-agent-setup.zip HEAD`
