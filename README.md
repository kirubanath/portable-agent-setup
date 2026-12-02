# Portable agent setup (`v2.2.2`)

## What this is

An AI coding agent is a program that reads your code and changes it when you ask in plain words.
Claude Code, Codex, Cursor, and Gemini CLI are such programs.
Each program has its own settings, and none of them knows how you like to work.

This repository gives all of them one shared set of rules, prompts, and safety checks.
You install it one time on each computer. After that, each agent that you start follows the same rules.

It gives you four things:

1. **Rules.** Each agent reads your working rules and your lessons at the start of each chat.
2. **Prompts for jobs.** You type a short command such as `/session` or `/parent`, and the agent follows a written procedure for that job.
3. **A team for large work.** One chat makes the plan, a second chat runs the build, and helper agents write the code and check it.
4. **Safety tools.** Small programs stop dangerous commands and stop the computer from getting too many heavy jobs at one time.

Every file holds zero secrets and zero company-specific paths.

## Words used in this file

| Word | Meaning |
|---|---|
| Agent | An AI program that reads and changes code for you |
| Chat | One conversation with an agent. A chat forgets everything when it ends |
| Owner | You: the person who gives the goal and makes the decisions |
| Prompt | A text file that tells an agent how to do one job |
| Slash command | A short name that you type in a chat, such as `/session`. It tells the agent to read one prompt |
| Subagent | A helper agent that a chat starts for one small task. It reports back and then ends |
| Role | A named job in the team, such as `parent`, `build`, `lead`, or `worker` |
| Model | The AI that does the thinking. Large models are smarter and cost more. Small models are faster |
| `~/.agents/` | The folder in your home folder where the shared rules and prompts live after the install |
| `agent-kit` | The command-line program of this repository. It installs, checks, and starts things |
| Programme | One large piece of work with a plan and more than one phase. It has its own folder, `docs_<name>/` |
| Phase | One part of a programme that an agent can build and test by itself |
| Brief | The file `brief.md`. It tells the `build` chat which phases to run now |
| Ledger | The file `ledger.md`. The `build` chat writes its progress there |
| Worktree | A second copy of your repository on another Git branch, so that two agents do not edit the same files |
| Skill | A folder of instructions for one special task, such as making a PDF |
| Guard | A small program that refuses a dangerous command, such as `git push` from a worker |
| `heavy` | A small program that waits for free CPU and free memory before it starts a large build or test run |
| Orca | An optional desktop application that shows many agent chats in tabs. The setup works without it |

## What `agent-kit` is

`agent-kit` is one program with eight commands. You run it in a terminal.

| You want to | Command |
|---|---|
| Install or update the setup on this computer | `agent-kit setup --update` |
| Check that the install is healthy | `agent-kit doctor` |
| Apply a change that you made in the model table | `agent-kit models` |
| Add starter files to one of your repositories | `agent-kit init` |
| Make the folder for a new programme | `agent-kit programme <name>` |
| Start a chat for a role in this terminal | `agent-kit start <role>` |
| Start a chat for a role in a new tab | `agent-kit spawn <parent or build> docs_<name>` |
| Read how full the memory of this chat is | `agent-kit context` |

You do not need most of these commands each day. The agents run them for you.

## Install

Clone this repository first:

```bash
git clone git@github.com:kirubanath/portable-agent-setup.git ~/portable-agent-setup
cd ~/portable-agent-setup
```

- **Option A (recommended, let an agent install it):** open Claude Code, Cursor, Codex, or Gemini CLI in this folder and send:
  `Read README.md and run the section "For agents: install protocol" to set up my computer.`
- **Option B (two commands by hand):**
  ```bash
  bash ./bin/agent-kit setup --update
  ~/.local/bin/agent-kit doctor
  ```

`setup` never removes one of your files. A file that is in its way moves to `~/.agents/.backup/`.
`doctor` prints one line for each check. The install is good when the last line is `All checks passed.`
Open a new chat after the install. A chat reads the rules only when it starts.

