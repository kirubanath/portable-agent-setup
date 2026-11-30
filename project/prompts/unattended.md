# Optional companion: unattended phase execution

This document is not an entry prompt. It applies only when the owner attaches it in the same message as `prompts/phase.md`. The attachment means that the owner will not be at the keyboard. The run must reach the phase's merge on its own. Or the run must stop at a clean, resumable point. It composes with `prompts/login-automation.md` when both are attached. Each governs only its own concern.

## What this changes

It changes exactly one thing: the Stage 1 approval gate. Post the Stage 1 briefing as usual. Then continue directly into Stage 2 without a wait. This attachment grants the owner's approval, subject to the escape hatch below. The approval covers these items:

- the in-scope edits
- migrations
- focused verification
- commits
- landing on `<BASE_BRANCH>`, including the final normal push

## What this does not change

Everything else in the phase contract stands. This companion grants no authority beyond what `prompts/phase.md`, the phase file, and any other attached companion already grant. In particular it does not authorize these items:

- deployment (stays a separate owner-triggered step)
- production writes
- identity work beyond an attached `prompts/login-automation.md`
- real email delivery
- force-pushes

## The escape hatch

Stop at the briefing and wait, instead of proceeding, when Stage 1 verification finds either of these:

- a fact that contradicts the phase file in a way that materially changes a task
- a setup need only the owner can provide

The same rule applies mid-build to phase.md's existing stop conditions. These are a genuine product decision that the file does not settle, and a setup need missed in Stage 1. Stop cleanly. Do not guess.

A genuine product decision is a choice between two behaviours that a user would notice. These cases are not a genuine product decision:

- a filed failure that does not reproduce
- a test that now passes
- an investigation with no cause found
- a choice between equivalent engineering options

Record these cases per `prompts/shared/build-rules.md` ("Investigations end in a record"). The run continues.

A stopped run is the designed failure mode of an unattended phase. A halted worktree costs a morning message. A wrong autonomous merge costs far more. When you stop, state plainly what you found. State exactly what decision or action is needed. Leave `<BASE_BRANCH>` untouched.

Resume is the ordinary phase resume. The owner sends the same kickoff line again. The checkpoint in `tasks/todo.md` plus `git log` continues the run. The run does not repeat Stage 1.

## The completion report

The phase contract requires two opening status lines. Immediately after them, add a **Morning items** list. It holds every decision, review, or follow-up that the run produced for the owner. State each item so that the owner can act on it without reading the rest of the report. State an empty list as empty. Then write the ordinary completion report.
