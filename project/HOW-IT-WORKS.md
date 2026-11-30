# How the project layer works

## The core idea

Big work cannot live in one chat. A chat forgets, and a long chat gets slow and costly. So the memory of big work lives in files. A new chat reads the files and carries on where the last one stopped. This guide explains the folders that hold that memory and the life of one piece of work.

## `tasks/`: scratch and boards

`tasks/` is for the work in hand. Nothing in it is memory that must survive.

| File | What it is for |
|---|---|
| `todo.md` | The checklist of the task that runs now. Rewrite it for each task. |
| `STATUS.md` | The board. It names the work that runs now and links to its home. Read it first. |
| `BUGS.md` | The backlog. Anything broken that is not your task goes here. |
| `lessons.md` | Rules that mistakes taught. Add one after every correction. |
| `phase-template.md` | The shape of a phase file. Copy it for a new phase. |

## A programme folder

A programme is one big piece of work with many phases. It gets one folder, copied from `docs_template/` to `<PROGRAMME>` (the name starts with `docs_`). That folder is the whole memory of the programme. If it is not in the folder, it did not happen. Every chat starts by reading the README of the folder.

| File or folder | What it is for |
|---|---|
| `README.md` | The goal, the delivery path, the numbered decisions, the phase table, where things stand, the next action, open questions. Short and current. |
| `plan.md` | The design and the decisions in full. |
| `brief.md` | What the build chat runs now: phases in order, lanes, what waits for the owner, limits. |
| `ledger.md` | The record of the build chat, newest first. A state block sits at the top. |
| `phases/` | One file for each phase. Beside it, `phases/<n>/STATE.md` holds the state of the lead. |
| `Progress/progress.html` | The page of the owner: where things stand, what was done, what is next, risks. |
| `Progress/steps.html` | The steps that only the owner can do, each with one command and one "Good:" line. |
| `owner/` | The scripts and step texts of the owner. |
| `sent/`, `received/` | Handovers to and from other teams, each dated. |

## The life of a programme

Five roles take part. The parent plans and talks with the owner. The build chat runs the phases. A lead runs one phase and splits it into parts. Workers write the code from recipes. A check agent gives an independent verdict before anything lands.

```mermaid
flowchart TD
  A[Start a new programme] --> B[Copy docs_template to the programme folder]
  B --> C[Parent plans with the owner in two passes]
  C --> D[Owner approves the whole plan]
  D --> E[Parent writes plan, phases, brief and owner pages]
  E --> F[Build chat starts one lead for each phase]
  F --> G[Lead splits the phase into recipes]
  G --> H[Workers write code and report]
  H --> I[Lead checks each part against its pass lines]
  I --> J[Check agent gives one verdict]
  J --> K[Build chat lands and pushes a draft pull request]
  K --> L[Owner merges and runs the owner steps]
  L --> M{More phases}
  M -->|yes| F
  M -->|no| N[Close the programme]
```

1. **Start.** Copy the template, name the folder, fill the goal and the delivery path in the README.
2. **Plan.** The parent works in two passes. Pass one agrees the story and the context. Pass two brings recommendations and asks one question at a time. The owner approves the whole plan before any file or code is written.
3. **Write.** The parent writes `plan.md`, the phase files, `brief.md` and the two pages of the owner. A scribe agent makes the edits.
4. **Build.** The build chat starts one lead for each phase. The lead splits the phase into parts with literal steps and pass lines. Workers do the parts. A part that fails its recheck goes to a `fix` agent. The lead keeps `phases/<n>/STATE.md` current.
5. **Check and land.** A `check` agent reads the diff and the report. The build chat lands each phase as one commit on a branch and opens a draft pull request. It records the result in `ledger.md`.
6. **Owner steps.** The owner merges and runs the steps on `Progress/steps.html`. Each step is one command.
7. **Hand over.** A chat that grows long hands over. It writes its state into the folder. A fresh chat reads the folder and continues.
8. **Close.** Nothing runs. The docs are final. The pages of the owner show only what is left. The record is complete. Workers, lanes, worktrees and browser sessions are closed.

## Rules that keep it simple

- Write files for agents in Simplified Technical English.
- Update the folder with the code, not after.
- Fix what you find on your surface. File only what is unrelated in `tasks/BUGS.md`.
- Never push to the base branch. Never use `git stash`.
