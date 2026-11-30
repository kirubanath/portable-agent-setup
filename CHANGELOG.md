# Changelog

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
