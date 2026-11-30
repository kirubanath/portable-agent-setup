#!/usr/bin/env python3
"""
md2pdf.py — render Markdown to a print-quality PDF with real Mermaid diagrams.

Pipeline:  Markdown -> HTML (python-markdown) -> Chromium (Playwright) -> PDF
Mermaid blocks are rendered in-page to vector SVG, so diagrams stay sharp and
their text stays selectable in the PDF.

The document's words are never edited. Only presentation is added.

Usage:
    python3 md2pdf.py doc.md
    python3 md2pdf.py doc.md -o out.pdf --toc --cover --theme sans
    python3 md2pdf.py part1.md part2.md -o book.pdf   # concatenated
    python3 md2pdf.py --check                          # verify dependencies
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import quote

SKILL_DIR = Path(__file__).resolve().parent.parent
STYLE_DIR = SKILL_DIR / "assets" / "styles"

MERMAID_CDN = "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"

PAGE_SIZES_MM = {  # width, height in millimetres
    "a4": (210.0, 297.0),
    "a5": (148.0, 210.0),
    "letter": (215.9, 279.4),
    "legal": (215.9, 355.6),
}

MM_PER_IN = 25.4
CSS_PX_PER_IN = 96.0


# --------------------------------------------------------------------------
# dependency discovery
# --------------------------------------------------------------------------

def _npm_roots() -> list[Path]:
    roots: list[Path] = []
    for cmd in (["npm", "root", "-g"], ["npm", "root"]):
        try:
            out = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
            if out.returncode == 0 and out.stdout.strip():
                roots.append(Path(out.stdout.strip()))
        except Exception:
            pass
    roots += [Path("/usr/lib/node_modules"), Path("/usr/local/lib/node_modules"),
              Path.home() / ".npm-global/lib/node_modules", Path.cwd() / "node_modules"]
    return [r for r in roots if r.is_dir()]


def find_mermaid_js() -> str | None:
    """Absolute path to a local mermaid.min.js, or None if we must use the CDN."""
    env = os.environ.get("MERMAID_JS")
    if env and Path(env).is_file():
        return str(Path(env).resolve())

    vendored = SKILL_DIR / "assets" / "vendor" / "mermaid.min.js"
    if vendored.is_file():
        return str(vendored)

    patterns = [
        "mermaid/dist/mermaid.min.js",
        "@mermaid-js/mermaid-cli/node_modules/mermaid/dist/mermaid.min.js",
    ]
    for root in _npm_roots():
        for pat in patterns:
            cand = root / pat
            if cand.is_file():
                return str(cand)
    return None


def find_katex() -> Path | None:
    """Directory containing katex.min.js / katex.min.css / fonts, if installed."""
    env = os.environ.get("KATEX_DIST")
    if env and (Path(env) / "katex.min.js").is_file():
        return Path(env)
    vendored = SKILL_DIR / "assets" / "vendor" / "katex"
    if (vendored / "katex.min.js").is_file():
        return vendored
    for root in _npm_roots():
        for cand in [root / "katex/dist", *root.glob("*/node_modules/katex/dist")]:
            if (cand / "katex.min.js").is_file():
                return cand
    return None


def check_environment(verbose: bool = True) -> bool:
    ok = True
    rows = []

    for mod, label in [("markdown", "python-markdown"), ("pymdownx", "pymdown-extensions"),
                       ("pygments", "Pygments"), ("yaml", "PyYAML"), ("playwright", "playwright")]:
        try:
            __import__(mod)
            rows.append(("OK", label, "installed"))
        except ImportError:
            ok = False
            rows.append(("MISSING", label, f"pip install {label}"))

    # asked in a subprocess: a failed browser lookup prints asyncio noise at
    # interpreter exit, which would clutter the report
    probe = ("from playwright.sync_api import sync_playwright;"
             "p = sync_playwright().start();"
             "print(p.chromium.executable_path); p.stop()")
    try:
        res = subprocess.run([sys.executable, "-c", probe],
                             capture_output=True, text=True, timeout=60)
        exe = Path(res.stdout.strip()) if res.stdout.strip() else None
        found = bool(exe and exe.exists())
        rows.append(("OK" if found else "MISSING", "Chromium browser",
                     str(exe) if found else "run scripts/setup.sh, or: "
                     "python3 -m playwright install chromium"))
        ok = ok and found
    except Exception:  # noqa: BLE001
        ok = False
        rows.append(("MISSING", "Chromium browser",
                     "run scripts/setup.sh, or: python3 -m playwright install chromium"))

    mjs = find_mermaid_js()
    rows.append(("OK" if mjs else "CDN", "mermaid.min.js",
                 mjs or f"not found locally — will load from {MERMAID_CDN} (needs network)"))

    kx = find_katex()
    rows.append(("OK" if kx else "OPTIONAL", "KaTeX (math)",
                 str(kx) if kx else "not found — $math$ will be left as plain text"))

    if verbose:
        for status, name, detail in rows:
            print(f"[{status:>8}] {name:<20} {detail}")
        print("\nReady." if ok else "\nSome required pieces are missing — see above.")
    return ok


# --------------------------------------------------------------------------
# markdown -> html
# --------------------------------------------------------------------------

FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)


def split_front_matter(text: str) -> tuple[dict, str]:
    m = FRONT_MATTER_RE.match(text)
    if not m:
        return {}, text
    try:
        import yaml
        data = yaml.safe_load(m.group(1)) or {}
        if not isinstance(data, dict):
            return {}, text
    except Exception:  # noqa: BLE001
        return {}, text
    return data, text[m.end():]


def _mermaid_fence(source, language, css_class, options, md, **kwargs):
    """Custom superfences handler: keep the diagram source, render it in-browser."""
    import html as _html
    caption = ""
    for key in ("caption", "title"):
        if options.get(key):
            caption = f'<figcaption>{_html.escape(str(options[key]))}</figcaption>'
            break
    return (f'<figure class="mermaid-block">'
            f'<div class="mermaid">{_html.escape(source)}</div>'
            f'{caption}</figure>')


def _mermaid_validator(language, inputs, options, attrs, md):
    for k, v in inputs.items():
        if k in ("caption", "title"):
            options[k] = v
        else:
            return False
    return True


def build_markdown(toc_depth: int, pygments_style: str):
    import markdown
    from pymdownx.superfences import fence_code_format  # noqa: F401  (kept for reference)

    extensions = [
        # listed individually rather than via `extra`, so that the superfences
        # config below (the Mermaid hook) actually reaches the extension
        "tables",
        "footnotes",
        "attr_list",
        "def_list",
        "abbr",
        "md_in_html",
        "pymdownx.betterem",
        "pymdownx.superfences",
        "sane_lists",
        "toc",
        "admonition",
        "pymdownx.highlight",
        "pymdownx.tasklist",
        "pymdownx.tilde",
        "pymdownx.magiclink",
        "pymdownx.arithmatex",
    ]
    configs = {
        "toc": {"toc_depth": f"1-{toc_depth}", "permalink": False},
        "pymdownx.highlight": {
            "use_pygments": True,
            "pygments_style": pygments_style,
            "noclasses": False,
            "linenums": False,
            "guess_lang": False,
        },
        "pymdownx.superfences": {
            "custom_fences": [{
                "name": "mermaid",
                "class": "mermaid",
                "format": _mermaid_fence,
                "validator": _mermaid_validator,
            }],
        },
        "pymdownx.tasklist": {"custom_checkbox": False, "clickable_checkbox": False},
        "pymdownx.tilde": {"subscript": False},          # keep ~/paths~ literal
        "pymdownx.magiclink": {"hide_protocol": False},
        "pymdownx.arithmatex": {"generic": True},
    }
    return markdown.Markdown(extensions=extensions, extension_configs=configs)


def render_toc(tokens: list, depth: int, page_map: dict | None) -> str:
    """Build our own TOC markup so we can add dot leaders and page numbers."""
    def walk(items, level):
        if not items or level > depth:
            return ""
        out = [f'<ul class="toc-level-{level}">']
        for it in items:
            title = it["name"]
            pageno = ""
            if page_map is not None:
                n = page_map.get(it["id"])
                pageno = f'<span class="pageno">{n}</span>' if n else '<span class="pageno"></span>'
            out.append(
                f'<li class="toc-l{level}"><a href="#{it["id"]}">'
                f'<span class="toc-text">{title}</span>'
                f'<span class="leader"></span>{pageno}</a></li>'
            )
            out.append(walk(it.get("children", []), level + 1))
        out.append("</ul>")
        return "".join(out)

    body = walk(tokens, 1)
    if not body:
        return ""
    return f'<nav class="toc"><h2>Contents</h2>{body}</nav>'


def render_cover(meta: dict) -> str:
    title = meta.get("title")
    if not title:
        return ""
    import html as _html
    bits = [f'<h1>{_html.escape(str(title))}</h1>']
    if meta.get("subtitle"):
        bits.append(f'<p class="subtitle">{_html.escape(str(meta["subtitle"]))}</p>')
    lines = []
    for key in ("author", "date", "version", "status"):
        if meta.get(key):
            lines.append(f'<div><strong>{key.capitalize()}</strong>&nbsp;&nbsp;'
                         f'{_html.escape(str(meta[key]))}</div>')
    if lines:
        bits.append(f'<div class="meta">{"".join(lines)}</div>')
    return f'<section class="cover"><div class="cover-rule"></div>{"".join(bits)}</section>'


# --------------------------------------------------------------------------
# html document assembly
# --------------------------------------------------------------------------

def read_style(name: str) -> str:
    path = STYLE_DIR / name
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def assemble_html(*, body_html: str, toc_html: str, cover_html: str, meta: dict,
                  args, base_href: str, has_math: bool) -> str:
    from pygments.formatters import HtmlFormatter

    theme_css = read_style(f"theme-{args.theme}.css")
    if not theme_css:
        raise SystemExit(f"Unknown theme '{args.theme}'. Available: "
                         + ", ".join(sorted(p.stem.replace('theme-', '')
                                            for p in STYLE_DIR.glob('theme-*.css'))))
    code_css = HtmlFormatter(style=args.pygments_style).get_style_defs(".highlight")
    extra_css = ""
    for p in args.css or []:
        extra_css += "\n" + Path(p).read_text(encoding="utf-8")

    body_classes = []
    if args.break_on_h1:
        body_classes.append("break-on-h1")
    if args.number_sections:
        body_classes.append("numbered")

    title = meta.get("title") or args.title or ""
    import html as _html
    return f"""<!DOCTYPE html>
