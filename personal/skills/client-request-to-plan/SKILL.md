---
name: client-request-to-plan
description: Turn a client request, spec, SOP or meeting notes into a durable plan and a shareable page. Stage 1 (default) is a scoping overview plus the questions to settle; Stage 2 (only when the owner asks) adds the explanation, mockups, key screens, appendix, reviews and build documents. Use when the owner hands over a client ask and says "scope this", "think this through", "make a plan/page for this", or similar. Works in Claude Code and Codex.
---

# Client request to plan

## Core idea

A client ask becomes two things that outlive the chat:

1. **A plan file** in the project, the single source of truth: what was
   asked, what exists today, the decisions taken, the open questions.
2. **A page** built from it that the owner can read and share.

The work runs in two stages. Stage 1 is always done first and can be the
whole job. Stage 2 is done only when the owner asks for it.

## Decide the scope first

Read the owner's words:

- "Scoping", "overview and questions", "just scope it": **Stage 1 only.**
- "Full plan", "everything", "with mockups", "approval page": **Stage 1,
  then Stage 2** after the owner answers the Stage 1 questions.
- Anything else, or unclear: **ask one question** before starting, for
  example: "Do you want only the scoping overview and the questions to
  settle (a one-tab page, quick), or the full plan with how it works,
  mockups and build documents (several rounds)? I recommend the scoping
  first, because the answers usually change the full plan."

Never start Stage 2 work (mockups, run documents) without an explicit ask.

## Stage 1: scoping overview and questions

**Inputs.** Read every file the owner gave (PDF, notes, spec). Context-heavy
reads and code research go to subagents that write to files and return
short summaries.

**Steps.**

1. **What was asked.** Restate the request in plain words: who it is for,
   the problem, the outcome they want. Quote nothing internal.
2. **What exists today.** Check the actual code and, where relevant, live
   data (read-only). For each capability the ask needs, record: Present,
   Partial or Missing, with the file or screen that proves it. Never claim
   a fact about the code or production without checking it.
3. **Size of the build.** Per part: files touched, approximate lines of
   code, database migrations, risk. Say honestly when it is a program, not
   a feature. Mark what is product-wide versus client-only.
4. **Decide, then ask.** Decide every open point you can as the owner's
   proxy, from the code facts, and record each as a numbered decision
   (D1, D2, ...) in the plan file with one line of why; the page shows
   them as rules ("How each item will work"), for veto. Keep as questions
   (O1, O2, ...) only what the client alone can answer or what changes
   the build: three or four at most. Each question stands alone: what is
   being decided, what each option means in practice, the recommendation
   and why. Owner-side approvals (screen words) go to the owner, never on
   the client page. When a question turns on data, the page gets an
   evidence tab showing the real record (masked where signed or
   personal) before the question is asked.
5. **Write the plan file** and the research notes (see layout below).
6. **Build the page** from `html-page-design`'s
   `assets/plan-page-template.html` and its house rules (when available, the host's
   Artifact guidance still leads; see that skill's first section), Overview tab only: What was asked,
   What exists today, Size of the build, Questions to settle. Delete the
   other tabs.
7. **Deliver.** If an authorized Artifact publishing tool is available, publish it as a private Artifact and give
   the link; otherwise open the local file in the browser and report its path. In the reply: the
   story in a few sentences, then the questions.

**Stop here** unless the owner asked for Stage 2.

## Stage 2: the full plan (only on request)

Work in the owner's two passes: understand first, then converge.

1. **Settle decisions.** Turn each answered question into a numbered
   decision (D1, D2, ...) in the plan file: the rule, one line of why.
   New questions get new O numbers, asked in a batch.
2. **How it works.** The flow in plain words, a day-by-day or
   step-by-step timeline, who does what (person vs system), and a mermaid
   diagram in the plan file. Becomes the "How it works" tab.
3. **Screen words, then mockups.** List every new or changed screen and
   its words; show the words to the owner before building. Then build the
   screens with the `in-app-mockups` skill. Captures go to the "Key
   screens" tab as a contact sheet.
4. **Appendix.** Reference material a reader may want but not need:
   samples, full letter texts, data checks. Collapsed by default.
5. **Reconcile and review.** Re-check the plan against the current code
   (things move while planning). Then two or three independent reviews by
   fresh subagents, each with one lens (correctness against the code,
   scope boundary and regressions, clarity for the build agent). Fix every
   blocker and major; record what was fixed.
6. **Build documents** (only if the owner wants it built): one document
   per phase with its contracts, files, tests and acceptance checks, plus a
   run brief and a one-line kickoff. Follow
   `prompts/shared/planning.md`.
7. **Republish the same page** after each round so the link stays the
   same.

## Durable layout

Everything worth keeping lives in the project, never in a temp folder:

```
<client>/<topic>/
  plan.md            context, decisions D1.., open questions O1.., screen words, resume log
  research/          one file per finding: current code state, live data facts, reviews
  mockups/           BRIEF.md plus one folder of captures and README per lane (Stage 2)
  artifact/          index.html plus img/, the page source
```

In `<WORKSPACE>`, `<client>` is the client folder (see its `README.md`);
add a line to that folder's README.

## Page rules (client-facing)

- Build and blocking questions only: no setup inputs, meeting notes,
  internal names or engineering words.
- Light mode, plain words, no em dashes.
- Client words for client things; product words unchanged.
- Clean, as `html-page-design` section 4 defines it: one table (Item,
  Today as a current-availability pill, What is needed, Code + tests), the Stage 1 fixed pill words
  (Already available, Partly available, To build, Needs an answer first,
  Future work), cells of one or two sentences with no proof or counts,
  numbers in one example card, a three-sentence lead, short question
  cards, and a "What does not change" row. Proof, line numbers and
  figures belong in `plan.md` and `research/`, never on the page.
- On the Overview tab, "What exists today" and "Size of the build" are
  that one table; do not draw them as two.
- Stage 1 may carry evidence tabs beside Overview (a figure explained on
  one real row; a record as received, field by field). It never carries
  How it works, Key screens or Appendix; those are Stage 2.
- A fault found during scoping that the owner wants fixed at once is fixed
  and pushed in a subagent, marked "Fixed" on the page with the rule in
  one sentence, and never listed as a question.

## Done means

- Stage 1: plan file and research written, page delivered, questions asked.
- Stage 2: every decision numbered, every screen captured and looked at,
  reviews' blockers fixed, page republished, plan's resume log updated.

Dependencies: resolve installed `html-page-design`, `in-app-mockups` and review companions through the host's skill catalog/entrypoints; read workspace guides only in the workspace that owns them. A missing companion is a reported limitation, not proof that its workflow ran. Stage 1 uses the current-availability Today pills in html-page-design; Stage 2 may add separate delivery-readiness tabs and its readiness summary. Keep those two facts distinct and label each column explicitly.
