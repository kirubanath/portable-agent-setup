# Changelog

## 2.2.2, 2 December 2026
- Skills audit. Two skills that the owner installed with `npx skills add` were in `~/.agents/skills/` with no link in `~/.claude/skills/`, so Claude Code did not find them.
- `setup` now gives a link to each skill in `~/.agents/skills/` that has none, also when the skill is not in the kit.
- `doctor` has an eleventh check: each skill has its Claude link, and no two skill folders have the same name.
- New skills in the kit: `drawio-skill` and `modern-web-guidance` (58 skills).
- The folder `computer-use` is now `orca-computer-use`, the name that Orca gives it. `setup` removes the old name, which gave one skill two entries.
- `README.md`: new section "Add a skill".

## 2.2.1, 2 December 2026
- `README.md`: new first part for a person or an agent that does not know the setup. It explains each word, what `agent-kit` is, which command to type, and a first programme step by step.
- `heavy`: waits while free memory is under a floor (`HEAVY_MEM_FLOOR_GB`, default 4 GB, `0` for no check). It reads `MemAvailable` on Linux and `vm_stat` on macOS.
- `parent.md`: fixes from a rehearsal of the `parent` prompt. It covers a folder that holds only the template. It asks the owner the push question in Pass 2. It gives `scribe` the full text of a new file.
- `parent.md` and `handover.md`: a chat never answers the prompt that asks to trust a folder. The owner answers it.
- From a build run on the files that `parent` wrote: a rule for file names under `tasks/` when two programmes share a repository. Also who squashes commits, and who writes the card of an owner step.
- `scribe` runs the STE linter after each Markdown edit. `steps.html` has a "Not ready yet" heading.

## 2.2.0, 1 December 2026
- Independent audit of `v2.1.0`. A test reproduced each item below before the fix.
- `agent-kit programme`: made a symlink to the template and then edited the template itself when `~/.agents/docs_template` was a link. It now copies the contents, and `doctor` tests this.
- `agent-kit setup`: no longer removes a real file or folder that is in the way of a link. It moves the item to `~/.agents/.backup/<timestamp>/`. `agent-kit models` keeps a `.agent-kit.bak` copy of each settings file and merges only the model keys into Orca profiles.
- `agent-kit setup --update`: leaves skills that Orca manages (`~/.agents/.orca-skill-digests/`) as they are.
- `heavy`: `--alone` left its lock behind, so the second `--alone` job could never start. Rewritten with process ID files: a dead job never blocks, `--alone` waits for other heavy jobs, and other heavy jobs wait for it.
- `docker` guard: a global option before the command (`docker --context x system prune`) passed the guard. Fixed.
- `agent-kit spawn`: passes a real Orca terminal handle as `PARENT TERMINAL`, because the pane key is not a handle. It prints the screen of the new tab. It prints `NOT SPAWNED mode=manual` when it cannot open a chat.
- Lead hand-back: a `lead` that runs as a subagent read the context figure of the `build` chat through `agent-kit context`. It now counts turns and compactions. `build` has a loop guard for fresh leads and a limit of three `FAIL` verdicts for each phase.
- New role files `roles/worker.md` and `roles/helper.md`. `agent-kit models` writes six Claude agent definitions (`lead`, `check`, `fix`, `scribe`, `worker`, `helper`).
- Prompt chain: `lead.md` now holds the worker-dispatch fallback and the rule for parallel parts. `check` gives `PASS`, `PASS WITH NOTES`, or `FAIL` on line 1. `brief.md` has a **Push** line that `build` obeys. `build` reads `brief.md` again after each landing, and continues in the same chat when no successor can start.
- Restored rules from `v1.3.0`: `git -C` on each git command, read-only cloud calls, and no pass for an interrupted gate. Also: close only your own browser session, and a worker starts no workers. The owner reads a message for another team before it goes out.
- `doctor`: also checks `git push` refusal, the `heavy --alone` lock, `python3` and `jq`, the `programme` command, `PATH` order, and `CODEX_GUARD`.

## 2.1.0, 1 December 2026
- Complete role topology: adds `personal/prompts/shared/team.md` and wires vertical, peer, successor, and specialist (`scribe`, `check`, `fix`, `helper`) rules across all prompts and roles.
- Concurrent-safe automatic handover: `statusline-command.sh` writes per-pane and per-session context JSON, `agent-kit context` reads each chat's own usage, and `agent-kit spawn` starts child or successor sessions across Orca, `tmux`, or fallback.
- Restored `v1` operational safeguards: adds `shared/review-summary.md`, `companions/wait-for-lanes.md`, `companions/owner-permissions.md`, owner-script rehearsal rules, 25-minute worker drift checks, `tools:` frontmatter, and updated `examples/`.
- Expanded `README.md` with four architecture, role-interaction, handover, and model-routing Mermaid diagrams plus full setup, check, and customization guides.

## 2.0.0, 1 December 2026
- Global `~/.agents/` home: links prompt contracts, guides, role files, and `docs_template/` from `personal/` with zero session-start bloat.
- Global model routing (`personal/models.md` and `personal/runners.md`): sets 100% Claude defaults (`parent` `fable` `medium`, `lead` `sonnet` `high`) with one-row CLI swaps.
- Global `bin/agent-kit` CLI: adds `setup`, `models`, `init`, `programme`, `start`, and `doctor` commands plus zero-token slash commands across tools.
- Prompt cleanup and STE compliance: removes company multi-repo assumptions, extracts `Progress/style.css`, retires `close` and `handover` skill stubs (56 skills), and adds cross-platform `heavy`.

## 1.3.0, 30 November 2026
- Agent-executable onboarding: `README.md` adds quick-start prompts and a six-step install and check protocol so any coding agent can set up a computer or project from `README.md` alone.
- Root `AGENTS.md` and `CLAUDE.md`: adds repository instructions for onboarding and kit maintenance.
- `machine/MACHINE.md` and `install.sh`: adds side-by-side macOS (`brew`) and Linux (`apt`) install commands, installs `~/.cursor/rules/working-style.mdc`, syncs active macOS Orca profiles, and supports `CODEX_FORBIDDEN_SSH_REGEX` in `machine/codex/guards/ssh`.

## 1.2.0, 30 November 2026
- Cross-platform macOS and Linux support: `machine/codex/guards/*` resolve the underlying binary on `PATH` dynamically instead of hard-coding `/usr/bin`, and `machine/shell-profile-snippet.sh` sets `en_US.UTF-8` on macOS and `C.UTF-8` on Linux.
- `install.sh`: adds `--update` to refresh existing files and skills in place, and wires `LESSONS.md` and `agents/` into active macOS Orca Claude profiles when present.
- `personal/skills/`: adds 5 personal skills (`create-docx`, `paper-document`, `paper-synthesis`, `save-notes`, `section-summary`), bringing the catalogue to 58 skills.

## 1.1.0, 27 November 2026
- `machine/DEV-MACHINE.md`: the always-on cloud dev machine. Why, sizing, private network, remote desktop, health jobs, known traps, a new machine checklist. Its scripts are in `machine/dev-machine/`: daily, nightly and weekly cleanup, cache trim, the desktop display helper.
- `project/examples/`: worked examples from one real phase (brief, phase, recipe, state file, check verdict). `install.sh project` copies them to `prompts/examples/`.

## 1.0.0, 26 November 2026
- First version from one working setup. Holds rules, 71 lessons, 53 skills, 4 agent roles, 16 prompt contracts and 11 shared guides. Also holds the programme template, Claude Code and Codex settings with guards, and the installer.
