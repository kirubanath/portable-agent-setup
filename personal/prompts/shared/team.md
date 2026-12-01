# Team topology and role interactions

Every chat and subagent works inside one shared role graph. Read this file whenever your session coordinates with other chats, peer sessions, successors, or specialist subagents.

```mermaid
flowchart TB
  Owner([Owner]) <--> Daily[session / phase / acceptance]
  Owner <--> Parent[parent chat]
  Parent <-->|load, CI, PRs, merges| PeerParent[peer parent chats]
  Parent -->|agent-kit spawn| ParentNext[successor parent]
  Parent <-->|brief.md down, ledger.md up| Build[build chat]
  Build -->|agent-kit spawn| BuildNext[successor build]
  Build <-->|6-item brief, STATE.md| Lead[phase lead]
  Lead -->|NEEDS_FRESH_LEAD| LeadNext[fresh lead]
  Lead <-->|recipe + pass lines| Worker[code workers]
  Daily --> Specialists[scribe / check / fix / helper]
  Parent --> Specialists
  Build --> Specialists
  Lead --> Specialists
```

## 1. All roles at a glance

| Role | Model row in `models.md` | Owns | Never does | Durable memory |
|---|---|---|---|---|
| `session` / `phase` / `acceptance` | `daily` | Interactive tasks, single-phase builds, or quality sweeps | Leaves unclosed browsers or stashes | `tasks/todo.md`, `tasks/STATUS.md` |
| `parent` | `parent` | Two-pass planning with owner, phases, `brief.md`, `Progress/*.html`, steering `build` | Writes code or edits files directly | `docs_<name>/README.md`, `plan.md` |
| `build` | `build` | Runs `brief.md` through `lead`s and `check`, opens draft PRs, self-hands over | Writes code or reads large source files | `docs_<name>/ledger.md` (`STATE` block) |
| `lead` | `lead` (or `lead_high`) | Splits one phase into recipes, runs `worker`s and `fix`, hands back at 60k tokens | Rewrites phase plan, pushes, or hand-edits code | `docs_<name>/phases/<n>/STATE.md` |
| `worker` | `worker` | Implements one recipe inside owned files and proves literal pass lines (`~/.agents/roles/worker.md`) | Pushes, stashes, deploys, or edits outside recipe | `tasks/recipes/<phase>-<part>.md` and its report file |
| `check` | `check` | Cold independent audit of `{diff, report, claims}`, returns `PASS`, `PASS WITH NOTES`, or `FAIL` | Reads chat history or edits files | Verdict file or reply |
| `fix` | `fix` | Smallest code fix inside recipe files when a part or check fails | Adds scope, pushes, or switches branches | 10-line fix report |
| `scribe` | `scribe` | Exact `Edit`-tool updates to docs and `Progress/*.html` plus `html.parser` check | Makes product decisions or runs write scripts | Target Markdown or HTML file |
| `helper` | `helper` | Reads files over 200 lines, searches code, summarizes logs in at most 150 words | Edits code or opens browser sessions | Output file under `tasks/` |

## 2. Common specialist subagents (available to every chat)

Any active chat (`session`, `phase`, `acceptance`, `parent`, `build`, or `lead`) calls these four specialists when needed:

- **`helper` (`subagent_type: "helper"`, `~/.agents/roles/helper.md`):** use whenever a read exceeds 200 lines or spans multiple directories. Pass exact file paths and questions. It writes full notes to `tasks/` and returns at most 150 words with `file:line` citations. Never delegate browser sessions to `helper`.
- **`scribe` (`subagent_type: "scribe"`):** mandatory for `parent` on all file edits and for `build` on `Progress/steps.html` edits. `session` and `phase` also use `scribe` when updating `docs_<name>/` or HTML pages. Give a short exact instruction. `scribe` uses `Edit` only on existing files, keeps commands byte-identical, checks HTML nesting, and replies in two lines.
- **`check` (`subagent_type: "check"`):** mandatory before every `build` phase landing and on every critical `lead` part. `session`, `phase`, and `acceptance` also run `check` on changes touching auth, money, live user data, external sends, or owner scripts. Send only `{diff, report, pass lines}`, never chat history. A `FAIL` requires a fix followed by a fresh `check`.
- **`fix` (`subagent_type: "fix"`):** mandatory when a `lead`'s worker part fails recheck, and available to `build` or `acceptance` for narrow post-check defects. Send `{recipe or brief, failure output, current diff}`.

## 3. Peer and multi-programme coordination on one computer

Multiple `parent`, `build`, `session`, or `lead` sessions often share one computer, one Git repository, and one CI queue:

- **Before a `parent` or `build` starts heavy work or merges:** read `uptime` (`~/.agents/machine.md`), `gh run list --limit 10`, `gh pr list`, and `git worktree list`.
- **Before merging a PR that triggers shared CI or deploy:** notify active peer `parent` chats in Orca (`orca terminal list`). Batch ready merges where practical so one merge does not starve sibling runners.
- **Worktree and lane isolation:** never run two `lead`s in one worktree, and never run two `worker`s with overlapping owned files in one worktree. Never touch a database lane or container owned by another programme.

## 4. Handover and continuity chain

- **`parent` -> `parent-<N+1>`:** checkpoints `README.md`, `brief.md`, and `Progress/*.html` at `used_percentage >= 65`, 1 compaction, or ~60 turns. Then runs `agent-kit spawn parent`.
- **`build` -> `build-<N+1>`:** parks active `lead`s into `phases/<n>/STATE.md` and rewrites `ledger.md` `STATE`. Runs `agent-kit spawn build` automatically at `used_percentage >= 65`, 1 compaction, or ~100 turns.
- **`lead` -> fresh `lead`:** updates `phases/<n>/STATE.md` after every part. Returns `NEEDS_FRESH_LEAD` after about 35 turns or one compaction (~60k tokens) so `build` starts a fresh `lead` from `STATE.md`. A `lead` that runs as a subagent has no status line, so `agent-kit context` reports the `build` chat and the `lead` does not use it.
- **Where `agent-kit context` is valid:** only in a top-level Claude Code chat (`parent`, `build`, `session`, or a `lead` started with `agent-kit start lead`). It prints `used_percentage=unknown` in Codex and Gemini. Use the compaction and turn signals there.