## Which command do I type

| Your work | Type this in a chat | What occurs |
|---|---|---|
| A question, a bug, or a small change | `/session` and then your request | One chat does the work with you |
| One planned piece of work that is in a file | `/phase` and the path of the file | The chat tells you its plan, waits for your go, then builds and tests |
| A large feature with more than one part | `/parent` | A planning chat makes the plan with you, then a team builds it |
| A check of finished work | `/acceptance` | The chat tests the product and fixes small defects |
| The chat is long and slow | `/handover` | The chat writes its state to files and a new chat continues |
| The large feature is complete | `/close` | The chats stop everything that they started |

You can also give an agent your own instructions with no slash command. The rules from `~/.agents/` still apply.

## Your first programme, step by step

Use a programme when the work has more than one part. This is the full flow.

```mermaid
flowchart TB
  You([You]) -->|goal and decisions| Parent[parent chat makes the plan]
  Parent -->|writes| Docs[(docs folder: plan, phase files, brief)]
  Docs -->|read by| Build[build chat runs the brief]
  Build -->|one for each phase| Lead[lead splits the phase into parts]
  Lead -->|one recipe for each part| Worker[workers write the code]
  Worker -->|report| Lead
  Lead -->|finished branch| Check[check audits the diff]
  Check -->|verdict| Build
  Build -->|progress| Ledger[(ledger file)]
  Ledger -->|read by| Parent
  Parent -->|status and next step| You
```

1. Open a terminal in the Git repository that the work is for.
2. Do this one time for each repository: run `agent-kit init`. Then write the real test and lint commands of the repository into the new `AGENTS.md`. The agents read these commands.
3. Open a chat and type `/session start a new programme for <your feature>`. The chat makes the folder `docs_<name>/` and starts a `parent` chat. In Orca the `parent` chat opens in a new tab. Without Orca, the chat prints one command for you to run in a new terminal.
4. Tell the `parent` chat your goal in plain words. Give it each specification or note that you have.
5. The `parent` chat first tells you what exists today and what the goal is. It makes no proposal yet. Tell it what is wrong until the story is right.
6. Then it asks you one decision at a time, each with a recommendation. Then it shows you the full plan.
7. After you agree, it writes the plan and one file for each phase into `docs_<name>/`. It also writes `brief.md` and starts the `build` chat.
8. The `build` chat works with no questions. It starts one `lead` for each phase. Each `lead` starts `worker` agents that write the code. A `check` agent audits each finished phase.
9. The `build` chat pushes a branch only when the **Push** line in `brief.md` allows it. In the other case it writes `READY` in `ledger.md` and you decide.
10. Open `docs_<name>/Progress/progress.html` in a browser to see the status at any time. Ask the `parent` chat when you want a change.
11. Type `/close` in the `parent` chat when the work is complete.

The folder `docs_<name>/` is the memory of the programme. A new chat reads it and continues, so no chat needs to stay open.

## Add a skill

A skill has one home: `~/.agents/skills/<name>/`. Claude Code reads `~/.claude/skills/`, so each skill needs a link there. Gemini CLI reads the home folder through one link.

1. Install the skill into `~/.agents/skills/<name>/` (for example with `npx skills add <source>`), or write `SKILL.md` there.
2. Run `agent-kit setup --update`. It makes the link in `~/.claude/skills/` for each skill that has none.
3. Run `agent-kit doctor`. It fails while a skill has no link.
4. Open a new chat. A chat reads the skill list only when it starts.
5. To have the skill on each of your computers, copy its folder into `personal/skills/` of this repository and add a row to `personal/skills/SKILLS.md`.

Never put a real skill folder in `~/.claude/skills/`. A second copy changes without the first.

## The `daily` row and the `/model` command

The file `~/.agents/models.md` has a table with one row for each role. Each row names the model for that role.
The row `daily` is the model that a new chat uses when you start it with no other instruction.

