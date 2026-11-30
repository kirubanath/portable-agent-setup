# Repositories: one card per place a change can land

The build procedure is the same for every repository (`prompts/session.md`, `prompts/phase.md`, `prompts/build.md`). Only two things differ between repositories: how a finished change lands, and what "done" means there. This file holds both, one card per repository. A task in a phase file names its repository. The card governs everything repository-specific for that task. You cannot build in a repository that is not listed here until it has a card. Copy the card below once for each repository.

## Card: `<REPO>`

| | `<REPO>` |
|---|---|
| What | What the repository holds, and who owns it (us, or `<OTHER_REPO>`'s team) |
| Local path | `<REPO_PATH>` |
| Build from | `<BASE_BRANCH>` |
| Worktree | `<REPO>-<task>` beside the checkout, branch `feat/<task>` from `origin/<BASE_BRANCH>`, exclude line added to the workspace `.git/info/exclude` |
| Verify per task | The narrow commands that prove the touched code: typecheck, lint on changed files, the tests for what you touched |
| Landing gates | The full gate set that runs once before landing. Name the CI job that must be green, on a pinned full SHA |
| Lands by | How a change reaches `<BASE_BRANCH>`: push the branch, draft pull request, CI green, review, squash merge. Name what still goes to the owner |
| Who merges | The owner, or an agent after one `check` verdict. Name the command |
| Keeping a branch current | Rebase onto `origin/<BASE_BRANCH>`. Force push only on the feature branch, never on `<BASE_BRANCH>` |
| Migrations | Where they live, how the number is chosen (highest on `origin/<BASE_BRANCH>` plus one), how a branch proves them (up, down, up), which database a branch uses |
| What happens on merge | Tests, image builds, automatic deploys |
| Done when | The state that counts as finished: merged, deployed, read back on the running system |
| Owner-run steps | The steps that only the owner runs: deploys, production data changes, secrets |
| Their rules that stand | Rules in the repository's own `AGENTS.md` that always apply (technical rules) |
| Their rules that do not apply | Workflow rules of that file that conflict with this workspace. Say so in every subagent brief, because a subagent inside that checkout loads its file without our contract |

## Rules that hold for every card

- **Never push to the base branch** (`<BASE_BRANCH>`). Never force-push a base branch. Every git command carries `-C <checkout>`. Never use `git stash` in any repository.
- **Nothing is pushed anywhere until the owner's go**, as the workspace `AGENTS.md` says.
- **Secrets never enter a repository or a document.** A credential for a live system goes to the secret store of the product. Never put a token, a customer id or a customer value in code, tests or fixtures. Never call a live external system from a test. Use recorded replies only.
- **Fix what you find applies to the surface a task touches.** In a repository that is not ours, you note a defect beside the surface on the pull request or in `sent/` for the other team. Do not fix it silently. Do not file it in `tasks/BUGS.md`.
- **The machine limits count every stack.** A throwaway database counts toward the stack limit of the workspace `AGENTS.md`.
- **Cross-repository dependencies are named, not waited on blindly.** A task can need a change that is merged in another repository. That task names the pull request or commit it needs. The agent checks that the change is on the base branch before it starts the task. If the change is not there, the agent does independent work and reports the wait.
- **The programme record is updated with the code.** The tracker of the programme gets the pull request number, the merge SHA and the live read-back as each happens.
