# Customization

## Contents

- [How the styles are layered](#how-the-styles-are-layered)
- [Variables](#variables)
- [Diagram sizing](#diagram-sizing)
- [Recipes](#recipes)
- [Adding a theme](#adding-a-theme)

## How the styles are layered

Four stylesheets are concatenated into the HTML, in this order — later ones win:

1. `assets/styles/theme-<name>.css` — CSS variables only (fonts, sizes, colours)
2. `assets/styles/base.css` — structure, spacing, print behaviour
3. Pygments styles for code, generated from `--pygments-style`
4. Anything passed with `--css` (repeatable)

Prefer `--css` over editing the shipped files: an override survives updates to
the skill and can live next to the project it belongs to.

## Variables

Set these in your override file inside a `:root { }` block.

| Variable | What it controls |
|---|---|
| `--body-font`, `--heading-font`, `--mono-font` | font stacks |
| `--body-size`, `--body-leading` | body type size and line height |
| `--mono-size`, `--table-size`, `--caption-size` | code, table, caption sizes |
| `--h1-size` … `--h4-size` | heading sizes |
| `--fg`, `--heading-fg`, `--muted-fg` | text colours |
| `--accent`, `--link` | accent bar, section numbers, links |
| `--rule`, `--rule-strong` | hairlines and borders |
| `--code-bg`, `--code-border` | code block and inline code |
| `--table-head-bg`, `--table-zebra` | table shading |
| `--note-bg`, `--warn-bg`, `--warn-border`, `--warn-accent` | admonitions |

Sizes in `pt` behave predictably in print; `px` also works (96px = 1in).

## Diagram sizing

A CLI flag rather than CSS, because it depends on the page geometry.

| Flag | Default | What it does |
|---|---|---|
| `--min-diagram-pt` | `5.0` | Warn when a diagram's labels end up smaller than this on the page, in points. Raise it if the document is meant to be printed; lower it if it will only ever be read on screen, where diagrams can be zoomed. |

It can also be set per document in the front-matter `pdf:` block:

```yaml
---
pdf:
  min_diagram_pt: 6
---
```

## Recipes

**Company colours and fonts**

```css
:root {
  --heading-font: "Söhne", "Helvetica Neue", sans-serif;
  --accent: #b4351f;
  --link:   #b4351f;
}
```

**Tighter margins for a long document**

```bash
scripts/md2pdf doc.md --margin-top 14mm --margin-bottom 16mm \
  --margin-left 14mm --margin-right 14mm
```

**A running header on every page**

```bash
scripts/md2pdf doc.md --header-text "Internal — do not distribute"
```

The header defaults to the document title from front matter. `--footer-text`
adds text at the bottom left, alongside the centred page number;
`--no-page-numbers` removes the number.

**Numbered sections**

`--number-sections` numbers `##`, `###` and `####` with CSS counters (1, 1.1,
1.1.1). `#` headings are treated as parts and stay unnumbered. Since the numbers
are generated at render time, the Markdown source stays clean.

**A different code colour scheme**

`--pygments-style` takes any Pygments style name: `friendly` (default), `bw`
(good for black-and-white printing), `xcode`, `nord`, `manni`. List them with:

```bash
./.venv/bin/python3 -c "from pygments.styles import get_all_styles; print(sorted(get_all_styles()))"
```

**Page-break control from the Markdown**

`base.css` defines a `.page-break` helper, usable through attribute lists:

```markdown
Some text.

<div class="page-break"></div>

Starts on a fresh page.
```

## Adding a theme

Copy an existing `theme-*.css`, change the variables, and pass the filename stem:
`assets/styles/theme-mine.css` → `--theme mine`. No code changes needed; the
script discovers themes from the folder and lists them if you mistype one.
