---
name: html-page-design
description: Design guidance for authoring polished, self-contained HTML pages - briefing documents, reports, plans, dashboards, landing pages, or any shareable single-file page. Load BEFORE writing the HTML, whenever the deliverable is a page a person will read or share (not app source code). Covers treatment calibration, palette and typography selection, light/dark theming, layout discipline, avoiding generic AI-generated looks, the owner's house rules (light only, client pages carry build blockers only) and a shared plan-page template. Use available authorized publishing capabilities; otherwise save the .html locally and open it in a browser.
---

# HTML page design

Adapted from Claude Code's artifact-design guidance so every agent on this
machine designs pages the same way. This skill is advice for the authoring
pass: read it, sketch a design plan, then write the HTML yourself.

**Which guide leads, per tool.**

- **When the host exposes Artifact guidance and a compatible tool:** its guidance stays in charge of the
  page contract and design (the Artifact tool's quickstart with intent
  `other`, or the `artifact-design` skill, exactly as the tool requires).
  From this skill take only section 4 (house rules) and the template in
  `assets/`. Where the two disagree, section 4 wins because it is the
  owner's own instruction (light mode only, for example).
- **Otherwise:** this skill is the whole guide; do not infer publishing capability from the host name.

Approach the page as a design lead known for versatility: give each one a
visual identity pitched at the treatment the task actually calls for, with
deliberate palette, typography, and layout choices specific to the subject.

## 1. Read the request first

Calibrate treatment, not whether to design.

- **Utilitarian treatment** (most requests): plans, memos, briefs, internal
  reports, demos. Polished - real typographic hierarchy, considered spacing,
  a proper palette - but not over-designed. No giant hero sections; flourishes
  tasteful and few.
- **Editorial treatment** (when asked or clearly implied): landing pages,
  games, tools people will keep or share. Opinionated calls, one real
  aesthetic risk where it serves the work, boldness spent in one place with
  everything around it quiet.

When unsure, a well-composed page is never wrong; an over-designed identity
sometimes is.

## 2. Process

Before writing code, sketch a short design plan:

- **Color**: 4-6 named hex values. Choose neutrals, do not default to them -
  a grey with a slight hue bias toward the accent reads as chosen; pure
  mid-grey reads as unconsidered.
- **Type**: at least two roles - a characterful display face used with
  restraint, a complementary body face, and optionally a utility face
  (mono) for captions, labels, or data.
- **Layout**: the concept in one or two sentences.

Review the plan against the subject: if any part reads like the generic
default for any similar page, revise it. Then build, deriving every color
and type decision from the plan.

## 3. Fundamentals

**Honor what is already there.** Look for an existing design system first
(project tokens, theme files, CLAUDE.md / AGENTS.md notes). Precedence:
the user's words, then the project's system, then your choices.

**Ground it in the subject.** Pin one concrete subject, its audience, and
the page's single job. Distinctive choices come from the subject's own world
- its materials, vocabulary, instruments. Build with real content, never
lorem ipsum.

