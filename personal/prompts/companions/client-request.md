# Companion: client request to plan

Attach alongside `~/.agents/prompts/session.md` when turning a client spec, ticket, SOP, or meeting notes into a scoping page and an actionable plan.

## Workflow

1. Read and follow the `client-request-to-plan` skill (`~/.agents/skills/client-request-to-plan/SKILL.md`) and `html-page-design` skill (`~/.agents/skills/html-page-design/SKILL.md`).
2. **Stage 1 (default):** inspect the real codebase first so every claim matches current screens and data models. Produce the light-theme scoping overview and the concise list of build-blocking client questions. Stop for owner review.
3. **Stage 2 (only after owner approval):** add the detailed explanation, real in-app mockups (`in-app-mockups` skill when requested), edge cases, and phase breakdown.
4. Keep client-facing pages free of internal jargon, file paths, and non-blocking engineering questions. Write internal handoff notes in Simplified Technical English (`asd-ste100` skill).
