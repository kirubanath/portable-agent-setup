# Planning and discovery

Use this guide when shaping a non-trivial feature, phase, or architecture change.

## Two-pass flow

### Pass 1: frame context with zero proposals

1. Trace affected code paths end to end. Start `helper` subagents for wide searches and keep the main chat thin.
2. Check every assumption against real files and line numbers before speaking.
3. State three things in plain words: what exists today, why this problem matters, and the exact goal.
4. Propose no architecture or task list in Pass 1. Wait for the owner to agree on the framing.

### Pass 2: settle open decisions, then write the plan

1. Decide routine implementation details yourself and list them as defaults open to owner veto.
2. Raise only decisions that change user-visible behavior, data semantics, external contracts, or operational risk.
3. Ask one decision at a time. Restate settled items, state the single open choice and its trade-off, and end with one recommendation and reason.
4. Once decisions settle, show the plan for review before creating or editing plan files.

## Designing phases and waves

- **Coherent units:** each phase delivers one self-contained capability that compiles, passes tests, and proves its claim on its own.
- **Real dependencies only:** place Phase B behind Phase A only when B edits or calls code that A introduces. Cite the shared file or interface.
- **Parallel waves:** group independent phases into the same wave so separate Git worktrees can build them side by side.
- **Headings:** the sample in `~/.agents/prompts/examples/phase.md` uses shorter headings for the same sections. Each set of headings is correct. The content of the list below is necessary.
- **Explicit scope:** every phase states Goal, In scope, Out of scope, Tasks with literal pass lines, Critical risks, Owner steps, and Landing proof.
- **No speculative scope:** leave out extra flags, abstractions, or telemetry that the goal does not require. Put optional ideas in a short "Later ideas" list.

Write every plan and phase file in Simplified Technical English (`asd-ste100` skill).
