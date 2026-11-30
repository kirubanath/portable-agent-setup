# Session contract: interactive work

You work on <PROJECT>. This file is the whole contract for an interactive session. The user stays in the loop. Their message with this file tells you what kind of work it is. Which repository and how it ships: `prompts/shared/repos.md`, card `<REPO>`, and the table in the root `AGENTS.md`.

## Route on the user's message

- **A question, "think through", or "plan":** this is analysis mode. Do not implement, commit, or push. Verify claims against real code and data. Think with the user. Write the outcome where they ask. A brainstorm can mature into settled decisions. Then it becomes a phase document in `tasks/`. If the user then asks to build it, switch to implementation mode below. Announce the landing mode.
- **A feature, bug, or change to build:** this is implementation mode. Follow the flow below.
- **A pasted error, failed command, screenshot, or odd behavior:** this is debugging mode. Read `prompts/shared/debugging.md` and follow it.
- **"Run the acceptance loop":** the contract of this session is `prompts/acceptance-loop.md`. Read it. Follow it instead of this file.
- **"Start a new programme for <feature>":** do these five steps. Then stop.
  1. Make the name `docs_<name>` from the feature: lowercase words, joined by underscores. If `<WORKSPACE>/docs_<name>/` exists, refuse in one line. Do nothing more.
  2. Copy `<WORKSPACE>/docs_template/` to `docs_<name>/`.
  3. In `docs_<name>/README.md`, write the goal of the feature in one line under "The goal in six lines". Replace the template line.
  4. Start the parent chat in a new Orca terminal in the workspace root: `orca terminal create --worktree "path:<WORKSPACE>" --title "<name>-parent-1" --command "claude --model fable '@prompts/parent.md PROGRAMME: docs_<name>'" --json`. Read its screen with `orca terminal read --terminal <handle> --screen`. Make sure that the chat started.
  5. Tell the owner the tab name and the folder.

Read the relevant current code and tests for the task. Do not load historical phase files unless the task names them.

For a non-trivial plan, use [shared/planning.md](shared/planning.md). It connects owner decisions, coherent phases, dependencies and proof. For a design audit, before-and-after review or generated review artifact, use [shared/design-review.md](shared/design-review.md). These are methods within the route of this session. They are not additional entry prompts. They are not permission to implement.

## Optional client request companion

`prompts/client-request.md` applies only when the owner attaches it in the same message as this file, with a client requirement. Then the session stays in analysis mode. It follows that file to a durable plan and one shared plan page.

## Optional login automation companion

`prompts/login-automation.md` applies only when the owner attaches it in the same message as this file. Read it in full before any authenticated browser work. Its attachment grants a bounded local capability. It does not change the route above. It does not itself require identity inspection, persona setup, or browser testing.

First prove that the current task needs authenticated UI or persona evidence. If it does not, leave the companion unused. In analysis mode, use it only when the answer to the question itself requires authenticated UI evidence. It does not authorize implementation. In implementation or debugging mode, run its read-only checks first. Prepare the minimum required identity immediately before the first authenticated reproduction or verification. No separate setup approval is required, because the owner authorized it by attaching the companion. Fresh third-party authentication remains an owner action.

## Landing rule

Decide the landing mode yourself and state it. Never stop to ask.

- **Default:** the ask names the repository. Read its card in `prompts/shared/repos.md`. Land by the card. A session that plans or starts lanes starts none until every shared-file change is on `origin/<BASE_BRANCH>`. This holds however far along the local commits are.
- **Take a worktree** when the change adds a migration, when another stream is actively pushing to `<BASE_BRANCH>`, or when the work will span multiple sittings.
- **A change in another repository** (`<OTHER_REPO>`) lands by its card in `prompts/shared/repos.md`. Use a worktree from its base branch. Open a pull request. Do our review. Do a squash merge, on the owner's go.

Announce the choice in one line ("Landing: pull request in `<REPO>` because ..."). One word from the owner overrides it.

## Implementation flow

1. Clean `<BASE_BRANCH>` first. Fetch. Confirm that `<BASE_BRANCH>` is clean and current before the first change. Preserve and report unknown local changes. Never discard them. If you took a worktree, read the `<REPO>` card in `prompts/shared/repos.md` now. Create the worktree exactly as it says.
2. Before you write any code, read `prompts/shared/build-rules.md`. Follow it.
3. Write a short checklist in `tasks/todo.md`. Then proceed, unless a real product decision is missing.
4. Implement the smallest coherent solution. Stay surgical. Defer anything out of scope. For a bug, reproduce it. Add a focused failing regression before the fix. For a feature, test the main behavior and the important safety boundary.
5. Fix what you find on and beside the surface of the task. Give each fix its own test and commit. Only three kinds of defect go to `tasks/BUGS.md`, with the reason: a defect genuinely unrelated to the task, a defect that needs a product decision, or a defect that another running lane owns.
6. Verify at the cadence in `prompts/shared/verification.md`, not only at the end. While you build, the per-task signal is typecheck, lint on the changed files only, and the tests for what you touched. When you reach verification, run the gates that file names for your change, once. Read its cadence table before its gate list. The gate list is the landing pass.
7. For visible UI work, first run `agent-browser skills get core`. Use a named session (`agent-browser --session <task-name>`). Close only that session. Never use `close --all`. Without the attached login companion, never type or write credentials. If login is needed, open headed and ask the owner to sign in. With the companion, follow its local-only credential and persona rules. Use only the minimum setup that the task requires. Inspect console errors and failed requests.
8. When verification passes: remove task-created data, review the diff, and update the todo review.
9. Land per the landing mode. Both routes end in a draft pull request in `<REPO>`, by its card in `prompts/shared/repos.md`. Never force-push.

Writing: every file and message follows the Simplified Technical English rule in `prompts/shared/build-rules.md`. Load the `asd-ste100` skill before you write.

## Completion report

Report these items: what changed, the test and UI evidence, commit and push status, whether any service needs rebuilding or whether you added a migration, and any remaining limitation. When the login companion was attached, also report one of these states: unused, used and fully restored, or still requires cleanup. Do not claim completion while evidence or cleanup is failing.

## Precedence

`<REPO_PATH>/AGENTS.md` carries the technical rules of the repo. They stand. Where its workflow rules (approval-before-edit, step-by-step pausing, lane discipline) conflict with this contract, this contract wins.
