# Skills catalogue

58 domain skills. OWN means written for this setup. THIRD-PARTY means installed from a public source.
Lifecycle prompts (`session`, `parent`, `build`, `phase`, `handover`, `close`, `acceptance-loop`) live in `personal/prompts/` and install as zero-token slash commands instead of skills.

| Skill | Purpose | Origin | Source or install | Works in |
|---|---|---|---|---|
| asana-sync | Read open Asana tasks and push session work into Asana. User names the project. | OWN | - | Both |
| asd-ste100 | Rewrite text in Simplified Technical English, with a linter. | THIRD-PARTY | `git clone https://github.com/danyuchn/asd-ste100-skill ~/.agents/skills/asd-ste100` | Both |
| claude-usage-export | Export Claude Code and Codex usage as JSON and PNG cards via ccusage. | OWN | - | Both (needs `ccusage`) |
| client-request-to-plan | Turn a client request into a scoping page, then a full plan. | OWN | - | Both |
| html-page-design | Design rules for polished single-file HTML pages, plus plan-page template. | OWN | - | Both |
| in-app-mockups | Mock proposed screens inside the real web app and capture them. | OWN | - | Both |
| slack-thread-sync | Read and answer one named person's Slack thread. | OWN | - | Both (needs Slack MCP) |
| create-docx | Convert Markdown or pasted text into a formatted `.docx` file with pandoc. | OWN | - | Both (needs `pandoc`) |
| paper-document | Write a formal, self-contained team reference document for a research paper. | OWN | - | Both |
| paper-synthesis | Write a critical synthesis of a research paper after section discussion. | OWN | - | Both |
| save-notes | Turn a conversation into Notion-ready workflow or concept notes. | OWN | - | Both |
| section-summary | Summarize one research paper section into structured Markdown. | OWN | - | Both |
| md-to-pdf | Markdown to print-quality PDF with vector Mermaid. Run `scripts/setup.sh` once. | THIRD-PARTY (origin unknown, author field: Platform Team) | none recorded, copy the folder | Both |
| agent-browser | Browser automation CLI for agents. | THIRD-PARTY | `npm i -g agent-browser`, then `agent-browser skills get core` (vercel-labs/agent-browser) | Both |
| find-skills | Find and install skills. | THIRD-PARTY | `npx skills add vercel-labs/skills --skill find-skills` | Both |
| orca-cli | Drive Orca worktrees, terminals and browser through `orca`. | THIRD-PARTY | `npx skills add stablyai/orca --skill orca-cli` | Both (needs Orca) |
| orchestration | Coordinate supervised Orca workers. | THIRD-PARTY | `npx skills add stablyai/orca --skill orchestration` | Both (needs Orca) |
| orca-computer-use | GUI control of local app windows through `orca computer`. | THIRD-PARTY | Orca bundle (stablyai/orca). Orca updates it | Both (needs Orca) |
| drawio-skill | Make and edit draw.io diagrams as `.drawio` files. You start it by name (`/drawio-skill`). | THIRD-PARTY | `npx skills add Agents365-ai/drawio-skill` | Both (needs `python3`) |
| modern-web-guidance | Search current guides for HTML, CSS, and client JavaScript before web work. | THIRD-PARTY | `npx skills add GoogleChrome/modern-web-guidance` | Both |
| reverse-engineer-anything | Reverse engineer binaries and packaged apps with REA. | THIRD-PARTY | REA skill, source not recorded (CLI `npx -y rea-agents`) | Both |
| ask-matt | Route a request to the right engineering skill. | THIRD-PARTY | `/plugin install mattpocock-skills@claude-plugins-official` or `npx skills add mattpocock/skills` | Both |
| claude-handoff | Start a fresh background agent with a compact handoff. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Claude Code |
| code-review | Review changes against standards and spec in parallel. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| codebase-design | Deep-module vocabulary for interface design. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| diagnosing-bugs | Debug loop for hard bugs. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| domain-modeling | Build a domain glossary and ADRs. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| git-guardrails-claude-code | Hooks that block dangerous git commands. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Claude Code |
| grill-me | Stateless plan interview. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| grill-with-docs | Plan interview that records terms and decisions. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| grilling | Stress-test a plan by relentless questions. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| handoff | Write a continuation handoff for a fresh session. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| implement | Implement one scoped spec or ticket. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| implement-spec | Implement a spec and its tickets, then test them. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| improve-codebase-architecture | Audit module interfaces, find deepening chances. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| loop-me | Interview to specify recurring workflows. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| migrate-to-shoehorn | Move test type assertions to shoehorn. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| pr | Write a pull request description. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| prototype | Throwaway prototype to answer a design question. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| research | Research a question from primary sources into a file. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| retro | Retrospective on a coding session. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| scaffold-exercises | Create exercise folder structures. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| setup-matt-pocock-skills | Configure a repo for these skills. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| setup-pre-commit | Husky, lint-staged, type check, tests. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| setup-ts-deep-modules | Wire dependency-cruiser for deep modules. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| tdd | Test-driven development loop. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| teach | Teach a concept in the workspace. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| to-questionnaire | Turn a decision into a questionnaire for others. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| to-spec | Turn the conversation into a spec. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| to-tickets | Break a plan into tracer-bullet tickets. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| triage | Move issues through triage states. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| wait-what | Restate an unclear explanation plainly. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| wayfinder | Plan huge work as a map of decision tickets. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| wizard | Generate a bash wizard for human-only steps. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| writing-beats | Revise prose section by section. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| writing-for-agents | Write skills and AGENTS files for agents. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| writing-fragments | Capture reusable writing fragments. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |
| writing-shape | Shape raw material into an article. | THIRD-PARTY | same as ask-matt (mattpocock/skills) | Both |

## How skills work

1. Home: `~/.agents/skills/<name>/SKILL.md`. Codex reads this folder. Claude Code reads `~/.claude/skills/`.
2. Link each skill into Claude Code: `ln -s ~/.agents/skills/<name> ~/.claude/skills/<name>`.
3. The kit holds real files. Copy `personal/skills/*` to `~/.agents/skills/`, then run the link line for each.
4. Plugin skills (Matt Pocock set) can come from the plugin instead of the copy. Do not install both.
5. To add a skill: make a folder with a `SKILL.md`. Give it `name` and `description` in the front matter.
6. The `description` decides when the agent loads the skill. Say what it does and when to use it.
7. Third-party skills: install with the command in the table. Do not edit them. Update them the same way.
8. Record the source of each new skill in this table and in `~/.agents/.skill-lock.json` when the CLI writes it.
9. `md-to-pdf` needs `scripts/setup.sh` on each machine. It builds a local `.venv` that the kit leaves out.
10. `claude-usage-export` needs `ccusage`. `asana-sync` and `slack-thread-sync` need their MCP servers.
11. A skill that you install on one computer is in `~/.agents/skills/` only. Run `agent-kit setup --update` to give it the link in `~/.claude/skills/`. `agent-kit doctor` fails while a skill has no link.
12. To make that skill portable, copy its folder into `personal/skills/` of this repository, add a row to this table, and commit.