`agent-kit models` and `agent-kit setup` copy the `daily` row into the settings of Claude Code.
Thus a model that you select with `/model` in a chat stays only until one of these two commands runs again.
To change the model of your new chats permanently, change the `daily` row and run `agent-kit models`.

## If you are an agent that reads this file

- To install this setup, follow section 8, "For agents: install protocol".
- To do work in a repository that has this setup, read `~/.agents/prompts/README.md`. It lists each prompt and tells you when to read it.
- To start another agent, read `~/.agents/models.md` for its model and `~/.agents/runners.md` for the start command.
- To change this repository, follow `AGENTS.md` in its root.

The sections below are the reference.

---

## 1. System architecture: one `~/.agents/` home across every tool

`~/.agents/` itself is a normal directory (not a Git repository) so tools can store local caches or virtual environments inside it safely.
`agent-kit setup` creates direct symlinks from `~/.agents/` into `personal/` so any rule, lesson, model, or prompt edit shows immediately in `git diff`.

```mermaid
flowchart TB
  Repo[portable-agent-setup repo] -->|direct symlinks| Home[~/.agents global home]
  Home --> Startup[Loaded at startup: WORKING-STYLE + LESSONS + machine.md]
  Home --> OnDemand[0 startup tokens: prompts + models.md + runners.md + roles + docs_template]
  Startup --> Claude[Claude Code]
  Startup --> Orca[Orca Claude profiles]
  Startup --> Codex[Codex CLI and App]
  Startup --> Cursor[Cursor IDE]
  Startup --> Gemini[Gemini CLI]
  OnDemand -->|7 slash commands| Slash[session parent build phase handover close acceptance]
  OnDemand -->|CLI launcher| Kit[agent-kit start / spawn / programme / models / doctor]
```

### Startup context vs on-demand files

| Layer | Files | Tokens at session start |
|---|---|---|
| Always loaded | `WORKING-STYLE.md`, `LESSONS.md`, local `machine.md`, and 2-line headers of 58 skills | Compact (~7k tokens) |
| Loaded only when invoked | `prompts/` (8 entries, 8 shared guides, 7 companions), `models.md`, `runners.md`, `roles/`, `docs_template/` | **0 tokens** |
| Slash command macros | `~/.claude/commands/`, `~/.cursor/commands/`, `~/.gemini/commands/` | **0 tokens** until typed |

---

## 2. Role topology: how every chat, peer, and subagent interacts

Long chats lose sharpness when they mix planning, large code reads, coding, and auditing in one context window.
This setup separates thinking, orchestration, phase management, coding, auditing, fixing, and document editing across ten roles (`~/.agents/prompts/shared/team.md`).
Files on disk (`docs_<name>/` and `tasks/`), never chat history, hold the durable memory.

```mermaid
flowchart TB
  Owner([Owner]) <--> Daily[Daily chat: /session /phase /acceptance]
  Owner <--> Parent[parent chat: plans in 2 passes]
  Parent <-->|checks load, CI, PRs, merges| PeerParent[peer parent chats on machine]
  Parent <-->|brief.md down, ledger.md STATE up| Build[build chat: runs brief until done]
  Build <-->|6-item brief down, report or STATE.md up| Lead[phase lead: 1 phase in 1 worktree]
  Lead <-->|7-block recipe + pass lines| Worker[code workers: owned files only]
  Daily --> Scribe[scribe: safe Edit + HTML check]
  Daily --> Helper[helper: reads >200 lines, <=150w back]
  Daily --> Check[check: cold diff + claims audit]
  Parent --> Scribe
  Parent --> Helper
  Parent --> Check
  Build --> Check
  Build --> Fix[fix: surgical pass-line repair]
  Build --> Scribe
  Build --> Helper
  Lead --> Fix
  Lead --> Check
  Lead --> Helper
```

### Complete role matrix