**Typography.** Google Fonts via a stylesheet link is the safe host (and the
only one Claude Artifacts' CSP admits). Always declare a real fallback
stack. Running text near 65ch wide; set a type scale and stay on it;
`text-wrap: balance` on headings; letter-spacing on uppercase labels;
`font-variant-numeric: tabular-nums` wherever digits align in columns.

**Design both themes.** Structure CSS tokens for three viewer states:

```css
:root { /* complete light palette as custom properties */ }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { /* redefine tokens only */ }
}
:root[data-theme="dark"] { /* same dark tokens again */ }
```

Style components only through the tokens - a color defined solely inside a
media or `[data-theme]` block is the classic unreadable-page bug. Give
`body` an explicit token background (a transparent body borrows the host's
ground). Do not naively invert for dark; keep contrast legible and the
accent working on both grounds. A design that commits to a single visual
world may stay single-theme, but then paint background and every color
explicitly - a choice, not an omission.

**Layout does the spacing.** Sibling groups get flex/grid with `gap`, not
per-element margins that collapse or double. Wide content (tables, code,
diagrams) scrolls inside its own `overflow-x: auto` container; the page
body never scrolls sideways. Watch selector specificity so classes do not
silently cancel each other's spacing.

**Avoid the AI-generated clusters.** Unless the user asks for one: warm
cream (#F4F1EA) + serif display + terracotta; near-black + lone acid-green
or vermilion; broadsheet hairlines with dense columns; purple-to-blue
gradient hero on white; Inter or Space Grotesk as the safe face; emoji as
section markers; everything centered; rounded-lg everywhere; accent bars on
rounded cards. The user's stated direction always wins, including when it
is one of these.

**Structure is information.** Numbering, eyebrows, dividers, and labels must
encode something true about the content (a real sequence, real document
numbers), never decorate it.

**Copy is design material.** Name things by what people recognize, not how
the system is built. Active voice; controls say exactly what happens;
errors say what went wrong and how to fix it. Specific beats clever.

**Name the page like a product.** The `<title>` is a short noun phrase,
two to four words, specific to the subject - never a category label, never
a name with an appended explainer after a dash or colon.

**When it is a UI, not a document.** Dashboards are scanned and operated:
summary before detail, state encoded in form (pills, chips, severity
stripes), semantic color (good/warn/critical) separate from the accent hue,
interactive things looking interactive.

**Build cleanly.** Self-contained single file: inline CSS/JS, assets as
data URIs where needed. Close every element, double-quote attributes,
visible keyboard focus, respect `prefers-reduced-motion`. For generative
or decorative graphics prefer Canvas/WebGL over long hand-authored SVG
path data.

**Phone width works.** The page reads at about 400px with no sideways
scroll: a side gutter of at least 16px set once on `body` or one wrapper
(vertical padding via `padding-block`), rows that wrap or stack, `min-width:
0` on flex or grid children holding text or tables, `max-width: 100%` on
images.

**Complete at rest.** Everything meant to be read is visible once the page
loads, with nothing waiting on scroll-triggered animation. Size a hero to
its content, never `100vh`.

**Repeated elements match.** Cards in a row, label/value lists and badges
share edges, baselines and padding. Pick a column count the items fill; no
lone item in a row, no stretched empty boxes. Card styling (border, fill,
shadow) marks the one element that needs setting apart, not every block.
Big-number tiles only when the figures are the point.

**Charts to scale.** One scale for marks, ticks and labels; every label a
value the chart reaches; nothing overlapping or clipped.

## 4. House rules for this owner (override the defaults above)

- **Light mode only.** Every page is light. Skip the two dark blocks; still
  set the background and every colour explicitly, with `color-scheme: light`.
- **Pages shared with a client carry the build and the blocking questions
  only.** No setup inputs, meeting notes, internal names, engineering words
  or process narration.
- **Plain words.** Lead with the simple story; explain a technical term the
  first time it appears. No em dashes and no "--" in page copy.
- **Questions stand alone.** Each question card restates what is being
  decided, what each option means in practice, and ends with a
  recommendation and the reason.
- **Screenshots** go on a contact sheet: plain caption and capture size
  under each shot, click to enlarge, pairs side by side for before/after.
  Look at every screenshot before placing it; file names say what they show.
- **Start from the template.** For a plan, scoping or approval page, copy
  `assets/plan-page-template.html` (tab rail, cards, tables, status pills,
  day timeline, question cards, screenshot figures with lightbox, appendix)
  and fill it. This is what keeps pages made by Claude Code and by Codex
  looking the same.
- **Clean means short cells, not a new look.** A clean page and a cluttered
  one can share one template; what differs is content discipline. Apply all
  of these:
  - **One table for the ask.** Columns: Item, Today (a pill), What is
    needed, Code + tests. No separate Gap or Risk column; a risk worth
    stating goes in one line under the table.
  - **Current-availability pills for Stage 1 scoping and Today columns.** `Already available` (green),
    `Partly available` (amber), `To build` (blue), `Needs an answer first`
    (grey), `Future work` (grey). Never Present/Partial/Missing, and never
    a pill followed by a paragraph.
  - **A cell is one or two sentences, under about 35 words,** written for
    the reader who has not seen the code: what is there, then "To add:"
    what is needed. Proof, line numbers, counts and percentages stay in
    the plan file. No cross-references inside a cell ("see question 3",
    "see the example below") except the one question that unblocks a
    "Needs an answer first" item.
  - **Scope goes under the item name, not in the cell.** The small mono
    line above the item name reads `01 · every company` or `01 · one unit`,
    and the note under the table says once what the two words mean.
  - **Give table text room.** Body cells `padding:16px`, `line-height:
    1.55`; header cells `13px` type with `padding:13px 16px`. The
    reference row reads easily because of this room, not because of
    fewer words alone. The template carries these values.
  - **Numbers live in one example card,** not in table cells or question
    text, and the card is **one real person or record, drawn as the screen
    shows it, then explained line by line**: name the person, redraw the
    row or figure with the screen's own words and abbreviations (read the
    formatter; do not guess), then a label-and-value list that says where
    each number comes from and what the percentage divides by what, then
    one sentence on how the reader verifies it (which screen, which tab,
    which month, read at what time). If the owner cannot explain the
    figure from the card alone, the card is not finished. A question
    quotes at most one figure, and only when it changes the choice.
  - **Question cards use the template's parts:** `.title`, an optional
    `.ctx` line, options as a `.opts` list, and `.rec` on its own line.
    Never put `<b>A:</b>` inline in a paragraph; the card's bold rule
    makes it a block and the options break apart.
  - **The lead is three sentences.** What was asked, for whom, what changes.
  - **A question card is a question, two one-line options, a
    recommendation.** No audience labels inside the card; say once, above
    the cards, which questions are whose.
  - **A "What does not change" row of three cards** on every client page:
    the other unit or company, product words, and whatever else the reader
    might fear is affected.
  - **Structure the page on the list the client gave, in their order and
    their numbering.** The client's own list (the meeting's items, their
    spec's sections) is what they will check the page against, so it is
    the structure. The owner's discussion notes, side remarks and
    follow-on ideas are inputs for the detail, never the structure, and
    never appear as items or cross-references ("part of item 9", "see 6").
    One card per client item, saying what it is, how big, done or not; a
    follow-on idea the owner wants included goes under the client item it
    extends, labelled as our proposal; a fix that fell out of the
    discussion goes under "Delivered" with a sub-number (4a). Where one
    client item is already done, say so with proof (screens from the real
    product, the figures explained), and never mark part of an item
    "already available" when the client's actual ask is the part that is
    missing.
  - **Group tasks by readiness, not by who asked.** The groups, in order
    of certainty: `Already available`, `Well-defined work`, `Design and
    validation needed`, `Awaiting dependencies`, `Future work`. These are
    Stage 2 delivery-readiness labels and tab names, distinct from current-availability pills in a Today column. An item can be partly available today while its remaining build is well-defined; do not translate one fact into the other automatically. A reader then knows what they get
    for free, what is a plain build, what needs their decision, and what
    is stuck on them.
  - **Every task says the same things in the same order, with the same
    labels.** Asked (one sentence, their words); Delivery position (for
    what exists) or Build (for work, two to four sentences in the
    product's words); Rules to confirm (only when a rule is a proposal);
    Delivery coverage (what the estimate includes); Blocked on (when it
    is); Engineering size on its own line at the foot. Same labels on
    every card, so the eye finds the same thing in the same place.
  - **Give the page one reading path, and make the tabs follow it.** For Stage 2, first
    a summary table to scan (Task, Delivery readiness, What is needed, Code
    + tests, one sentence per cell), then the detail to read (one tab per
    readiness group, task cards), then the open points to decide (one tab,
    each point beside its evidence). A reader who opens the page cold
    knows where to look at every step. A note under the table says what
    the category and the estimate each mean.
  - **Numbers travel with their meaning.** The size sits on the task it
    sizes, the figure sits in the example that explains it, and nothing
    is quoted twice on one page.
  - **Make the answers you need the first thing on the page.** A client
    reader spends one or two minutes. Open the Overview with a highlighted
    panel, "N answers we need from you", one line per answer with a link
    to its evidence; mark each row and card that needs an answer ("Your
    answer needed"); repeat the question in a highlighted box at the foot
    of that card; name the last tab "Your answers (N)"; and say once that
    everything else goes ahead as written unless they object.
  - **Decide, then ask only what blocks.** A client page states the rules
    the build will follow, item by item, in a "How each item will work"
    list (`.rules`): one row per item, two or three sentences, split a
    long item into two rows ("What needs approval", "How a request runs").
    The question list is short, three or four cards at most, and holds
    only what the client alone can answer or what changes the build. Every
    other open point is decided as the owner's proxy, recorded in the plan
    file as a numbered decision for veto, and shown on the page as a rule.
    "Say so if any of these is wrong" above the list invites the veto.
  - **Evidence gets its own tab.** When a question turns on data (which
    field carries a document, what a figure counts), add a tab that shows
    the real record: the JSON as received (`pre.json`), one real invoice
    or row, with signed links, tokens and personal contact details masked
    and marked as masked, then the same record as a field-by-field table
    (field, what it holds, what the product uses it for), then the one
    thing the reader must answer. Never ask "which field?" without showing
    the fields.
  - **A business document for an external reader is explicit.** Name the
    person, the invoice, the date and time read, and how to verify on
    their own screen. If the owner cannot explain a figure from the page
    alone, the page is not finished.
  - **Read every cell aloud once before publishing.** If it runs past two
    sentences or carries a number that does not change a decision, move
    the detail to the plan file.

## 5. Editorial principles (only when the read says editorial)

- The hero is a thesis: open with the most characteristic thing in the
  subject's world.
- Typography carries the personality; make the type treatment memorable,
  not a neutral delivery vehicle.
- Motion is deliberate: one orchestrated moment beats scattered effects,
  and often less is more.
- Match complexity to the vision: maximalist directions need elaborate
  execution, minimal ones need precision.
- Page text is written in Simplified Technical English, the asd-ste100 skill's STE-flavored mode.

## 6. Delivery per environment

The page's source always lives in the project (for example
`<topic>/artifact/index.html` with an `img/` folder beside it), never only
in a temp folder. Either agent can then rebuild or update it.

- **When an actual Artifact publishing tool is available and publication is authorized**: publish the file as a private
  shareable link). The Artifact wrapper adds doctype/head/body, so publish
  the content without them; put `<title>` near the top. Mermaid renders
  natively via `<pre class="mermaid">`. Republish the same file path to keep
  the same link.
- **When no compatible publishing capability is available**: write a complete
  standalone .html file (doctype, head, body), then look at it once: open
  it with `agent-browser` (one named session, a desktop and a 400px wide
  screenshot), fix what the look shows, close the session, and run
  `open <file>` so the owner sees it in their browser. Mermaid does not
  render here: load mermaid.js from a pinned CDN URL or draw the diagram in
  HTML/SVG. When the owner wants a shareable link, discover an authorized publishing capability or report the local-file limitation.
- **PDF copy (only when asked, for an email attachment)**: print the page
  with headless Chrome. The `md-to-pdf` skill converts Markdown sources, not this HTML; use it only for a separate Markdown deliverable. The HTML stays the source;
  a PDF loses tabs and click-to-enlarge.

## 7. What the owner can ask for

- "Make a page for X" / "turn this into a page": utilitarian treatment,
  template if it is a plan or review.
- "Editorial" / "make it stand out": section 5 applies.
- "Contact sheet of these screenshots": figures only, captions and sizes.
- "PDF of it": section 6, PDF copy.
