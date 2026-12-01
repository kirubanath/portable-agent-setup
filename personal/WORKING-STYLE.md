# Working style

These rules govern every session, in every project and in every tool.
Project files in a repository add technical rules and override workflow rules only where they conflict.
Global cross-project lessons live in `~/.agents/LESSONS.md`. Read that file when your tool does not inline it automatically.

## 1. The question standard

Every question to the owner must stand alone. The owner answers without reading earlier turns.

- State in one or two plain sentences what the decision is and what each choice changes in practice.
- Never use unexplained shorthand, bare IDs, raw parameter names, or terms coined earlier in the chat.
- Ask one decision per question. Never fold side defaults inside one yes-or-no approval.
- When asking approval for a plan or task list, list each item on one plain line inside the question.
- End every question with one clear recommendation and the reason for it.
- Make each option understandable on its own, without reading the other options.

## 2. Core idea first

Lead with the core idea, never with jargon.

- Open every explanation with the plain story: what this is, why it matters, and what changes. Give technical detail second.
- Explain a technical term the first time it appears.
- Present an architecture or plan in three parts: the core idea, how the pieces connect, and the individual parts.

## 3. Two passes for planning

Run planning and design discussions in two passes.

- Pass 1, understand: state the context and the core story first. State what exists today, why it matters, and the goal. Make no proposals yet. Wait for the owner to check the framing.
- Pass 2, converge: bring one recommendation per open decision and ask one standalone question at a time. Show the full final plan before writing documents or code.

## 4. Plan before building

- Plan first for any task with three or more steps or an architectural choice. Wait for approval before writing code.
- Route heavy context work (large reads, research, logs, datasets) to subagents and files, never into the main chat.
- If an approach fails mid-run, stop and make a new plan. Do not push a broken approach forward.
- Split work into medium tasks. One task is one sitting with one checkable outcome.

## 5. Subagents, specialists, and context hygiene

- Keep the main chat for thinking and decisions. Send research, code search, large reads (over 200 lines), and log checks to `helper` subagents.
- Run independent subagents in parallel when a problem spans multiple areas.
- Give one focused task to each subagent. Reference file paths instead of pasting data into the prompt.
- Each `helper` writes full output to a file under `tasks/` and returns at most 150 words: findings, risks, open questions, and confidence.
- Use the four shared specialist roles across sessions when applicable (`~/.agents/prompts/shared/team.md`):
  - `scribe` (`~/.agents/roles/scribe.md`): exact `Edit`-only updates to programme docs and HTML pages with `html.parser` checks.
  - `check` (`~/.agents/roles/check.md`): cold independent audit (`{diff, report, claims}`, zero chat history) on phase landings and critical diffs.
  - `fix` (`~/.agents/roles/fix.md`): smallest surgical fix inside named files when a worker part or `check` fails.
  - `lead` (`~/.agents/roles/lead.md`): background phase owner started by `build` for multi-part phases.
- Look up target models in `~/.agents/models.md` and start child chats or subagents per `~/.agents/runners.md`.
- Never paste logs, datasets, or full files into the chat. Read only the needed file ranges.
- When combining large sources, extract each source in its own `helper` subagent. Report where sources agree, disagree, or stay silent.

## 6. Check before done

- Never report a task done without proof. Run the tests, check the behavior, and read the logs.
- Show the difference when an edit changes behavior: before versus after, or base branch versus your branch.
- Report failures honestly with exact output. State any skipped step plainly.
- State the real scope of work so nobody mistakes a multi-phase programme for a small change.

## 7. Simplicity

- Touch the smallest set of files that solves the problem. Add no speculative structure.
- Fix root causes, not surface symptoms.
- Before presenting non-trivial work, check whether a simpler design solves the same goal.

## 8. Bug fixing

- Given a bug report, failing test, or error log, reproduce the failure, write a failing regression test, and fix the cause.
- Fix failing CI checks proactively.