| Role | Default model (`models.md`) | Interacts with | Owns | Never does |
|---|---|---|---|---|
| `session` / `phase` / `acceptance` | `daily` (`sonnet` `high`) | Owner, `helper`, `scribe`, `check`, `fix`, spawns `parent` | Daily tasks, standalone phases, acceptance sweeps | Leaves open browsers or uses `git stash` |
| `parent` | `parent` (`fable` `medium`) | Owner, peer `parent`s, successor `parent`, `build`, `scribe`, `helper`, `check` | Two-pass plans, `phases/*.md`, `brief.md`, `Progress/*.html` | Writes code or edits files directly |
| `build` | `build` (`opus` `high`) | `parent`, peer runs, successor `build`, `lead`, `check`, `fix`, `scribe`, `helper` | Runs `brief.md` until empty, runs `check`, opens draft PRs | Writes code or reads large source files |
| `lead` / `lead_high` | `sonnet` `high` (`opus` `high`) | `build`, sibling `lead`s, fresh `lead`, `worker`, `fix`, `check`, `helper` | Splits one phase into recipes in one worktree, checks pass lines | Rewrites phase plan, hand-edits code, or pushes |
| `worker` | `worker` (`sonnet` `high`) | `lead` | Implements one small recipe inside owned files | Edits outside recipe, pushes, stashes, or deploys |
| `check` | `check` (`opus` `high`) | Called by `build`, `lead`, `parent`, `session`, `phase`, `acceptance` | Cold audit of `{diff, report, pass lines}` (`PASS`, `PASS WITH NOTES`, or `FAIL`) | Reads chat history or edits files |
| `fix` | `fix` (`opus` `medium`) | Called by `lead`, `build`, `session`, `phase`, `acceptance` | Smallest fix inside named files after a failed part or check | Expands scope, pushes, or switches branches |
| `scribe` | `scribe` (`sonnet` `medium`) | Called by `parent`, `build`, `session`, `phase`, `acceptance` | Exact `Edit`-only updates to docs and HTML (`html.parser` check) | Makes product decisions or runs write scripts |
| `helper` | `helper` (`sonnet` `medium`) | Called by any chat or `lead` | Reads files over 200 lines, searches code, returns <=150 words | Edits code or opens browser sessions |

---

## 3. Automatic handover and continuity loop

`statusline-command.sh` writes each session's live context percentage (`pid-<pid>.json`, `pane-<key>.json`, `tmux-<pane>.json`, and `session-<id>.json`) under `~/.agents/.runtime/context/` on every turn.
Any concurrent top-level chat calls `agent-kit context` to read **its own** context usage without colliding with sibling chats.
A subagent has no status line. A `lead` that runs as a subagent of `build` therefore counts turns and compactions, because `agent-kit context` would give it the figure of the `build` chat.

```mermaid
flowchart LR
  Turn[Every turn] --> Hook[statusline-command.sh writes context JSON]
  Hook --> ReadCtx[Chat checks agent-kit context]
  ReadCtx -->|lead after 35 turns or 1 compaction| LeadHand[Update phases/n/STATE.md and return NEEDS_FRESH_LEAD]
  LeadHand --> FreshLead[build starts fresh lead from STATE.md]
  ReadCtx -->|build >= 65% ctx or 100 turns| AutoBuild[Stop leads to STATE.md + rewrite ledger.md STATE]
  AutoBuild --> SpawnBuild[agent-kit spawn build opens successor tab]
  SpawnBuild --> Adopt[Successor runs 4-step adoption and continues brief.md]
  ReadCtx -->|parent >= 65% ctx or 60 turns| SemiParent[Checkpoint README.md + steps.html and spawn on owner go]
```

