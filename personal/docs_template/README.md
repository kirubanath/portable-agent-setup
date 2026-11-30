# <PROGRAMME>

This folder holds the complete memory of this programme. Every `parent`, `build`, and `lead` chat reads this file first.
The folder `tasks/` holds temporary scratch checklists only. Keep every section in this file short and current.
Write every file in Simplified Technical English (`asd-ste100` skill).

## The goal in six lines

State what this programme delivers, for whom, and what "done" looks like. Leave out history.

## Repository and delivery

- **Repository:** current Git repository (or `./repos.md` card when using multiple repositories).
- **Base branch:** `origin/<BASE_BRANCH>` (`main` or `master`).
- **Work:** isolated Git worktree per phase (`~/.agents/prompts/shared/worktrees.md`).
- **Landing:** draft pull request after passing landing gates (`~/.agents/prompts/shared/verification.md`), unless the owner specifies direct merge.
- **Deploy:** owner-controlled only. No phase deploys on its own.

## Decisions (numbered, newest last)

1. `<DATE>`: state the settled decision in one sentence and state why.

## Phases

| Phase | File | State | Landed as |
|---|---|---|---|
| 1 | `phases/1-slug.md` | planned / building / landed / deployed / blocked | PR or commit |

## Where things stand (rewrite, do not append)

Write five to ten lines. State what is live, what sits on open branches or `<BASE_BRANCH>`, what waits on whom, and the owner's next step.

## Next action

- **Owner:** first card on `Progress/steps.html`.
- **Parent:** next planning or review item.
- **Build:** `brief.md`.

## Open questions

- Write each open question so it stands alone and ends with one recommendation.

## Folder map

- `Progress/progress.html` and `Progress/steps.html`: owner status and copy-paste command cards (styled by `Progress/style.css`).
- `plan.md`: full design and settled decisions.
- `brief.md`: active build brief (released phases in order, owner waits, optional companions, checkpoint rules).
- `ledger.md`: build run log (newest first, with the `STATE` block at the top).
- `phases/<n>-<slug>.md` and `phases/<n>/STATE.md`: phase spec and lead checkpoint state.
- `owner/`: owner scripts and granted session permissions (`owner/permissions.md`).
- `sent/` and `received/`: dated handoffs to and from other teams.

## Starting chats

- **Plan (`parent`):** `agent-kit start parent <PROGRAMME>` (or `/parent` inside any open chat).
- **Build (`build`):** `agent-kit start build <PROGRAMME>` (or `/build` inside any open chat).
- **Interactive task (`session`):** `agent-kit start session` (or `/session` inside any open chat).