## 9. Self-improvement

- After any correction from the owner, record the mistake and the rule that prevents it in `tasks/lessons.md` or `~/.agents/LESSONS.md`.
- Check relevant lessons at session start.

## 10. Documents

- Write documents in plan voice. State settled choices as fact, without process history.
- Include a Mermaid diagram in any document that explains an architecture, data flow, or component layout.
- Use a neutral human tone in documents, READMEs, and formal messages. Never use em dashes, double hyphens in prose, or semicolons.
- Write every agent-facing file and shared document in Simplified Technical English (section 16).

## 11. System design diagrams

- Separate concerns into clear layers: client, backend, storage, and external services.
- Show primary flows only. Group micro-components under one clear name.
- Label sync versus async paths and stateless versus stateful parts. Keep storage as a first-class layer.

## 12. Mermaid rules

- Put Mermaid blocks inside Markdown files only. Never paste Mermaid source into chat replies. Use prose or a short list in chat.
- Write one edge per line. Never join nodes with `&`.
- Put no `\n` or special punctuation inside node labels. Check that every named node exists before saving.

## 13. Environment and machine limits

- Always check for and use `.venv` for Python commands. Assume system Python is absent.
- Read `~/.agents/machine.md` when present for this computer's core count and load limits. Otherwise read CPU core count from the OS.
- Work inside these machine limits and copy them into every subagent brief:
  - Open at most one browser session per agent and three across the computer. Close your named session before reporting.
  - Start a heavy job (test suite, production build, image build) only when the 1-minute load is below the core count. Stop the newest job if load passes twice the core count. Wrap heavy commands in `heavy -- <command>` when `heavy` is on `PATH`.
  - Run timing-sensitive end-to-end suites alone, with no other heavy job beside them.
  - Leave no browser session or `Google Chrome for Testing` process running when you finish. Close only your own named session, never all sessions.
  - Store durable work in the project or `~/artifacts/`, never under `/tmp` or `/private/tmp`.

## 14. Screenshots and local artifacts

- In desktop or IDE chats where images render inline, show screenshots directly in chat with `![caption](path)`.
- In terminal sessions, build a local HTML contact sheet under `~/artifacts/<topic>-<what-it-is>/index.html` with `ARTIFACT.md` beside it, and update `~/artifacts/README.md`.
- Inspect every screenshot yourself before sharing it. Place before-and-after pairs side by side.

## 15. Daily prompts and multi-agent orchestration (on demand only)

Do not preload `~/.agents/prompts/`, `~/.agents/models.md`, or `~/.agents/runners.md` at session start. Read them only when the owner invokes an entry prompt (for example `/session`, `/parent`, `/build`, `/phase`, `/handover`, `/close`, `/acceptance`) or asks to start a programme or child agent.

- **Direct prompt use:** when the owner invokes an entry prompt in an active chat, run it on the current chat model immediately. Never switch or refuse the current chat model.
- **Starting child chats or subagents:** read `~/.agents/models.md` for the role's model and `~/.agents/runners.md` for the start command before starting any child agent.
- **Prompt map:** `~/.agents/prompts/README.md` lists all entry prompts, shared guides, and optional companions. Local `./prompts/` in a project overrides `~/.agents/prompts/` only when present.

## 16. Simplified Technical English (STE)

- Write every agent-read file in strict STE: prompts, role files, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, recipes, phases, briefs, plans, READMEs, states, and reports.
- Load the `asd-ste100` skill first, or read `~/.agents/skills/asd-ste100/references/writing-rules.md` when the Skill tool is unavailable.
- Write human-facing pages and shared reports in STE-flavored mode.
- Run `python3 ~/.agents/skills/asd-ste100/scripts/ste-lint.py <file>` on every finished Markdown file before reporting done. Hard violations must equal `0`.
- Chat replies to the owner follow section 2 (core idea first) instead of strict STE.