- **`lead` (after about 35 turns or 1 compaction):** finishes the active part, updates `docs_<name>/phases/<n>/STATE.md`, and closes workers and browsers. Then it returns `NEEDS_FRESH_LEAD` so `build` starts a fresh `lead`. A `lead` that runs as its own top-level chat uses `>= 35%` context.
- **`build` (at `>= 65%` context, 1 compaction, or ~100 turns):** finishes the current landing, parks active `lead`s into `STATE.md`, and rewrites `docs_<name>/ledger.md` `STATE`. It calls `agent-kit spawn build` without asking the owner, checks the new Orca screen once after 3 seconds, and stops. The successor logs adoption, notifies `parent`, and continues `brief.md` immediately (with a 1-retry loop guard on failure).
- **`parent` (at `>= 65%` context, 1 compaction, or ~60 turns):** notifies the owner, writes the checkpoint through `scribe`, and spawns `parent-<N+1>` on the owner's word (or immediately on `/handover`).
- **`/close` (`close.md`):** stops all leads and workers, removes merged temporary worktrees, stops temporary lanes, closes all browsers, writes final `ledger.md` and `README.md` states, and leaves zero processes running.

---

## 4. Two-mode model routing (`~/.agents/models.md` and `~/.agents/runners.md`)

```mermaid
flowchart LR
  Trigger[Prompt invoked] --> How{How was it started?}
  How -->|Mode 1: owner types /parent /build /session in open chat| Keep[Run immediately on current chat model]
  How -->|Mode 2: agent starts child chat, successor, or subagent| Table[Read ~/.agents/models.md + runners.md]
  Table --> ClaudeRun[claude --model ... or Agent tool]
  Table --> CodexRun[codex exec / codex -m ...]
  Table --> GeminiRun[gemini -m ...]
```

1. **Mode 1 (direct slash command or attached prompt):** typing `/session`, `/parent`, `/build`, `/phase`, `/handover`, `/close`, or `/acceptance` in any open chat runs on the current chat model immediately. It never rejects or restarts itself.
2. **Mode 2 (starting another session or subagent):** read `~/.agents/models.md` and `~/.agents/runners.md` before starting any child chat, successor, `lead`, `worker`, or specialist (`check`, `fix`, `scribe`, `helper`). Or run `agent-kit start` or `agent-kit spawn`.

---

## 5. Daily usage: slash commands and `agent-kit` CLI

### Inside any open chat (zero per-project setup needed)

Type `/session`, `/parent`, `/build`, `/phase`, `/handover`, `/close`, or `/acceptance` directly in Claude Code, Cursor, or Gemini CLI (or attach `@~/.agents/prompts/<name>.md` in Codex).

### From any terminal (`agent-kit`)

| Command | What it does |
|---|---|
| `agent-kit setup [--update] [--dry-run]` | Links `~/.agents/`, installs 58 skills, 7 slash commands, tool bridges, `heavy`, and safety guards |
| `agent-kit models [--dry-run]` | Reads `~/.agents/models.md` and updates `~/.claude/agents/*.md`, `~/.claude/settings.json`, `~/.codex/config.toml`, and Orca profiles |
| `agent-kit init [folder]` | Scaffolds optional starter `AGENTS.md`, `CLAUDE.md`, and `tasks/` in a repository with repo and base branch pre-filled |
| `agent-kit programme <name> [--start]` | Copies `~/.agents/docs_template/` to `./docs_<name>/` and optionally starts `parent` |
| `agent-kit start <role> [target] [--print]` | Starts `session`, `parent`, `build`, `phase`, `acceptance`, `lead`, or `worker` on its `models.md` model |
| `agent-kit spawn <parent\|build> <docs_dir> [opts]` | Spawns a background child or successor chat in Orca (prints the handle and the screen after 3 seconds) or `tmux`. With neither, prints `NOT SPAWNED mode=manual` and the start command |
| `agent-kit context [--session-id ID]` | Prints this session's own live `used_percentage` for concurrent-safe automatic handover |
| `agent-kit doctor [--home DIR]` | Runs all 11 health checks across links, commands, guards, `heavy`, placeholders, tools, `programme`, agent definitions, and skill links |

