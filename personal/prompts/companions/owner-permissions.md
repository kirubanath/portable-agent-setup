# Companion: owner permissions for `parent` chats

Attach alongside `~/.agents/prompts/parent.md` (pointing at `docs_<name>/owner/permissions.md`) when the owner pre-approves bounded actions for the `parent` session.

## Rules

1. **Scope:** grants in `docs_<name>/owner/permissions.md` apply **only** to the `parent` chat of that programme. `build`, `lead`, `fix`, and `worker` inherit zero authority from this file.
2. **Exact owner words:** record every grant with `<DATE>`, the owner's verbatim quote, the context, and the exact bounded scope. Never widen a grant by inference.
3. **Tool permission boundary:** this record guides agent stops, and it cannot override OS or CLI permission denials. If the runtime refuses an action, never work around it or ask a subagent to run it. Hand the exact one-line command to the owner instead.
4. **Permanent exclusions:** user-visible product choices, external messages, and access grants stay with the owner. Reading or printing `.env` files, keys, or secrets is never allowed.
