# Read this before your first command

**This workspace holds more than one git repository.** Getting this wrong is the most common way a session starts badly. Fill in the table. Keep one row for each repository.

| Directory | What it is | Branch and rule |
|---|---|---|
| `<WORKSPACE>` | Planning documents only. Not the product. | `master`, always. Never switch it, never commit to it. |
| `<REPO_PATH>` | The product code (`<REPO>`). | `<BASE_BRANCH>`. How a change lands: <DEPLOY_PATH>. No direct push. No force push. Work from a new worktree off `origin/<BASE_BRANCH>`. Its card in `prompts/shared/repos.md` has the steps, CI and deploys. |
| `<WORKSPACE>/<OTHER_REPO>` | A repository of another team. | Which part of it we may touch. Never commit to its base branch. Its own `AGENTS.md` stands. |

Address every git command with `-C <repo path>`. Follow the card of the repository in `prompts/shared/repos.md`. Push nothing without the owner's go. In a build run (`prompts/build.md`), the build chat pushes the branch of each phase for a draft pull request. The change gets to `<BASE_BRANCH>` only through the flow in the table above, never by a direct push. The build chat never force-pushes. Leads, fix agents and Codex workers never push.

## A worktree that adds a migration uses its own database

Migrations are in `<MIGRATIONS_PATH>`. The number is the highest on `origin/<BASE_BRANCH>` plus one. The build renumbers at landing. The shared local database runs from the main checkout and tracks `<BASE_BRANCH>` and nothing else. If your branch carries a new migration file, run your tests and migrations against a lane database (`<LANE_COMMAND>`). Never use the shared one. A worktree `.env` copied from the main checkout points at the shared database. Its integration tests will migrate that database ahead of `<BASE_BRANCH>`. This breaks the local testing of everyone else. Before you choose a migration number, check every sibling worktree under the workspace. Find the highest number already taken.

## Never rely on `cd`

Your shell may reset its working directory between commands. When that happens, a `git` command runs in the outer repository. It reports `master`. It looks like you are on the wrong branch. You are not on the wrong branch. You are in the wrong repository. Nothing you were told is broken.

So do not `cd` and assume that it stuck. Address the repository explicitly with `-C <repo path>` on every git command:

```bash
git -C "<REPO_PATH>" status
```

For anything that is not git, pass the repository directory as the working directory explicitly. Do not assume that you are already there.

**If any git command reports `master`, you addressed the outer repository.** Add `-C` and run it again. Do not investigate. Do not switch branches. Do not conclude that the setup is wrong.

## Test browsers are counted and closed. Heavy jobs watch the load.

Leftover headless browsers can freeze a machine. Every agent and subagent on this machine (`<MACHINE>`, `<CORES>` cores) works inside these limits. An orchestrator writes them into every brief it sends.

- **One browser session per agent, three on the machine at most.** Close your named session (`agent-browser close` on that session) before you open another and before you report. Do browser work yourself. A helper subagent opens a session that nobody closes.
- **Heavy jobs run side by side while the machine has room.** Read `uptime` before you start a test suite, a production build, a capture run or an image build. Start it when the 1-minute load is under `<CORES>`. If the load passes twice `<CORES>`, stop the newest job and wait. Use `bash "<WORKSPACE>/scripts/heavy" -- <command>`.
- **The full scenario suite runs with nothing else heavy beside it.** Its waits are timed. They fail under load.
- **Report with nothing left running.** `agent-browser session list` and `pgrep -f '[G]oogle Chrome for Testing'` show none of yours. Whoever cleans a lane runs both and closes what its phase left.
- **Keep what you need later in the workspace.** A restart empties `/tmp`, the session scratchpad included. Data that must stay out of git goes in a git-excluded workspace folder.

## Where the instructions live

- **Big work runs as a programme:** one folder `<PROGRAMME>` (copied from `docs_template/`) is its whole memory. `prompts/parent.md` plans it. `prompts/build.md` with a worker config builds it. `prompts/lead.md` is the contract of the lead. `tasks/` is scratch. `prompts/commands.md` has the three start lines.
- `prompts/README.md` maps every planning and delivery entry, its companions and supporting guides. The human attaches one applicable entry prompt. That file is the session contract. It names everything else to read.
- `prompts/shared/build-rules.md` is the rulebook for anyone writing code: conventions, repository traps, definition of done, reporting format.
- `prompts/shared/planning.md` (decisions into sections, phases, waves and continuity records) and `prompts/shared/design-review.md` (design audits and review evidence) are shared guides that the entry contract leads to. They are not entry prompts.
- `tasks/STATUS.md` identifies current work. `tasks/BUGS.md` is where anything broken that is not your task goes. Add to it instead of fixing. `tasks/lessons.md` holds the rules that mistakes taught.
- The delivery path (repository, CI, deploy, merge) is in the card of the repository in `prompts/shared/repos.md`.
- Fill in the document map of this project here, one line for each home: <path>, what it holds, what to read first.
  - <PROGRAMME>/README.md: <what the programme is>
  - <testing guide path>: the local testing home (stack, logins, commands)
  - <runbook path>: operations, known fixes, rules for agents on the machine
- For a helper script in the workspace, start with `scripts/README.md`.

## Browser automation

Use `agent-browser` as the default browser for repeatable application testing, QA, screenshots, browser console inspection, and multi-step web interactions. Prefer it over built-in browser automation for these tasks.

Before the first browser action in a task, load the workflow that matches the installed version:

```bash
agent-browser skills get core
```

Use the configured `agent-browser` MCP tools when they are available. Otherwise, use the `agent-browser` CLI. Keep browser sessions isolated by agent or worktree. Then parallel tasks do not share tabs, cookies, or navigation state. The section "Test browsers are counted and closed" above sets how many sessions may be open and when to close them.

For a web-app change, run the development server in a worktree off `origin/<BASE_BRANCH>`, by the card of the repository. Then open the app, act through `agent-browser snapshot -i` references, re-snapshot after navigation, read console errors, capture a screenshot when visuals matter, and repeat until the flow passes.

Use headed mode when the user needs to watch, participate in authentication, or visually confirm behavior. Use the built-in browser only for simple research.

Use a browser that has the signed-in session of the user only in two cases. The first case: the task needs an existing signed-in session on a third-party site (a dashboard behind a login, anything with 2FA). The second case: it needs a mid-task handoff to the human for login, captcha, or manual confirmation. Local testing, QA, screenshots, and repeatable automation stay on `agent-browser`. The credential rules below apply unchanged. Inheriting an already-signed-in session is fine. Typing credentials is not.

Never enter credentials by default. The only exception is when the human explicitly attaches `prompts/login-automation.md`. Then follow its requirement-driven scope. Enter only the documented local test credential (`<TEST_CREDENTIAL>`) into the local application. This exception never covers passwords of third parties, one-time codes, recovery material, tokens, cookies, or production credentials.

Do not commit browser profiles, saved authentication state, cookies, or session tokens. If `agent-browser` is unavailable, run `agent-browser doctor` and report the failure before you use a fallback.
