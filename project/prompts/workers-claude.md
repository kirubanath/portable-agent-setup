# Worker config A: engineers are Claude subagents

Attach with `prompts/build.md` only when the owner says so.
The owner says so for a part that Codex cannot do, or for a run where speed on a small change matters more than tokens.
Every part that a lead hands out runs as a Claude subagent.
Which repository and how it ships: `prompts/shared/repos.md`, card `<REPO>`, and the table in the root `AGENTS.md`.
The subagent runs on the model that `prompts/shared/models.md` names for config A engineers.

## The brief

The lead writes the brief.
The brief is self-contained.
It contains these items:

- the goal in two lines
- the files the subagent may touch
- the test the subagent must add, by name
- the pass lines
- the lane and the limits
- "the smallest change that meets the pass lines, nothing beyond the named files"

The brief references files.
It never pastes data.
Give one part to each subagent.
Nobody starts nested subagents.
Nobody starts browser helper subagents.

## Running it

- Start the subagent in the background with that model. Wait for its completion. Never poll.
- The subagent writes its full output to a file under `tasks/`. It returns at most 150 words: what changed, the pass lines as they came out, risks.
- The lead accepts only against the pass lines and the diff. The lead corrects a wrong part itself. The lead does not start a second subagent for the same part.
- Subagents are short-lived: minutes, one deliverable, then done. No subagent babysits a lane, a suite, a capture run or a rehearsal. Even under this config, those are the Codex workers of the build chat.

## Cost rule

At most two Claude engineers run at once across the run, on top of the leads.
The velocity line of the build chat reports how many ran and the token split.
