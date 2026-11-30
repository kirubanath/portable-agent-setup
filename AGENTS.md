# Repository instructions (`portable-agent-setup`)

This repository is the portable source of truth for personal agent rules, cross-project lessons, reusable skills, subagent roles, machine guards, and project prompt templates.

## When the owner asks to install or apply this setup

Follow the six-step section "For agents: install protocol" in `README.md` from Step 1 through Step 6.
Do not skip the dry-run plan in Step 1 or the four verification checks in Step 6.

## Repository layout

| Path | Purpose |
|---|---|
| `install.sh` | Installer for the `personal`, `machine`, and `project` layers (`--apply`, `--update`, `--home`) |
| `personal/` | Global `CLAUDE.md`, `LESSONS.md`, 4 subagent definitions (`agents/`), and 58 skills (`skills/`) |
| `machine/` | Templates and scripts for Claude Code, Codex, Cursor, Orca, shell `PATH`, safety guards, and Linux dev machines |
| `project/` | Starter `AGENTS.template.md`, `CLAUDE.template.md`, `HOW-IT-WORKS.md`, prompt contracts, worked examples, and `docs_template/` |
| `CHANGELOG.md` | Dated release history for this kit |

## Rules for editing this repository

1. Keep this repository free of secrets, tokens, keys, account IDs, company names, and private hostnames. Use `<UPPER_SNAKE_CASE>` placeholders in templates where a computer or project value varies.
2. Never print local secret files or environment keys in shell output or chat.
3. Write every markdown file in this repository in Simplified Technical English (`personal/skills/asd-ste100/SKILL.md`). Do not use semicolons. Do not use em dashes or `--` in prose.
4. Run `python3 personal/skills/asd-ste100/scripts/ste-lint.py <file>` on every new or edited markdown file before committing. Hard violations must equal `0`.
5. When adding or removing a skill under `personal/skills/`, update `personal/skills/SKILLS.md` and the skill count in `README.md`.
6. Keep scripts portable across macOS (`Darwin`) and Linux (`Linux`). Guard scripts under `machine/codex/guards/` must resolve binaries on `PATH` rather than hard-coding `/usr/bin` or `/opt/homebrew/bin`.
7. Record every release in `CHANGELOG.md`.
