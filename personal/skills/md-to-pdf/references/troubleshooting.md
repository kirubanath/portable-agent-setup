# Troubleshooting

Start with `scripts/md2pdf --check`. It prints one line per
dependency with the fix command for anything missing.

The single most useful debugging move: re-run with `--keep-html`. That writes the
intermediate HTML next to the PDF. Open it in a browser — if it looks wrong
there, the problem is in the Markdown or the CSS; if it looks right there but
wrong in the PDF, the problem is pagination.


## Contents

- [Diagrams](#diagrams)
- [Layout](#layout)
- [Content fidelity](#content-fidelity)
- [Performance](#performance)

## Diagrams

**A diagram is missing and a box says "could not be rendered".**
Mermaid rejected the source. The exact parse error is on stderr. Common causes:
a node label containing unescaped `(`, `[`, `{` or `"` (wrap the label in quotes:
`A["a (b)"]`), a diagram type the installed Mermaid version doesn't know, or a
stray blank line inside the fence. The source is preserved in the PDF on purpose
— nothing is lost.

**Every diagram fails at once, or the warning says the library failed to load.**
No Mermaid available. Either vendor it (`scripts/setup.sh`), install it
(`npm i -g mermaid`), point `MERMAID_JS` at a `mermaid.min.js`, or connect to the
network so the CDN fallback works.

**A diagram is technically there but too small to read.**
Diagrams are scaled down to fit the printable area. The warning reports the size
the labels land at on the page, in points, and fires below `--min-diagram-pt`
(default 5.0pt) — points rather than a shrink percentage, because raising
`--mermaid-font-size` moves the two apart.

Mermaid output stays vector, so a shrunk diagram still zooms cleanly on screen;
the warning is about print. To make it readable at 100% the fix is in the source:
split it into two diagrams, switch `flowchart LR` to `flowchart TB`, shorten node
labels, or use `subgraph` to make the layout engine stack instead of sprawl.
`--landscape` helps a document where most diagrams are wide.

At A4 with the default 15px labels, a diagram past roughly 1300px of natural
width cannot reach 5pt however it is placed. Those have to be split.

**Diagram text uses the wrong font.**
`--mermaid-font 'Your Font, sans-serif'`. The font must be installed on the
machine doing the rendering; Chromium silently falls back otherwise.

**Diagram colours clash with the document.**
`--mermaid-theme` takes `neutral` (default), `default`, `forest`, `dark`, `base`.
`neutral` is greyscale and prints well in black and white.

---

## Layout

**A code block or table is cut off at the page edge.**
Long lines wrap by default, so this usually means content that can't wrap — a
very wide table. Reduce columns, use `--theme compact`, or `--landscape`.

**A block taller than one page is clipped.**
It shouldn't be: blocks taller than ~90% of a page are automatically allowed to
break across pages. If you hit a case where it still clips, the block is probably
inside something with `break-inside: avoid` from a custom stylesheet.

**Too many near-empty pages.**
Every `#` heading starts a new page once a document has two or more of them.
Turn it off with `--no-break-on-h1`.

**Table of contents page numbers are missing or wrong.**
Numbers come from matching heading text against the text of each rendered page,
which needs `pypdf` installed. Headings that are pure punctuation or emoji, or
duplicated word-for-word, can fail to match; the entry is then left blank rather
than given a wrong number. Renaming one of the duplicates fixes it.

**The cover page has a page number on it.**
`pypdf` is missing, so the cover couldn't be merged in as a separate unnumbered
page. `pip install pypdf`.

---

## Content fidelity

**Something in the source was transformed unexpectedly.**
The extension set is deliberately conservative: `~` subscripts are off so
`~/paths` survive, and smart quotes and symbol substitution are off entirely, so
`--` and `(c)` stay as typed. If you find a transformation that shouldn't happen,
it's a bug in the extension configuration in `scripts/md2pdf.py`, not something
to work around in the source file.

**Math renders as raw `$…$`.**
KaTeX isn't installed. Point `KATEX_DIST` at a `katex/dist` folder, or vendor it
at `assets/vendor/katex/`. Math is silently skipped rather than failing the
render.

**A local image doesn't appear.**
Paths resolve against the folder of the *first* input file. When concatenating
files from different folders, use paths relative to that first file, or absolute
ones.

---

## Performance

A render costs roughly a second plus ~0.2s per diagram. `--toc` doubles it — the
document is rendered twice, once to discover which page each heading lands on and
once to print the real numbers. Nothing is cached between runs.
