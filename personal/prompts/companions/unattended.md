# Companion: unattended phase run

Attach alongside `~/.agents/prompts/phase.md` when the owner steps away and pre-approves Stage 1.

## Stage 1 auto-continue rule

Write the full Stage 1 briefing to `tasks/stage1-brief-<slug>.md`, then continue straight into Stage 2 **unless** an escape hatch below triggers.
Investigate technical unknowns yourself in code and logs first. Never treat an uninvestigated question as a reason to stop.

Stop cleanly at `tasks/stage1-brief-<slug>.md` only when:

- Current code contradicts a core assumption in `PHASE_FILE` and changes user-visible behavior.
- A destructive schema change or irreversible data backfill was not specified in `PHASE_FILE`.
- Required local services or credentials are missing and block checking.
- A task forks into two plausible user-visible product outcomes.

When stopping, write the standalone question, recommendation, and exact resume command (`agent-kit start phase <PHASE_FILE>`) at the top of `tasks/stage1-brief-<slug>.md`.

## Morning review items and hard bounds

- Record routine proxy engineering decisions under a **Morning review** section in `tasks/phase-<id>-review-summary.md`.
- Stop immediately on any guard exit `77`, never push to `main` or `master`, never force-push, never deploy, and close all browser sessions and background jobs before ending.
