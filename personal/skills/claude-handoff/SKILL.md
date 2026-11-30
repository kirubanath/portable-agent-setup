---
name: claude-handoff
description: Launch a fresh background agent with a compact handoff when the user requests immediate continuation
  in another agent.
argument-hint: What will the next session be used for?
disable-model-invocation: true
---

Check the installed `claude` CLI help for supported background-launch, naming and job-management options before launching. Write a handoff summary, then supply it through the supported prompt/file mechanism with safe multiline argument handling. The command shape `claude --bg --name "<descriptive name>" "<handoff summary>"` is illustrative, not a version-independent contract. Verify launch exit status and report the returned resumable job identifier and working directory. If unsupported or unsuccessful, retain a local handoff and report the failure without claiming an agent started.

Use the installed naming option with a descriptive name (e.g. `--name "Fix login bug"`); it sets the display name shown in the job list, session picker, and terminal title.

Include a "suggested skills" section in the summary, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information, since the summary becomes the agent's prompt.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the summary accordingly.
