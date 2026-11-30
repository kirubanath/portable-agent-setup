# Model family runners

This file defines how to start each model family named in `~/.agents/models.md`.
Read `~/.agents/models.md` first to get the target role's `Family`, `Model`, `CLI alias`, and `Effort`.

## 1. Start a top-level chat (`parent`, `build`, `session`, `phase`)

Prefer `agent-kit start <role> [target]`. It reads `~/.agents/models.md` and runs the matching command below automatically.

When constructing the command directly:

- **`claude` family:**
  `claude --model <CLI alias> --effort <Effort> '@~/.agents/prompts/<role>.md <ARGS>'`
- **`codex` family:**
  `codex -m <Model> -c model_reasoning_effort="<Effort>" "Read and follow ~/.agents/prompts/<role>.md. <ARGS>"`
- **`gemini` family:**
  `gemini -m <Model> -i "Read and follow ~/.agents/prompts/<role>.md. <ARGS>"`

### Running inside Orca (optional)

When Orca is running (`ORCA_PANE_KEY` or `orca` CLI active), open a new Orca terminal tab instead of blocking the current shell:

`orca terminal create --worktree "path:<REPO_ROOT>" --title "<TITLE>" --command "<START_COMMAND>" --json`

Then check the screen once with `orca terminal read --terminal <HANDLE> --screen`. When Orca is not running, give the exact one-line `<START_COMMAND>` to the owner to paste into a new terminal tab.

## 2. Start a subagent or worker (`lead`, `worker`, `fix`, `check`, `scribe`, `helper`)

Match the target role's `Family` from `~/.agents/models.md`:

### Target family is `claude`

- **Inside Claude Code:** use the native `Agent` tool.
  - For `lead`, `check`, `fix`, and `scribe`, pass `subagent_type: "<role>"`. For `lead_high`, also pass `model: "opus"`.
  - For `worker` and `helper`, pass `model: "<CLI alias>"` and attach the recipe or focused brief.
- **From Codex, Gemini, or shell:** run non-interactive Claude in the target folder:
  `claude -p --model <CLI alias> --effort <Effort> "Read ~/.agents/roles/<role>.md first. $(cat <BRIEF_OR_RECIPE_FILE>)"`

### Target family is `codex`

- **Standalone CLI (works everywhere):** write the recipe or role brief to a file under `tasks/`, then run:
  `codex exec -m <Model> -c model_reasoning_effort="<Effort>" -C "<WORKTREE_OR_REPO>" - < "<RECIPE_FILE>"`
- **Inside an active Orca orchestration run:**
  `orca orchestration worker-start --spec "$(cat <RECIPE_FILE>)" --worktree "<WORKTREE_OR_REPO>" --agent codex --model "<Model>" --json`
  Wait with one blocking call (`orca orchestration check --wait --types "worker_done,escalation,question" --timeout-ms 1800000 --json`), then release and close the terminal when finished.

### Target family is `gemini`

- **Inside Cursor or Gemini IDE:** use the native subagent tool with the matching Gemini model slug and point the prompt at `~/.agents/roles/<role>.md` plus the recipe file.
- **Standalone CLI:**
  `gemini -m <Model> -p "Read ~/.agents/roles/<role>.md first. $(cat <RECIPE_FILE>)"`

## 3. Hard rules across all families

- Never poll a running worker in a loop. Wait on completion or process exit.
- Every subagent or worker writes full output to a file under `tasks/` and returns at most 150 words.
- Close every finished worker terminal, temporary worktree, and named browser session before reporting done.
