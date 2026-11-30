# Skill mechanics

The skill-specific branch of [writing-for-agents](SKILL.md): frontmatter, invocation choices and router skills. The writing principles remain in SKILL.md.

## Invocation

Two choices trade context load against the human's need to remember the skill:

- A **model-invoked** skill exposes a description so the agent can discover it when relevant. The description is a standing context pointer; the body is loaded when needed. Include the trigger branches in that pointer. A discoverable reference skill can provide one shared home for material needed by several skills.
- A **user-invoked** skill is deliberately reached by the human. This can reduce discovery metadata in hosts that omit explicit-only skills from automatic selection, but the human must remember its name or use a router. Keep a valid description even when it is primarily human-facing. Do not assume all hosts preload the same metadata or expose the same invocation controls.

Choose model invocation when the agent or another workflow needs to discover the skill independently. Choose explicit-only invocation when the skill is intentionally used by hand. Preserve an existing skill's choice during an authoring cleanup; risk or approval requirements alone do not establish its intended invocation mode.

Claude Code's `disable-model-invocation: true` and Codex's `agents/openai.yaml` policy `allow_implicit_invocation: false` are distinct host controls. Use the target host's documented mechanism, and check any separate user-invocation setting before promising that both human and agent can invoke it.

Shared reference needed by explicit-only skills can live in a directly linked plain file. Reading a file is distinct from invoking a skill: do not rely on automatic invocation of an explicit-only companion, and do not duplicate its reference content just to make it reachable.

## Splitting by invocation

The invocation cut of splitting complements the sequence cut in SKILL.md. Split off a model-invoked skill when it has a distinct leading word or use case that should trigger independently, or another workflow needs to discover it. The additional metadata cost should earn that independent reach.

## Router skills

When user-invoked skills become hard to remember, a **router skill** gives the human one entrypoint. It names related skills and explains when each fits. For explicit-only destinations, it recommends the next invocation; it does not silently change their invocation policies. Shared plain-file references remain directly readable where the host permits them.

## Metadata and verification

Keep nonempty `name` and `description` fields. Portable names use lowercase letters, digits and hyphens, at most 64 characters; check reserved names and the target host's identity rules before renaming an installed skill. Descriptions explain what the skill does and when it applies.

For substantive changes, define at least three realistic cases and compare observed behavior on the intended models when authorized and practical. Record actual outputs and failures. Keep planned evaluations, static checks, helper tests and observed model runs distinct.