---

## 6. How to check and audit the setup

Run the built-in health check at any time:

```bash
agent-kit doctor
```

`agent-kit doctor` checks eleven invariants and exits `0` only when all eleven pass:

1. Core `~/.agents/` symlinks, slash commands (`~/.claude`, `~/.cursor`, `~/.gemini`), and tool bridges exist.
2. Zero broken symlinks exist across kit-managed folders.
3. Safety guard check: `CODEX_GUARD=1 docker system prune --dry-run` prints `REFUSED` and exits `77`.
4. Git passthrough check: `~/.local/bin/git --version` resolves the real Git binary cleanly without wrapper recursion and exits `0`.
5. CPU load guard check: `heavy --alone -- true` exits `0` and leaves no file in its state folder (`HEAVY_STATE_DIR`, default `/tmp/agent-kit-heavy-<uid>`).
6. Zero raw `<PLACEHOLDER>` tags remain in active config files or guard scripts.
7. Second guard check: `CODEX_GUARD=1 git push --dry-run` prints `REFUSED` and exits `77`.
8. `python3`, `jq`, and `git` are on `PATH`.
9. `agent-kit programme` makes a real folder in a scratch folder and leaves `personal/docs_template/` unchanged.
10. Each Claude agent definition in `~/.claude/agents/` matches its role file. A role of the `claude` family with no definition fails.
11. Each skill folder in `~/.agents/skills/` has a link in `~/.claude/skills/`, and no two skill folders have the same `name`.

`doctor` also prints `[WARN]` (no failure) when `~/.local/bin` is not first on `PATH` or when Codex does not set `CODEX_GUARD`.

To check Simplified Technical English compliance on any edited Markdown file:

```bash
python3 ~/.agents/skills/asd-ste100/scripts/ste-lint.py <path-to-file.md>
```

---

## 7. How to change and extend the setup

- **Switch models or route workers to Codex or Gemini:** edit one row in `~/.agents/models.md` (which points directly to `personal/models.md`) and run `agent-kit models`. For example, changing the `worker` row from `claude | claude-sonnet-5-5 | sonnet | high` to `codex | gpt-6.1-sol | gpt-6.1-sol | xhigh` routes all recipe workers to Codex immediately.
- **Edit global working rules, lessons, or prompts:** edit files directly under `~/.agents/WORKING-STYLE.md`, `~/.agents/LESSONS.md`, `~/.agents/prompts/`, or `~/.agents/roles/`. Because they are symlinks into `~/portable-agent-setup/personal/`, run `git -C ~/portable-agent-setup diff`, lint with `ste-lint.py`, and commit.
- **Override a prompt in one specific repository:** place `./prompts/<name>.md` in that repository. Every slash command and `agent-kit start` prefers `./prompts/<name>.md` over `~/.agents/prompts/<name>.md` when present.
- **Add or update a domain skill:** add `personal/skills/<skill-name>/SKILL.md`, add one row to `personal/skills/SKILLS.md`, and run `agent-kit setup --update`. `rsync` keeps existing `.venv` folders inside skills intact.
- **Block SSH to staging or production hosts in worker shells:** export `CODEX_FORBIDDEN_SSH_REGEX="prod|staging"` in your shell profile (`~/.zshrc` or `~/.bashrc`).

---

## 8. For agents: install protocol

Follow these five steps in order when the owner asks you to set up this repository on a computer or project. Never read or print tokens, keys, or `.env` files.

### Step 1: Inspect the computer and run a dry-run preview

1. Run `uname -s`, `hostname -s`, and read CPU core count (`sysctl -n hw.ncpu` on Darwin, `nproc` on Linux).
2. Check which tools from `machine/MACHINE.md` section (a) exist on `PATH`.
3. Run `bash ./bin/agent-kit setup --dry-run` and summarize for the owner what already exists and what `setup` will link or create.

