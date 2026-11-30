# Optional companion: client request to shared plan page

This document is not an entry prompt. It applies only when the owner attaches it in the same message as `prompts/session.md`, together with a client requirement (an SOP, a spec, meeting notes, a forwarded mail or a typed ask). The session runs in analysis mode throughout. It plans, mocks and publishes. It never changes `<BASE_BRANCH>` and never pushes. Its end product is a durable plan in the workspace and one shared page for the client.

## How the owner starts it

```text
@prompts/session.md @prompts/client-request.md @<requirement files> Scope this.
@prompts/session.md @prompts/client-request.md @prompts/login-automation.md @<requirement files> Full plan and shared page.
```

`prompts/login-automation.md` is needed only for the full plan. The reason is that the mockups come from the local app behind the documented local login.

## The method

Load the `client-request-to-plan` skill and follow it. It holds the stages, the question standard and the durable layout. It calls `html-page-design` for the page. It calls `in-app-mockups` for the screens. This file adds only what is specific to this workspace.

```mermaid
flowchart LR
    Ask[Client requirement] --> Scope{Which scope}
    Scope -->|Scope this| S1[Stage 1 overview and questions]
    Scope -->|Full plan| S1
    Scope -->|Unclear| AskOwner[One question to the owner]
    AskOwner --> S1
    S1 --> Answers[Owner answers]
    Answers -->|Stage 1 only| Done1[Overview page published]
    Answers -->|Full plan| S2[Decisions and screen words]
    S2 --> Mock[In-app mockups]
    Mock --> Review[Reconcile and independent reviews]
    Review --> Page[Shared page published]
```

## Choosing the scope

- **"Scope this", "overview and questions only":** do Stage 1, then stop.
- **"Full plan", "shared page", "with mockups":** do Stage 1. Take the owner's answers. Then do Stage 2 to the published page.
- **Anything else:** ask one standalone question with the recommendation to scope first.

Building the feature is never part of this companion. The owner can approve the page and ask for the build. Then the phase documents follow `prompts/shared/planning.md`. They run under `prompts/phase.md` or `prompts/build.md`.

## Workspace specifics

- **Home.** The plan of a topic lives in `<WORKSPACE>/<topic>/`. Add one line for the topic to the README of the folder above it. Inside the topic, use these items: `plan.md`, `research/`, `mockups/`, `artifact/` (page source and `img/`).
- **Code facts.** Check "What exists today" against `<REPO_PATH>` on `<BASE_BRANCH>` (always `git -C`), with file references. Research runs in subagents. They write to `research/` and return short summaries.
- **Live facts.** Production and staging are read only. Read them only through the read access that the `<REPO>` card names. Store each live figure in `research/` with the date you read it.
- **Size of the build.** Count against the real code. Count the files touched, the approximate lines, and the migrations (check the next free number across every sibling worktree). Also state whether each part is client-only or product-wide.
- **Mockups.** Use a worktree `<REPO>-<topic>-screens` on a local branch `mockup/<topic>`. Create it per `prompts/shared/merge-back.md`. It has its own dev server port. Never push it or merge it. The machine limits in `AGENTS.md` apply. Use one browser session per agent. Use no more than three on the machine. Close them before reporting. Read `uptime` before heavy jobs. The worktree stays until the phase that builds the screens has landed. The topic README records that.
- **The page.** In Claude Code, the Artifact tool's own design guidance leads (quickstart with intent `other`). `html-page-design` adds only its house rules and plan-page template. In Codex, `html-page-design` is the whole guide. Build the page from that template. It has Overview, How it works, Key screens and Appendix tabs (Stage 1 publishes Overview only). Use light mode and plain words. Include build and blocking questions only. Include no meeting notes, setup inputs, internal names or engineering words. Claude Code publishes it as a private Artifact. It republishes the same file each round, so the link stays the same. Codex writes and opens the local file. Claude Code publishes it when the owner wants a link. Sharing the link outside the company is the owner's step.
- **Words.** New on-screen words go to the owner before any screen is built. List in `plan.md` the client vocabulary that must not reach the screen (internal batch names, decision numbers).

## What this companion does not allow

- No product code change on `<BASE_BRANCH>`.
- No commit outside the mockup branch.
- No push.
- No production or staging write.
- No email to anyone.
- No credential other than the documented local login (`<TEST_CREDENTIAL>`) when `prompts/login-automation.md` is attached.

The workspace files are the owner's to commit.

## Completion report

The report states these items: the page link (or local path), the scope delivered, the open questions that still wait on the owner or the client, where the durable files are, and whether a mockup worktree, dev server or browser session is still present and why.
