# Model family runners

This file defines how to start top-level chats, successor chats, and subagents from `~/.agents/models.md`.
Read `~/.agents/models.md` first to get the target role's `Family`, `Model`, `CLI alias`, and `Effort`.

## 1. Start or spawn a top-level chat (`parent`, `build`, `session`, `phase`)

- **Interactive in the current terminal:** run `agent-kit start <role> [target]`.
- **Background tab for `build` or `/handover` successor:** run:
  `agent-kit spawn <parent|build> <docs_dir> --session "<name>" [--successor-of "<prev>"] [--parent-terminal "<handle>"]`
  `agent-kit spawn` resolves the role from `~/.agents/models.md` and opens a new Orca tab (checking its screen after 3 seconds). Without Orca, it opens a `tmux` window or prints `READY TO CLOSE` with the one-line command.

When building the command manually:

The prompt file has the name of the entry prompt (`session`, `parent`, `build`, `phase`). Exceptions: `acceptance` uses `acceptance-loop.md`, `lead` and `lead_high` both use `lead.md`, and a `worker` reads `~/.agents/roles/worker.md` and its recipe. `daily` is a model row, not a prompt.

- **`claude` family:** `claude --model <Model> --effort <Effort> '@~/.agents/prompts/<role>.md <ARGS>'`
- **`codex` family:** `codex -m <Model> -c model_reasoning_effort="<Effort>" "Read ~/.agents/prompts/<role>.md and follow it. <ARGS>"`
- **`gemini` family:** `gemini -m <Model> -i "Read ~/.agents/prompts/<role>.md and follow it. <ARGS>"`

## 2. Start a subagent or worker (`lead`, `worker`, `fix`, `check`, `scribe`, `helper`)

Match the target role's `Family` from `~/.agents/models.md`:

### Target family is `claude`

- **Inside Claude Code:** use the native `Agent` tool.
  - For `lead`, `check`, `fix`, `scribe`, `worker`, and `helper`, always pass `subagent_type: "<role>"`. `agent-kit models` writes these six agent definitions with the model and effort from `~/.agents/models.md`. Never substitute `general-purpose` for these roles.
  - `lead` runs in the background per phase. When the phase sets `thinking: high`, also pass `model: "<CLI alias of the lead_high row>"`.
  - Give a `worker` the recipe path, and give a `helper` the exact paths, the questions, and the output file.
  - If a session started before `agent-kit models` ran, it does not list a new agent type. Then pass `model: "<CLI alias>"` to a general subagent and put `Read ~/.agents/roles/<role>.md first.` at the top of the brief.
- **From Codex, Gemini, or shell:** run non-interactive Claude in the target directory:
  `claude -p --model <Model> --effort <Effort> "Read ~/.agents/roles/<role>.md first. Follow <BRIEF_OR_RECIPE_FILE>."`

### Target family is `codex`

- **Standalone CLI (works anywhere):** write the recipe to `tasks/recipes/<id>.md`. Put `Read ~/.agents/roles/<role>.md first.` on line 1 of the recipe, because this command passes only the recipe. Then run:
  `codex exec -m <Model> -c model_reasoning_effort="<Effort>" -C "<WORKTREE_PATH>" - < "<RECIPE_FILE>"`
- **Inside an active Orca orchestration run:**
  `orca orchestration worker-start --spec "$(cat <RECIPE_FILE>)" --worktree "<WORKTREE_PATH>" --agent codex --model "<Model>" --json`
  Wait with one blocking call (`orca orchestration check --wait --types "worker_done,escalation,question" --timeout-ms 1500000 --json`), then release the worker and close its terminal.

### Target family is `gemini`

- **Inside Cursor or Gemini IDE:** invoke the native subagent tool with the matching Gemini model slug and point the brief at `~/.agents/roles/<role>.md` plus the recipe path.
- **Standalone CLI:**
  `gemini -m <Model> -p "Read ~/.agents/roles/<role>.md first. Follow <RECIPE_FILE>."`

## 3. Hard rules across all families

- Never poll a running worker in a loop. Wait on process or subagent completion.
- Every subagent or worker writes full output to a file under `tasks/` and returns at most 150 words.
- Close every finished worker terminal, merged temporary worktree, and named browser session before reporting done.
