---
name: in-app-mockups
description: Mock proposed screens inside the real web app (not as drawings or standalone HTML) so every mockup uses the product's own shell, components, spacing and words, then capture them for a review or approval page. Use when the owner asks for mockups, screen designs, "show me what it will look like", or the Mockups step of client-request-to-plan. Works in Claude Code and Codex.
---

# In-app mockups

## Core idea

A mockup is the real product page with fake data. A switch in the URL
(`?mock=<name>`) makes a real page draw a mock component instead of its
live content. The mock uses the product's own components and hard-coded
sample data, so the screenshot looks exactly like the shipped screen will,
and the build agent later has real code to copy the layout from.

Never draw mockups as standalone HTML, Figma-style sketches or invented
components. A screen that does not look like the product is rejected.

## Before any screen is built

1. **Words first.** Write the on-screen words for every new screen (heading
   plus one helper line, button labels, column names, status names) and show
   them to the owner. Build only after the words are agreed. No internal or
   engineering words on screen; existing product names keep their names.
2. **List the screens.** One line per screen: route, who sees it, what it
   shows. Group them into lanes of 3 to 6 screens that touch different files.
3. **One sample data set** shared by every lane: a fixed "today" date, named
   customers and people, amounts in the client's currency format, each row
   chosen to show one state (on time, paused, overdue, missing owner, the
   final state). Write it once in a brief; every lane uses it.

## How to build

- **Isolated branch and worktree**, never the main checkout:
  `git -C <repo> worktree add ../<repo>-<topic>-screens -b mockup/<topic>`.
  Mock commits stay local; the mockup branch is never pushed or merged.
- **The switch**, at the top of the real page component:

  ```tsx
  // MOCKUP ONLY (mockup/<topic>): ?mock=<name> draws the proposed screen.
  if (searchParams.get("mock") === "<name>") return <MockThing />
  ```

  Variants use the same switch (`?mock=<name>-<state>`, `&as=owner` for a
  role's view).
- **Mock components** live in their own folder
  (`web/src/components/mock-<topic>*/`) with one `data.ts` for the sample
  data. Use the product's UI components, cards, tables, badges, tabs,
  dialogs. No new colours, no API calls, nothing saved.
- **Keep the branch compiling** (type-check before reporting); one broken
  file breaks every lane sharing the dev server.
- **One dev server** for the worktree on a free port, shared by the lanes.
  Sign in only with the project's documented local test login, into the
  local app only.

## Capturing

- Use `agent-browser` with one named session per agent, at most three on
  the laptop. Load `agent-browser skills get core` first. Close the session
  before reporting.
- Light theme, sidebar open, banners dismissed, 1440 x 900 viewport; taller
  or full-page when the screen needs it.
- File names say what they show and the size:
  `customers-paused-1440x1400-light.png`, never `screen1.png`.
- Look at every capture yourself before listing it. Check words match the
  agreed list, dates are consistent with "today", no internal words leaked.
- Output per lane: captures plus a `README.md` in
  `<topic>/mockups/<lane>/` with: what the screens show (one paragraph), a
  table (file, what it shows, size), the routes with their query
  parameters, choices the brief left open, anything that did not fit.

## Review loop

Put the captures on a contact sheet page (`html-page-design`, screenshots
rule) and give the owner the link or file. Every round of feedback updates
the brief (`<topic>/mockups/BRIEF.md`, one dated section per round), then
the mocks, then the captures. Republish the same page.

## After approval

- The plan and phase documents cite the mock code (commit SHA and file
  paths) as the layout reference, and the captures as the picture.
- Keep the worktree until the phase that builds the screens has landed;
  then `git worktree remove` it and delete the mockup branch. The captures
  and READMEs in the planning folder are the durable record.

## Owner-specific notes

In `<WORKSPACE>`, `AGENTS.md` adds the machine limits and the local
login rules (`<TEST_CREDENTIAL>`).