### Step 2: Check missing packages

1. Ask one standalone question with a clear recommendation before installing any missing system packages (`jq`, `rg`, `gh`, `uv`, `agent-browser`, `claude`, `codex`). Skip `earlyoom` on macOS.

### Step 3: Apply `agent-kit setup` and shell `PATH`

1. Run `bash ./bin/agent-kit setup --update`. `setup` never removes a real file or folder of the owner. A real file where a kit link must go moves to `~/.agents/.backup/<timestamp>/` first (for example an own `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, or `~/.gemini/skills/`). Each changed settings file gets a `.agent-kit.bak` copy beside it. Tell the owner each `backup` line that the command prints. (The command preserves existing `~/.claude/settings.json` hooks/plugins, `~/.codex/config.toml` MCPs, and skill `.venv` directories while wiring `~/.agents/`, 58 skills, 7 slash commands, Orca profiles, guards, and `models.md`).
2. Ensure the snippet from `machine/shell-profile-snippet.sh` sits at the bottom of `~/.zshrc` (macOS) or `~/.bashrc` (Linux) so `$HOME/.local/bin` precedes `/opt/homebrew/bin` and `/usr/bin`.
3. Register `playwright` and `agent-browser` user MCP servers from `machine/MACHINE.md` section (d) when not already registered.

### Step 4: Scaffold a repository (only when requested)

1. Run `agent-kit init <folder>` and fill `<INSTALL_CMD>`, `<DEV_CMD>`, `<TYPECHECK_CMD>`, `<LINT_CMD>`, `<TEST_SINGLE_CMD>`, and `<FULL_GATE_CMD>` in `<folder>/AGENTS.md` from real repository files.

### Step 5: Prove setup before reporting done

1. Run `agent-kit doctor` and report every `[PASS]`, `[WARN]`, and `[FAIL]` line to the owner.

---

## Repository layout

| Path | Contents |
|---|---|
| `bin/agent-kit` | Global CLI (`setup`, `models`, `init`, `programme`, `start`, `spawn`, `context`, `doctor`) |
| `install.sh` | Backwards-compatible wrapper delegating to `bin/agent-kit` |
| `personal/WORKING-STYLE.md` | Vendor-neutral global working rules bridged to Claude, Codex, Cursor, and Gemini |
| `personal/LESSONS.md` | 111 cross-project engineering and orchestration lessons |
| `personal/models.md` | Single role-to-model table (`daily`, `parent`, `build`, `lead`, `lead_high`, `worker`, `fix`, `check`, `scribe`, `helper`) |
| `personal/runners.md` | Exact CLI and subagent invocation rules for Claude, Codex, Gemini, and Orca |
| `personal/roles/` | Role bodies (`lead.md`, `check.md`, `fix.md`, `scribe.md`, `worker.md`, `helper.md`) compiled by `agent-kit models` into `~/.claude/agents/`. Run `agent-kit models` after each edit of a role file |
| `personal/prompts/` | 8 entry contracts, 8 `shared/` guides (`team.md`, `planning.md`, `recipes.md`, `build-rules.md`, `verification.md`, `review-summary.md`, `debugging.md`, `worktrees.md`), 7 `companions/`, and 6 worked `examples/` |
| `personal/docs_template/` | Programme memory template (`README.md`, `TODAY.md`, `brief.md`, `ledger.md`, `plan.md`, `Progress/`, `owner/`) |
| `personal/skills/` | 58 reusable domain skills and `SKILLS.md` catalogue |
| `machine/` | `MACHINE.md`, `DEV-MACHINE.md`, cross-platform `bin/heavy` (waits for free CPU and for free memory above `HEAVY_MEM_FLOOR_GB`, default 4), Claude/Codex/Cursor templates, statusline context tracker, and safety guards |
| `project/` | Optional repo starter templates (`AGENTS.template.md`, `CLAUDE.template.md`, `tasks/`) |
