# Companion: visual and UI design review

Attach alongside `~/.agents/prompts/session.md` or `phase.md` when auditing UI quality, fixing layout bugs, or reviewing visual polish.

## Inspection rules

1. Run `agent-browser skills get core` and open one named session (`agent-browser --session ui-review`). Close it before reporting.
2. Check real rendered pages at desktop (`1440x900`) and mobile (`390x844`) viewports when responsive layout applies.
3. Measure instead of guessing: inspect computed spacing, alignment, contrast, overflow, z-index stacking, and console or failed-asset errors.
4. Check all four UI states on changed screens: loading, empty, populated (including long text), and error.
5. Capture before-and-after screenshots into `tasks/screenshots/<slug>/` when changing UI. If generating a standalone review HTML page, load `html-page-design` first (light theme only).
