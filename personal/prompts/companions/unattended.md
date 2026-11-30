# Companion: unattended phase run

Attach alongside `~/.agents/prompts/phase.md` when the owner steps away and pre-approves Stage 1.

## Stage 1 auto-continue rule

Still write the Stage 1 briefing to `tasks/stage1-brief-<slug>.md`, then proceed directly into Stage 2 **unless** any escape hatch below triggers:

- Code contradicts a core assumption in `PHASE_FILE` and changes what gets built.
- A destructive schema change or irreversible data backfill was not specified in `PHASE_FILE`.
- Required local services or credentials are missing and block checking.
- A task requires a user-visible product decision with two plausible outcomes.

When an escape hatch triggers, write the exact question and recommendation to `tasks/stage1-brief-<slug>.md` and stop cleanly without guessing.

## Morning items and hard bounds

- Log routine engineering calls under a **Morning review** section in `tasks/phase-<id>-review-summary.md` so the owner can scan them in two minutes.
- Stop immediately on any guard exit `77`, never push to `main` or `master`, never deploy, and close all browser sessions and background processes before ending.
