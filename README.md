# Portable agent setup (`v2.2.0`)

This repository holds a complete, vendor-neutral system for working with AI coding agents on macOS and Linux.
It links one global `~/.agents/` home across Claude Code, Codex, Cursor, Gemini CLI, and Orca with zero prompt bloat at session start.
It includes one global model table (`~/.agents/models.md`), 111 lessons, 56 domain skills, 6 subagent roles, 23 prompt contracts and guides, `agent-kit`, and safety guards.
Every file holds zero secrets and zero company-specific paths, and every Markdown file passes Simplified Technical English linting (`ste-lint.py`) with zero violations.

## Quick start (with an agent or by hand)

Clone this repository first:

```bash
git clone git@github.com:kirubanath/portable-agent-setup.git ~/portable-agent-setup
cd ~/portable-agent-setup
```

- **Option A (recommended, let an agent install it):** open Claude Code, Cursor, Codex, or Gemini CLI in this folder and send:
  `Read README.md and run the section "For agents: install protocol" to set up my computer.`
- **Option B (manual CLI install in two commands):**
  ```bash
  bash ./bin/agent-kit setup --update
  ~/.local/bin/agent-kit doctor
  ```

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
| Always loaded | `WORKING-STYLE.md`, `LESSONS.md`, local `machine.md`, and 2-line headers of 56 skills | Compact (~7k tokens) |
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
| `agent-kit setup [--update] [--dry-run]` | Links `~/.agents/`, installs 56 skills, 7 slash commands, tool bridges, `heavy`, and safety guards |
| `agent-kit models [--dry-run]` | Reads `~/.agents/models.md` and updates `~/.claude/agents/*.md`, `~/.claude/settings.json`, `~/.codex/config.toml`, and Orca profiles |
| `agent-kit init [folder]` | Scaffolds optional starter `AGENTS.md`, `CLAUDE.md`, and `tasks/` in a repository with repo and base branch pre-filled |
| `agent-kit programme <name> [--start]` | Copies `~/.agents/docs_template/` to `./docs_<name>/` and optionally starts `parent` |
| `agent-kit start <role> [target] [--print]` | Starts `session`, `parent`, `build`, `phase`, `acceptance`, `lead`, or `worker` on its `models.md` model |
| `agent-kit spawn <parent\|build> <docs_dir> [opts]` | Spawns a background child or successor chat in Orca (prints the handle and the screen after 3 seconds) or `tmux`. With neither, prints `NOT SPAWNED mode=manual` and the start command |
| `agent-kit context [--session-id ID]` | Prints this session's own live `used_percentage` for concurrent-safe automatic handover |
| `agent-kit doctor [--home DIR]` | Runs all 10 health checks across links, commands, guards, `heavy`, placeholders, tools, `programme`, and agent definitions |

---

## 6. How to check and audit the setup

Run the built-in health check at any time:

```bash
agent-kit doctor
```

`agent-kit doctor` checks ten invariants and exits `0` only when all ten pass:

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

1. Run `bash ./bin/agent-kit setup --update`. `setup` never removes a real file or folder of the owner. A real file where a kit link must go moves to `~/.agents/.backup/<timestamp>/` first (for example an own `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, or `~/.gemini/skills/`). Each changed settings file gets a `.agent-kit.bak` copy beside it. Tell the owner each `backup` line that the command prints. (The command preserves existing `~/.claude/settings.json` hooks/plugins, `~/.codex/config.toml` MCPs, and skill `.venv` directories while wiring `~/.agents/`, 56 skills, 7 slash commands, Orca profiles, guards, and `models.md`).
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
| `personal/skills/` | 56 reusable domain skills and `SKILLS.md` catalogue |
| `machine/` | `MACHINE.md`, `DEV-MACHINE.md`, cross-platform `bin/heavy`, Claude/Codex/Cursor templates, statusline context tracker, and safety guards |
| `project/` | Optional repo starter templates (`AGENTS.template.md`, `CLAUDE.template.md`, `tasks/`) |
