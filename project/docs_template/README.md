# PROGRAMME NAME

One folder is the whole memory of this programme. Every chat (parent, build, lead) starts by reading this whole file. The folder `tasks/` is scratch. It holds nothing that anyone must remember. To start a programme, copy this folder to `<PROGRAMME>`. Then fill the sections. Keep them short and current.

Writing: every file and message follows the Simplified Technical English rule in `prompts/shared/build-rules.md`. Load the `asd-ste100` skill before you write.

## The goal in six lines

What this programme delivers, for whom, and what "done" looks like. No history.

## Repository and delivery

Which repository and how it ships: `prompts/shared/repos.md`, card `<REPO>`, and the table in the root `AGENTS.md`.

- Repository: the one that the card names.
- Work: a worktree off `origin/<BASE_BRANCH>`, as the card says.
- Landing: as the card says (a draft pull request, then the merge step of the card).
- Deploy: as the card says (`<DEPLOY_PATH>`). No phase deploys by itself.
- Other repositories: their own card in `prompts/shared/repos.md`.

## Decisions (numbered, newest last)

1. <DATE>: the decision, in one sentence, and why.

## Phases

| Phase | File | State | Landed as |
|---|---|---|---|
| 1 | phases/1-slug.md | planned, building, landed, deployed, blocked on whom | commit |

## Where things stand (rewrite, do not append)

Write five to ten lines. State what is live. State what is on `<BASE_BRANCH>` for the next deploy. State what is blocked and on whom. State the next step of the owner.

## Next action

- **Owner:** the first card on `Progress/steps.html`.
- **Parent:** ...
- **Build:** the brief, `brief.md`.

## Open questions

- Each one stands alone, with a recommendation.

## Folder

- `Progress/progress.html`, `Progress/steps.html`: the two pages of the owner. Use plain words. Give one clubbed command for each step.
- `plan.md`: the design and the decisions in full.
- `brief.md`: what the build chat runs now (phases in order, lanes, migration blocks, what waits for the owner, limits).
- `ledger.md`: the record of the build chat, newest first. A state block is at the top.
- `phases/<n>-<slug>.md` with `phases/<n>/STATE.md` beside it (the state of the lead) and research files.
- `owner/`: the scripts and step texts of the owner.
- `sent/`, `received/`: handovers to and from other teams, each dated.

## How to start a chat

- Plan: `claude --model fable '@prompts/parent.md PROGRAMME: <PROGRAMME>'`
- Build: `claude --model opus '@prompts/build.md @prompts/workers-codex.md PROGRAMME: <PROGRAMME>'`
- Small task: `@prompts/session.md` with the ask.
