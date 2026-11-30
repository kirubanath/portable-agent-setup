---
name: implement-spec
description: Implement a specification and its dependent tickets, then verify their combined behavior before closing the work.
disable-model-invocation: true
---

You have been provided a spec. This spec should have tickets associated with it, describing how to implement the spec.

The issue tracker should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

The goal is the entire spec implemented on a single **integration branch**, with every ticket resolved the way the issue tracker closes work.

The tickets are not a list of steps. They are a **task graph** with blocking relationships between them. This means there is always a **frontier** of tickets which are ready to be grabbed.

Communication to and from subagents should be sparse. Communicate primarily through **context pointers**: to the spec, tickets, research notes, and previous commits. Don't duplicate information already available via pointers.

Check the tracker workflow, git/worktree support, delegation and installed `tdd`/`code-review` entrypoints before starting. Load companions through the available skill loader or their files. Follow project branch and authorization rules. Pin the initial integration HEAD SHA for final review.

Run independent tickets concurrently only within host capacity; assign one owner to shared files and serialize conflicting edits. Preserve durable exploration notes in the project-designated excluded folder when restart continuity matters.

## Steps

1. Read the spec and tickets to understand the task graph.

2. (optional) Use an **exploration subagent** to conduct any exploration required by the tickets - relevant codebase files or external documentation. Ensure the exploration subagent can save files - it should save its markdown notes in a directory outside the repo, accessible by all future subagents. This lets **implementer subagents** focus on implementation rather than exploration.

3. Create the integration branch. If the issue tracker closes work through PRs, or the user asks for one, open a draft PR after the first merge in step 5 (a branch with no commits ahead of main can't open one), marked as closing the spec and tickets.

4. Use **implementer subagents** to implement each ticket, each in its own worktree on its own branch. Each implementer subagent:
   - starts from the integration tip in a fresh clean worktree; preserves unexpected dirty work and stops to reconcile it rather than resetting it;
   - calls the Skill tool with `tdd` to build the ticket;
   - merges the integration branch tip into its own branch before reporting done

5. Once an **implementer subagent** completes, merge its work to the integration branch with a **merger subagent**.

6. If this changes the **frontier** of available tickets, kick off more **implementer subagents** to work on the new tickets. Keep shared-file ownership and host resource limits in force.

7. Once all tickets are complete, call the Skill tool with `code-review` on the integration branch. Fix all issues raised by the code review in a single **implementer subagent**.

8. On the final integration tip, run affected integration checks, including combined acceptance behavior and relevant build, shared-contract and migration-order checks. Repeat affected checks after review fixes or subsequent merges. Record the exact tip SHA and results; failed or unavailable required checks keep the work unfinished. Only after each ticket's acceptance evidence and combined validation pass, mark a draft PR ready or resolve tickets through the tracker workflow, within existing authorization, and report the integration branch.

9. Clean up all **implementer subagent** worktrees.
