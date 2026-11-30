---
name: md-to-pdf
description: Convert Markdown documents into fully rendered, print-quality PDFs with real vector Mermaid diagrams, syntax-highlighted code, clean section formatting, an optional cover page and a table of contents with page numbers. Use this skill whenever the user wants a Markdown file turned into a PDF, mentions "export this doc", "make a PDF of these notes", "render my design doc", "share this as a PDF", or has a .md file containing ```mermaid blocks that needs to become a document — even if they don't say the word "skill". Also use it when a PDF built some other way came out with broken, missing or bitmapped diagrams. Do NOT use it for authoring or rewriting content; this skill only changes presentation.
---

# Markdown to PDF

Render Markdown to a print-quality PDF. The pipeline is:

```
Markdown -> HTML (python-markdown) -> Chromium (Playwright) -> PDF
```

Mermaid diagrams are rendered **inside the browser** into vector SVG, so they
stay sharp at any zoom and their labels remain selectable text in the PDF.

## The one rule

**Never edit the user's words.** Do not summarise, reorder, "improve", fix typos
or add section headings. This skill changes presentation only. If the Markdown
looks wrong, say so in chat and let the user decide — don't silently fix it.

The exceptions are presentation-only additions the user asked for: a cover page,
a table of contents, page numbers, section numbering.

## Basic usage

Always invoke the `scripts/md2pdf` wrapper, not the `.py` file directly — the
wrapper uses the skill's own virtualenv, where the dependencies actually live.

```bash
scripts/md2pdf DOC.md                    # -> DOC.pdf, same folder
scripts/md2pdf DOC.md -o ~/out/spec.pdf
scripts/md2pdf intro.md body.md -o book.pdf   # concatenated, page break between
```

Run this first if anything looks off, or on a machine that hasn't used the skill
before — it reports what's installed and the exact command to fix what isn't:

```bash
scripts/md2pdf --check     # if this reports missing pieces, run scripts/setup.sh
```

## Choosing options

Read the document before rendering, then pick options that match what it is.
Don't ask the user about every flag — infer, render, and say what you chose.

| The document is… | Use |
|---|---|
| A design doc, spec, RFC, report | `--toc --cover --theme default` |
| Diagram-heavy, few words | `--theme sans` (matches Mermaid's look) |
| A dense reference sheet or runbook | `--theme compact` |
| Short (under ~3 pages) | nothing — plain defaults, no TOC or cover |
| Full of very wide flowcharts | `--theme sans`; consider `--landscape` |

`--cover` only produces a cover if the file has YAML front matter with at least a
`title`. Without one, either skip `--cover` or pass `--title "…"`.

Other flags worth knowing: `--number-sections`, `--no-break-on-h1`,
`--page-size Letter`, `--toc-depth 2`, `--mermaid-theme forest`,
`--css extra.css`, `--keep-html` (writes the intermediate HTML next to the PDF —
the fastest way to debug a layout problem).

Full list: `scripts/md2pdf --help`.

## Per-document settings

A document can carry its own defaults in YAML front matter, so the user doesn't
have to remember flags. Command-line flags still win.

```yaml
---
title: Ingest Pipeline Design
subtitle: Architecture review for the v3 rewrite
author: Platform Team
date: 2026-08-28
pdf:
  toc: true
  cover: true
  theme: sans
---
```

`title`, `subtitle`, `author`, `date`, `version` and `status` feed the cover
page. The front matter block itself never appears in the PDF body.

## After rendering — always do this

The script writes warnings to stderr and a summary line to stdout. **Read them
and pass anything important on to the user**, because a diagram problem is
invisible in a PDF they haven't opened yet:

- `diagram #N: Parse error…` — that diagram failed. Its source is printed in the
  PDF inside a flagged box rather than dropped, so nothing is lost. Tell the user
  which diagram broke and what the error was; offer to fix the Mermaid syntax
  (that's a source edit, so ask first).
- `diagram #N was scaled to 29%…, putting its labels at 3.21pt` — it fits and
  zooms fine on screen, but is too small to print. Fires below `--min-diagram-pt`
  (default 5.0pt). Suggest splitting it, switching `flowchart LR` to
  `flowchart TB`, shortening node labels, or re-rendering with `--landscape`.
  There is no renderer-side fix for a diagram that genuinely needs a wall — the
  change has to happen in the source, and that is the user's call.

Render PDF pages to images with `pdftoppm` when available and inspect representative pages, including diagrams, tables, math, and page breaks. Inspect every page for a shareable print-quality deliverable. Resolve presentation defects and repeat affected pages; report any inspection that could not run. Then report the output path, page count and remaining warnings.

## What gets rendered

Tables, footnotes, definition lists, admonitions (`!!! note`), task lists,
strikethrough, autolinks, attribute lists, and `$math$` via KaTeX when installed.
Code is highlighted with Pygments. Relative image paths resolve against the
first input file's folder. For concatenated inputs, normalize image paths or place assets relative to the first input.

Layout rules already handled: headings never strand at the foot of a page, table
header rows repeat across page breaks, long code lines wrap instead of being
clipped, tables and diagrams don't split across pages unless they're taller than
a page, and `#` headings start a new page when the document has two or more of
them.

## Diagram fences

Standard fences work as-is. A caption is optional:

````markdown
```mermaid {caption="Figure 1 — request lifecycle"}
flowchart LR
    A[Client] --> B[Gateway]
```
````

## Styling

Themes are plain CSS in `assets/styles/`. `base.css` holds structure and print
behaviour; `theme-default.css`, `theme-sans.css` and `theme-compact.css` set only
fonts, sizes and colours (as CSS variables).

To match a house style, don't edit the theme files — pass an override:

```bash
scripts/md2pdf doc.md --css brand.css
```

See `references/customization.md` for the variable list and common recipes, and
`references/troubleshooting.md` when something renders wrong.

## Dependencies

Python: `markdown`, `pymdown-extensions`, `pygments`, `pyyaml`, `playwright`
(plus `pypdf` for cover-page merging and TOC page numbers — without it the cover
still works, it just carries a page number).

`scripts/setup.sh` installs all of it into `.venv/` inside the skill folder,
downloads Chromium for Playwright, and vendors Mermaid. Nothing is installed
system-wide.

Mermaid is found in this order: `$MERMAID_JS` → `assets/vendor/mermaid.min.js` →
any npm install of `mermaid` → the jsDelivr CDN. Vendoring it (`scripts/setup.sh`
does this) is what makes the skill work offline.
