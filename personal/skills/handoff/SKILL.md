---
name: handoff
description: Write a continuation handoff when the user is moving work to a fresh session or another agent.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Use a collision-safe filename in the platform temporary directory (`TMPDIR`, `TEMP`, or the platform resolver). When continuity must survive restart, use the user or project's designated durable handoff directory instead. Report the absolute path.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

Before delivery, reread the file and confirm it contains the objective, completed work, exact current state, next actions, blockers and verification evidence. A compact example: objective = fix login redirect; current state = failing regression at the pinned commit; next action = inspect redirect handler; verification = named test command and exit status. Load suggested skills through the available skill loader or their installed entrypoint files.
