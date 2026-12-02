# Repository instructions (`portable-agent-setup`)

This repository holds the portable source of truth for global agent rules, lessons, model routing, and prompt contracts.
It also holds domain skills, machine safety guards, and the `agent-kit` CLI.

## Installing or updating on a computer

Follow the five-step section "For agents: install protocol" in `README.md`, ending with `agent-kit doctor`.

## Repository layout

| Path | Purpose |
|---|---|
| `bin/agent-kit` | Global CLI (`setup`, `models`, `init`, `programme`, `start`, `spawn`, `context`, `doctor`) |
| `install.sh` | Backwards-compatible wrapper that calls `bin/agent-kit` |
| `personal/` | Symlinked into `~/.agents/`: `WORKING-STYLE.md`, `LESSONS.md`, `models.md`, `runners.md`, `roles/`, `prompts/`, and `docs_template/`. `CLAUDE.md` links to `~/.claude/CLAUDE.md`. `agent-kit setup --update` copies the 58 domain `skills/` (it does not link them) |
| `machine/` | Cross-platform `bin/heavy`, Claude/Codex/Cursor templates, shell `PATH` snippet, `MACHINE.md`, `DEV-MACHINE.md`, and safety guards |
| `project/` | Slim starter `AGENTS.template.md`, `CLAUDE.template.md`, and `tasks/` templates for `agent-kit init` |
| `CHANGELOG.md` | Release history |

## Rules for editing this repository

1. Keep every file free of secrets, tokens, keys, account IDs, company names, and personal hostnames. Local hardware values belong in `~/.agents/machine.md` (generated locally, never committed).
2. Write every Markdown file in Simplified Technical English (`personal/skills/asd-ste100/SKILL.md`). Use no semicolons, no em dashes, and no `--` in prose.
3. Run `python3 personal/skills/asd-ste100/scripts/ste-lint.py <file>` on every new or edited Markdown file before committing. Hard violations must equal `0`.
4. When adding or removing a skill under `personal/skills/`, update `personal/skills/SKILLS.md` and the skill count in `README.md`.
5. Keep shell and Python scripts portable across macOS (`Darwin`) and Linux (`Linux`) using standard library tools only.
6. Record every release in `CHANGELOG.md`.
7. After each change to `bin/agent-kit`, `machine/bin/heavy`, or a guard, run `agent-kit setup --home <empty scratch folder>` and `agent-kit doctor --home <that folder>`, and run `agent-kit programme <name>` once in a scratch folder. A check that only reads files does not prove that a command works.