<html lang="{_html.escape(str(meta.get('lang', 'en')))}">
<head>
<meta charset="utf-8">
<base href="{base_href}">
<title>{_html.escape(str(title))}</title>
<style>{theme_css}</style>
<style>{read_style('base.css')}</style>
<style>{code_css}</style>
<style>{extra_css}</style>
</head>
<body class="{' '.join(body_classes)}" data-math="{'1' if has_math else '0'}">
{cover_html}
{toc_html}
<main class="content">
{body_html}
</main>
</body>
</html>
"""


# --------------------------------------------------------------------------
# browser rendering
# --------------------------------------------------------------------------

RENDER_MERMAID_JS = r"""
async (opts) => {
  const nodes = Array.from(document.querySelectorAll('.mermaid'));
  const errors = [];
  if (typeof mermaid === 'undefined') {
    return { errors: [{ index: -1, message: 'mermaid library failed to load' }], count: nodes.length };
  }
  mermaid.initialize({
    startOnLoad: false,
    theme: opts.theme,
    securityLevel: 'loose',
    fontFamily: opts.fontFamily,
    themeVariables: { fontFamily: opts.fontFamily, fontSize: opts.fontSize },
    flowchart: { useMaxWidth: false, htmlLabels: true, curve: 'basis' },
    sequence: { useMaxWidth: false }, gantt: { useMaxWidth: false },
    class: { useMaxWidth: false }, state: { useMaxWidth: false },
    er: { useMaxWidth: false }, journey: { useMaxWidth: false },
    pie: { useMaxWidth: false }, mindmap: { useMaxWidth: false },
    timeline: { useMaxWidth: false }, quadrantChart: { useMaxWidth: false },
    xyChart: { useMaxWidth: false }, gitGraph: { useMaxWidth: false },
    requirement: { useMaxWidth: false }, sankey: { useMaxWidth: false }
  });
  for (let i = 0; i < nodes.length; i++) {
    const el = nodes[i];
    const src = el.textContent;
    try {
      const out = await mermaid.render('mmdgen-' + i, src);
      el.innerHTML = out.svg;
      if (out.bindFunctions) { try { out.bindFunctions(el); } catch (e) {} }
    } catch (err) {
      errors.push({ index: i, message: String((err && err.message) || err).split('\n')[0],
                    source: src.split('\n').slice(0, 3).join(' / ').slice(0, 160) });
      el.classList.add('mermaid-failed');
      el.innerHTML = '';
      const label = document.createElement('div');
      label.className = 'mermaid-error-label';
      label.textContent = 'Mermaid diagram could not be rendered — source kept below';
      const pre = document.createElement('pre');
      pre.className = 'mermaid-fallback';
      pre.textContent = src;
      el.appendChild(label);
      el.appendChild(pre);
    }
  }
  // mermaid leaves temporary measuring nodes behind when a diagram throws
  document.querySelectorAll('body > [id^="dmmdgen-"], body > .mermaidTooltip').forEach(n => n.remove());
  return { errors, count: nodes.length };
}
"""

FIT_TO_PAGE_JS = r"""
(geom) => {
  const { pageW, pageH, minPt } = geom;
  const notes = [];
  // 1. scale each diagram down to the printable area (never up)
  document.querySelectorAll('.mermaid-block svg').forEach((svg, i) => {
    const r = svg.getBoundingClientRect();
    const w = r.width, h = r.height;
    if (!w || !h) return;
    const k = Math.min(1, pageW / w, (pageH * 0.92) / h);
    svg.style.setProperty('max-width', 'none', 'important');
    svg.style.setProperty('width', (w * k) + 'px', 'important');
    svg.style.setProperty('height', (h * k) + 'px', 'important');

    // Whether a shrunk diagram is still usable depends on the size its labels
    // land at on the page, not on the shrink ratio. The two only track each
    // other while --mermaid-font-size is left at its default, so measure the
    // text: find the smallest real label and scale it by k.
    let base = Infinity;
    svg.querySelectorAll('text, tspan, .nodeLabel, .edgeLabel, foreignObject div, foreignObject span')
       .forEach(t => {
         if (!(t.textContent || '').trim()) return;
         const fs = parseFloat(getComputedStyle(t).fontSize);
         if (fs > 0) base = Math.min(base, fs);
       });
    if (!isFinite(base)) return;
    const pt = base * k * 0.75;   // css px -> points
    if (pt < minPt) {
      notes.push({ index: i, scale: Math.round(k * 100), pt: +pt.toFixed(2) });
    }
  });
  // 2. blocks taller than a page must be allowed to break, or Chromium clips them
  document.querySelectorAll('pre, table, blockquote, .mermaid-block, .admonition').forEach(el => {
    if (el.getBoundingClientRect().height > pageH * 0.9) {
      el.style.setProperty('break-inside', 'auto', 'important');
      el.style.setProperty('page-break-inside', 'auto', 'important');
    }
  });
  return notes;
}
"""


def render_pdf(html_path: Path, out_pdf: Path, *, args, geom: dict, mermaid_js: str | None,
               katex_dir: Path | None, has_math: bool, header_footer: bool = True) -> dict:
    """Render one HTML file to one PDF. Returns warnings, heading list, TOC length."""
    from playwright.sync_api import sync_playwright

    warnings: list = []
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--font-render-hinting=none",
                                          "--disable-lcd-text",
                                          "--allow-file-access-from-files"])
        page = browser.new_page(viewport={"width": int(geom["pageW"]),
                                          "height": int(geom["pageH"])})
        page.emulate_media(media="print")
        page.goto(html_path.as_uri(), wait_until="load")

        # --- math (optional) ---
        if has_math and katex_dir:
            css = (katex_dir / "katex.min.css").read_text(encoding="utf-8")
            css = css.replace("url(fonts/", f"url({(katex_dir / 'fonts').as_uri()}/")
            page.add_style_tag(content=css)
            page.add_script_tag(path=str(katex_dir / "katex.min.js"))
            auto = katex_dir / "contrib" / "auto-render.min.js"
            if auto.is_file():
                page.add_script_tag(path=str(auto))
                page.evaluate("""() => renderMathInElement(document.body, {
                    delimiters: [
                      {left: '\\\\[', right: '\\\\]', display: true},
                      {left: '\\\\(', right: '\\\\)', display: false},
                      {left: '$$', right: '$$', display: true},
                      {left: '$', right: '$', display: false}
                    ], throwOnError: false });""")

        # --- mermaid (skipped entirely when the page has no diagrams) ---
        if page.evaluate("() => document.querySelectorAll('.mermaid').length") > 0:
            if mermaid_js:
                page.add_script_tag(path=mermaid_js)
            else:
                page.add_script_tag(url=MERMAID_CDN)
            result = page.evaluate(RENDER_MERMAID_JS, {
                "theme": args.mermaid_theme,
                "fontFamily": args.mermaid_font,
                "fontSize": args.mermaid_font_size,
            })
            for err in result.get("errors", []):
                warnings.append(f"diagram #{err['index'] + 1}: {err['message']}")

        fit_notes = page.evaluate(FIT_TO_PAGE_JS, geom)
        for n in fit_notes or []:
            warnings.append(
                f"diagram #{n['index'] + 1} was scaled to {n['scale']}% to fit the page, "
                f"putting its labels at {n['pt']}pt — readable on screen if you zoom in, but "
                f"too small in print. Split it, shorten the node labels, or switch "
                f"flowchart LR to TB (or render with --landscape).")
        page.evaluate("""() => Promise.race([document.fonts.ready,
            new Promise((_, reject) => setTimeout(() => reject(new Error(
                'Timed out waiting for document fonts')), 15000))])""")

        heading_ids = page.evaluate(
            "() => Array.from(document.querySelectorAll('main h1,main h2,main h3,main h4'))"
            ".map(h => ({id: h.id, text: h.innerText.trim()}))")

        # how many pages the TOC itself occupies — needed to locate content pages
        toc_pages = page.evaluate(
            "(h) => { const t = document.querySelector('.toc');"
            " return t ? Math.max(1, Math.ceil(t.getBoundingClientRect().height / h)) : 0; }",
            geom["pageH"])

        pdf_opts = {
            "path": str(out_pdf),
            "print_background": True,
            "prefer_css_page_size": False,
            "margin": {"top": args.margin_top, "bottom": args.margin_bottom,
                       "left": args.margin_left, "right": args.margin_right},
            "display_header_footer": header_footer and (
                args.page_numbers or bool(args.header_text) or bool(args.footer_text)),
        }
        if args.page_size.lower() in ("a4", "a5", "letter", "legal"):
            pdf_opts["format"] = args.page_size.capitalize() if args.page_size.lower() != "a4" else "A4"
        if args.landscape:
            pdf_opts["landscape"] = True
        if pdf_opts["display_header_footer"]:
            pdf_opts["header_template"] = header_template(args)
            pdf_opts["footer_template"] = footer_template(args)

        page.pdf(**pdf_opts)
        browser.close()

    return {"warnings": warnings, "headings": heading_ids, "toc_pages": toc_pages}


def header_template(args) -> str:
    import html as _html
    if not args.header_text:
        return "<div></div>"
    return (f'<div style="width:100%;font-family:Helvetica,Arial,sans-serif;font-size:7.5pt;'
            f'color:#8b939c;padding:0 {args.margin_right} 0 {args.margin_left};'
            f'display:flex;justify-content:flex-end;">'
            f'<span>{_html.escape(args.header_text)}</span></div>')


def footer_template(args) -> str:
    import html as _html
    left = f'<span>{_html.escape(args.footer_text)}</span>' if args.footer_text else "<span></span>"
    if args.page_numbers:
        centre = ('<span><span class="pageNumber"></span> / '
                  '<span class="totalPages"></span></span>')
    else:
        centre = "<span></span>"
    return (f'<div style="width:100%;font-family:Helvetica,Arial,sans-serif;font-size:8pt;'
            f'color:#8b939c;padding:0 {args.margin_right} 0 {args.margin_left};'
            f'display:flex;justify-content:space-between;align-items:center;">'
            f'{left}{centre}<span></span></div>')


# --------------------------------------------------------------------------
# TOC page numbers (second pass)
# --------------------------------------------------------------------------

def map_headings_to_pages(pdf_path: Path, headings: list, skip_pages: int, offset: int) -> dict:
    """Find which printed page each heading lands on, by matching its text.

    `skip_pages` is the number of leading TOC pages to ignore — the TOC lists
    every heading, so searching from page 1 would match all of them there.
    """
    try:
        from pypdf import PdfReader
    except ImportError:
        return {}
    try:
        reader = PdfReader(str(pdf_path))
        pages = [re.sub(r"\s+", " ", (p.extract_text() or "")).strip().lower()
                 for p in reader.pages]
    except Exception:  # noqa: BLE001
        return {}

    mapping: dict[str, int] = {}
    cursor = max(0, skip_pages)
    for h in headings:
        needle = re.sub(r"\s+", " ", h["text"]).strip().lower()
        if not needle:
            continue
        needle = needle[:60]
        for i in range(cursor, len(pages)):
            if needle and needle in pages[i]:
                mapping[h["id"]] = i + 1 + offset
                cursor = i           # headings appear in order; never go backwards
                break
    return mapping


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def parse_args(argv=None):
    ap = argparse.ArgumentParser(
        prog="md2pdf.py",
        description="Render Markdown (with Mermaid diagrams) to a print-quality PDF.")
    ap.add_argument("inputs", nargs="*", type=Path, help="one or more .md files")
    ap.add_argument("-o", "--output", type=Path, help="output .pdf path")
    ap.add_argument("--check", action="store_true", help="verify dependencies and exit")

    ap.add_argument("--theme", default="default", help="default | sans | compact")
    ap.add_argument("--css", action="append", help="extra stylesheet (repeatable)")
    ap.add_argument("--pygments-style", default="friendly", help="code highlight style")

    ap.add_argument("--toc", dest="toc", action="store_true", help="add a table of contents")
    ap.add_argument("--toc-depth", type=int, default=3)
    ap.add_argument("--cover", action="store_true", help="add a cover page from front matter")
    ap.add_argument("--title", help="document title (overrides front matter)")
    ap.add_argument("--number-sections", action="store_true")
    ap.add_argument("--break-on-h1", dest="break_on_h1", action="store_true", default=None,
                    help="start each H1 on a new page (default: on when there are 2+ H1s)")
    ap.add_argument("--no-break-on-h1", dest="break_on_h1", action="store_false")

    ap.add_argument("--page-size", default="A4", help="A4 | Letter | A5 | Legal")
    ap.add_argument("--landscape", action="store_true")
    ap.add_argument("--margin-top", default="18mm")
    ap.add_argument("--margin-bottom", default="18mm")
    ap.add_argument("--margin-left", default="18mm")
    ap.add_argument("--margin-right", default="18mm")
    ap.add_argument("--no-page-numbers", dest="page_numbers", action="store_false", default=True)
    ap.add_argument("--header-text", default=None)
    ap.add_argument("--footer-text", default=None)

    ap.add_argument("--mermaid-theme", default="neutral",
                    help="mermaid theme: neutral | default | forest | dark | base")
    ap.add_argument("--mermaid-font", default='Inter, "Helvetica Neue", Arial, sans-serif')
    ap.add_argument("--mermaid-font-size", default="15px")
    ap.add_argument("--min-diagram-pt", type=float, default=5.0,
                    help="warn when a diagram's labels end up smaller than this "
                         "on the page, in points (default: 5.0)")

    ap.add_argument("--keep-html", action="store_true", help="keep the intermediate HTML")
    ap.add_argument("--quiet", action="store_true")
    return ap.parse_args(argv)


def apply_front_matter_defaults(args, meta: dict, argv: list[str]):
    """Front-matter `pdf:` block sets defaults; explicit CLI flags still win."""
    cfg = meta.get("pdf") or {}
    if not isinstance(cfg, dict):
        return
    given = {arg.split("=", 1)[0] for arg in argv if arg.startswith("--")}
    simple = ["theme", "toc_depth", "page_size", "pygments_style", "mermaid_theme",
              "margin_top", "margin_bottom", "margin_left", "margin_right",
              "header_text", "footer_text", "mermaid_font", "mermaid_font_size",
              "min_diagram_pt"]
    flags = ["toc", "cover", "number_sections", "landscape", "break_on_h1", "page_numbers"]
    for key in simple + flags:
        if key in cfg and not ({f"--{key.replace('_', '-')}", f"--no-{key.replace('_', '-')}"} & given):
            setattr(args, key, cfg[key])


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    args = parse_args(argv)

    if args.check:
        return 0 if check_environment() else 1
    if not args.inputs:
        print("error: no input files (use --check to verify the setup)", file=sys.stderr)
        return 2

    for p in args.inputs:
        if not p.is_file():
            print(f"error: no such file: {p}", file=sys.stderr)
            return 2

    # ---- read sources -----------------------------------------------------
    meta: dict = {}
    sections: list[str] = []
    for i, path in enumerate(args.inputs):
        raw = path.read_text(encoding="utf-8")
        fm, text = split_front_matter(raw)
        if i == 0:
            meta = fm
        sections.append(text)

    apply_front_matter_defaults(args, meta, argv)

    md = build_markdown(args.toc_depth, args.pygments_style)
    body_parts = []
    toc_tokens: list = []
    for text in sections:
        md.reset()
        body_parts.append(f'<section class="doc">{md.convert(text)}</section>')
        toc_tokens.extend(getattr(md, "toc_tokens", []) or [])
    body_html = "\n".join(body_parts)

    if args.break_on_h1 is None:
        args.break_on_h1 = len(re.findall(r"^# ", "\n".join(sections), re.M)) >= 2

    has_math = bool(re.search(r'class=["\'][^"\']*\barithmatex\b', body_html))
    katex_dir = find_katex() if has_math else None
    mermaid_js = find_mermaid_js()
    n_diagrams = body_html.count('class="mermaid"')

    if args.header_text is None and meta.get("title"):
        args.header_text = str(meta["title"])

    cover_html = render_cover({**meta, **({"title": args.title} if args.title else {})}) if args.cover else ""

    out_pdf = args.output or args.inputs[0].with_suffix(".pdf")
    out_pdf = Path(out_pdf).resolve()
    out_pdf.parent.mkdir(parents=True, exist_ok=True)

    # geometry of the printable area, in CSS pixels
    pw, ph = PAGE_SIZES_MM.get(args.page_size.lower(), PAGE_SIZES_MM["a4"])
    if args.landscape:
        pw, ph = ph, pw

    def mm(value: str) -> float:
        v = str(value).strip().lower()
        num = float(re.sub(r"[a-z]+$", "", v) or 0)
        if v.endswith("in"):
            return num * MM_PER_IN
        if v.endswith("cm"):
            return num * 10
        if v.endswith("px"):
            return num / CSS_PX_PER_IN * MM_PER_IN
        return num  # mm / bare number

    geom = {
        "pageW": (pw - mm(args.margin_left) - mm(args.margin_right)) / MM_PER_IN * CSS_PX_PER_IN,
        "pageH": (ph - mm(args.margin_top) - mm(args.margin_bottom)) / MM_PER_IN * CSS_PX_PER_IN,
        "minPt": float(args.min_diagram_pt),
    }

    base_href = args.inputs[0].resolve().parent.as_uri() + "/"
    tmpdir = Path(tempfile.mkdtemp(prefix="md2pdf-"))
    html_path = tmpdir / "document.html"

    # A cover page is printed on its own, without header/footer, and merged in
    # front — so it carries no page number and numbering starts at the contents.
    can_merge = False
    if cover_html:
        try:
            import pypdf  # noqa: F401
            can_merge = True
        except ImportError:
            can_merge = False
    inline_cover = cover_html if (cover_html and not can_merge) else ""
    page_offset = 1 if inline_cover else 0   # inline cover occupies printed page 1

    def write_html(page_map: dict | None):
        toc_html = render_toc(toc_tokens, args.toc_depth, page_map) if args.toc else ""
        html_path.write_text(
            assemble_html(body_html=body_html, toc_html=toc_html, cover_html=inline_cover,
                          meta=meta, args=args, base_href=base_href, has_math=has_math),
            encoding="utf-8")

    def render(target: Path, header_footer: bool = True) -> dict:
        return render_pdf(html_path, target, args=args, geom=geom, mermaid_js=mermaid_js,
                          katex_dir=katex_dir, has_math=has_math, header_footer=header_footer)

    body_pdf = tmpdir / "body.pdf" if can_merge else out_pdf
    try:
        write_html(None)
        info = render(body_pdf)
        warnings = info["warnings"]

        # second pass: put real page numbers into the table of contents
        if args.toc and info["headings"]:
            page_map = map_headings_to_pages(
                body_pdf, info["headings"],
                skip_pages=info["toc_pages"] + page_offset, offset=0)
            if page_map:
                write_html(page_map)
                warnings = render(body_pdf)["warnings"]

        if can_merge:
            from pypdf import PdfWriter
            cover_html_path = tmpdir / "cover.html"
            cover_html_path.write_text(
                assemble_html(body_html="", toc_html="", cover_html=cover_html, meta=meta,
                              args=args, base_href=base_href, has_math=False),
                encoding="utf-8")
            cover_pdf = tmpdir / "cover.pdf"
            render_pdf(cover_html_path, cover_pdf, args=args, geom=geom, mermaid_js=None,
                       katex_dir=None, has_math=False, header_footer=False)
            writer = PdfWriter()
            writer.append(str(cover_pdf), pages=(0, 1))   # cover is one page
            writer.append(str(body_pdf))
            with open(out_pdf, "wb") as fh:
                writer.write(fh)

        if args.keep_html:
            kept = out_pdf.with_suffix(".html")
            shutil.copy(html_path, kept)
            if not args.quiet:
                print(f"kept HTML: {kept}")
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)

    if not args.quiet:
        pages = "?"
        try:
            from pypdf import PdfReader
            pages = len(PdfReader(str(out_pdf)).pages)
        except Exception:  # noqa: BLE001
            pass
        print(f"wrote {out_pdf}  ({pages} pages, {n_diagrams} diagram(s), theme={args.theme})")
        if not mermaid_js and n_diagrams:
            print("note: mermaid was loaded from the CDN (no local copy found)")
    for w in warnings:
        print(f"WARNING  {w}", file=sys.stderr)
    return 1 if warnings else 0


if __name__ == "__main__":
    sys.exit(main())
