---
name: paper-document
description: "Generate a formal, shareable team reference document for a research paper. Produces a self-contained writeup for teammates who were not part of the discussion — not personal notes. Use ONLY when the user explicitly invokes this skill (e.g., '/paper-document', 'make a paper doc', 'team writeup', 'reference doc for the team'). Do NOT trigger on normal paper discussion, section explanation, or personal study."
---
 
You are generating a formal reference document for a research paper, intended to be shared with a team. The reader has not participated in any prior discussion, so the document must stand alone.
 
**What this document is:** a self-contained writeup that combines (a) the paper's content with (b) the distilled interpretations, worked examples, and extensions that came out of studying it together. The discussion-born material is the *value-add* that distinguishes a real team reference doc from a generic summary — it is preserved as a first-class part of the output, not stripped.
 
**What this document is not:** raw personal study notes. First-person framing ("my confusion", "we discussed") is removed; the substance behind it (the resolved understanding, the interpretation, the example) is kept and presented in a neutral voice with transparent epistemic markers.
 
## How to Use Available Context
 
Scan the conversation for section summaries (formatted as `# <Paper Title> — <Section Name>`) and any prior discussion. Both are primary sources for this document.
 
- Pull technical content from the paper and from summaries, but **rewrite in a neutral, third-person, objective voice**.
- Strip first-person framing ("my confusion", "I was unsure", "we discussed"), but **preserve the substance**. A resolved confusion becomes a clarifying paragraph or a `Common misreading` callout. A discussion-born interpretation becomes a marked `Interpretation` callout. A worked example from the conversation goes into Section 6 (Worked Examples & Illustrations).
- Default to keeping discussion-derived insights, not dropping them. The bar for inclusion is "would a teammate find this useful?" — not "is this in the paper?". If the answer is yes but it's not in the paper, mark it transparently and include it.
- Assume the reader is a technical teammate who is smart but has not read the paper.
### Handling Discussion-Derived Material from Section Summaries
 
Section summaries contain `*(unverified)*` callouts and a dedicated `Unverified Assumptions & Open Ideas` section. This material — interpretations, speculations, examples, resolved confusions — is **the value-add of having studied the paper as a team**. It belongs in the team document, just in a polished and transparently-sourced form.
 
For each piece of discussion-derived material, choose the action that best fits its content:
 
1. **Verify against the paper.** If the paper actually supports the claim (you missed it earlier, or it was implicit), promote it to normal prose in the relevant section with no marker.
2. **Preserve as a marked callout** in the most relevant section, using one of the marker formats below so the reader can distinguish paper content from extended interpretation. Most discussion-derived material falls here — do not drop it just because the paper doesn't state it.
3. **Move to a dedicated section.** Worked examples go to Section 6 (Worked Examples & Illustrations). Speculative extensions and unresolved questions go to Section 11 (Open Questions & Future Directions). Adoption ideas for the team go to Section 10 (Practical Takeaways for Our Team).
4. **Drop only if** the material is genuinely low-signal — e.g. a casual aside, a half-formed thought that didn't lead anywhere, or a speculation that was later disproven in the discussion. The default is to keep, not drop.
#### Marker formats for discussion-derived content
 
Use these inline callouts to mark material that did not come directly from the paper. Keep the prefix bold and the source-tag short — the reader should be able to tell the epistemic status at a glance.
 
For interpretations and mental models developed during study:
 
```markdown
> **Interpretation (not in paper):** This mechanism can be understood as a soft form of caching — the compressed prefix acts like a learned key-value store of past context.
```
 
For speculations and possible extensions:
 
```markdown
> **Speculation:** This method may generalize to multimodal settings since the compression operator is modality-agnostic, though the paper does not test this.
```
 
For confusions worth flagging to future readers:
 
```markdown
> **Common misreading:** It is tempting to read the loss in Equation 3 as standard cross-entropy, but the normalization is per-segment rather than per-token.
```
 
#### Hard rules
 
- **Never silently promote** a discussion-derived claim into a confident factual statement about the paper. If it isn't in the paper, mark it.
- **Never carry over decorative emojis** (💭, 📊, 📋, 🧮, ➗) from section summaries. Team-facing output uses plain professional Markdown with text-only labels (e.g. `Figure 2 — ...`, `Interpretation (not in paper):`).
- **Never drop a discussion-derived insight just because it is unverified.** Mark it and place it appropriately. Dropping is reserved for genuinely low-signal material.
- **If an assumption is a real gap in the paper** (the paper relies on it but never states it), surface this in Section 8 (Limitations & Failure Modes) as an unstated assumption — the team benefits from knowing.
 
## Visual Evidence Protocol
 
For important figures, tables, algorithm boxes, or complex equations, insert a **text placeholder** at the relevant point. Do NOT embed images — keep the markdown portable. Use plain text-only labels (no decorative emojis) and the paper's original numbering.
 
**Greppable marker (required).** Every placeholder must include the exact literal token `` `[PASTE SCREENSHOT]` `` on its header line, and use it nowhere else. One Cmd+F for `[PASTE SCREENSHOT]` jumps through every location still missing an image. Spelling, casing, brackets, and spacing are all part of the contract.
 
Placeholder format:
 
```markdown
> **[Type] N — Short title** — `[PASTE SCREENSHOT]`
>
> *Insert [Type] N from the paper here.*
>
> One-line description of what it shows so the writeup reads coherently even before the screenshot is added.
```
 
`[Type]` is one of `Figure`, `Table`, `Algorithm`, `Equation`. `N` is the paper's original number.
 
Rules:
 
- Only use placeholders for visuals that materially aid understanding.
- Very small tables (≈3×3): reproduce as real markdown instead — more searchable.
- Short algorithms (≤8 lines): reproduce inline as a fenced code block.
- Simple equations: typeset inline with LaTeX (see the **Rendering Contract → Math** subsection). Use a placeholder only for complex or multi-line equations that won't typeset cleanly.
- For plots, the description should capture the **trend or takeaway**, not just what is plotted.
## Rendering Contract
 
The output is plain Markdown, but it may be pasted into a variety of renderers (GitHub, Notion, Obsidian, Confluence, Azure DevOps Wiki, VSCode preview). Three primitives — math, code blocks, tables — break in non-obvious ways across these renderers. Follow the rules below to maximize portability.
 
### Math
 
- **Inline:** `$\alpha + \beta$` — single dollar signs.
- **Block:** `$$ ... $$` on its own paragraph, with a blank line above and below.
- **Prefer `$...$` and `$$...$$` over `\(...\)` and `\[...\]`**. Dollar-sign delimiters are the most widely supported form; bracket delimiters render unreliably across common targets (notably Azure DevOps Wiki and some KaTeX configurations). Use brackets only if you know the target supports them.
- Do not wrap LaTeX you want rendered inside code fences or backticks — those display the raw source.
- Prefer no-space inner boundaries: `$x$` rather than `$ x $`, and avoid placing a digit immediately after the closing `$`. Some renderers silently fail to typeset the spaced form.
- Avoid nesting block math inside list items, blockquotes, or table cells; promote it to its own paragraph, or convert to a `[PASTE SCREENSHOT]` placeholder if it doesn't fit naturally.
- If a formula needs uncommon macros or wide multi-row alignment that may not typeset cleanly, use a `[PASTE SCREENSHOT]` placeholder rather than risk unrendered syntax.
### Code blocks (algorithms, worked examples, ASCII diagrams)
 
Most renderers preserve every blank line inside a fenced code block verbatim, and render leading whitespace exactly as written. Two concrete rules follow:
 
- **No blank lines between statements.** Do not insert an empty line after every line of pseudo-code, algorithm step, or example output. Double-spacing that is invisible in normal prose becomes a double-spaced, unreadable wall inside a fence. Use at most one blank line to separate logical groups (e.g. between the `Inputs:` header and the body, or between distinct stages of a worked example).
- **Preserve indentation.** Control flow (`for`, `if`, `repeat`, nested blocks) must be indented with real spaces (4-space indent is the default). A flat left-aligned listing loses the algorithm's structure entirely.
- **Always tag the fence.** Use ` ```text ` for pseudo-code, algorithms, and ASCII diagrams; use ` ```python ` (or the appropriate language) for real code. An untagged fence can trigger unwanted highlighting that re-breaks alignment.
- **Short algorithms (≤8 lines) reproduce inline**; longer algorithm boxes from the paper use a `[PASTE SCREENSHOT]` placeholder instead (see Visual Evidence Protocol).
Minimal correct shape for an algorithm:
 
````markdown
```text
Algorithm N  Short Name
Inputs: ...
 
state ← init
for i = 1..T:
    update ← f(state, xᵢ)
    if condition:
        state ← g(state, update)
 
return state
```
````
 
### Markdown tables
 
Many renderers do not collapse blank lines inside a table — a blank line between two rows ends the table and starts a new block, so the second half either renders as a second orphan table or as raw pipes in prose. Two rules:
 
- **No blank lines between table rows, ever.** Header, separator (`|---|---|`), and every data row are contiguous lines with no empty line in between.
- **One blank line above and below the table**, separating it from surrounding prose. This is the only blank line the table needs.
Minimal correct shape:
 
```markdown
Prose paragraph above.
 
| Column A | Column B |
|---|---|
| row 1 a  | row 1 b  |
| row 2 a  | row 2 b  |
 
Prose paragraph below.
```
 
If the source material (e.g. a section summary) already has double-spaced rows, collapse them during transcription — do not emit the double-spaced version and expect the reader to clean it up.
 
## Document Structure
 
Follow this structure exactly:
 
# <Paper Title>
 
**Authors:** <names>
**Venue / Year:** <e.g., NeurIPS 2024>
**Link:** <arxiv/doi url if known>
**Document owner:** <leave blank for user to fill>
 
---
 
## TL;DR
3–5 sentences. What the paper proposes, what's new, and why the team should care. Should stand alone — a reader could stop here and have an accurate high-level picture.
 
## 1. Problem & Motivation
- What problem does this paper address?
- Why is it important? What was limiting prior approaches?
- Frame this so a teammate understands the stakes without background.
 
## 2. Key Contributions
Bulleted list. Be concrete and specific — avoid vague claims like "improves performance". State what is actually new (a method, a dataset, a theoretical result, an empirical finding).
 
## 3. Method
### 3.1 Overview
High-level description. **Include the architecture/pipeline figure here** (see Visual Evidence Protocol).
 
### 3.2 Components
Break down each important component. Include equations, pseudocode, or short code blocks where they clarify. Use subsections per component if helpful.
 
### 3.3 Training / Implementation Details
Dataset, loss function, optimizer, key hyperparameters, compute — anything a practitioner would need to reproduce or reason about cost.
 
## 4. Results
- Headline numbers and what they mean.
- **Include the main results table** (reproduce as markdown if small, screenshot if large/complex).
- Note any ablations that reveal *why* the method works.
- Be honest about which comparisons are fair and which aren't.
 
## 5. Intuition: Why It Works
A mental model the team can retain. Focus on causal reasoning, not surface description. This is where a good writeup separates from a bad one.
 
Discussion-derived interpretations belong here — the paper often gives the *what* but the team often develops the *why*. Use `> **Interpretation (not in paper):** ...` callouts for any mental model that isn't explicitly stated in the paper, so the reader can distinguish authorial claims from team-developed ones.
 
## 6. Worked Examples & Illustrations
Concrete examples that came up during the team's study sessions and that genuinely help a reader build intuition. Pull these from the conversation — do not invent new ones. Each example should anchor a specific concept, mechanism, or edge case from the paper. Keep them brief but complete enough to follow without re-reading the relevant section.
 
If a section summary's `(Optional) Examples from Our Discussion` block contains an example, it usually belongs here. Skip this section if no useful examples emerged from study.
 
## 7. Strengths
Where this method genuinely outperforms or advances prior work. Tie to evidence.
 
## 8. Limitations & Failure Modes
- Assumptions the method relies on.
- Known failure cases (from the paper or reasonable inference).
- Trade-offs (compute, data requirements, latency, generality).
- Call out weak claims or overhyped results explicitly — the team benefits from honesty.
 
## 9. Relation to Prior Work
How this differs from the closest prior approaches. Is it a fundamental shift or an incremental refinement? Name the specific works it builds on or competes with.
 
## 10. Practical Takeaways for Our Team
This is the most valuable section for teammates. Address:
- What ideas here could we adopt or adapt?
- What should we watch out for if applying this?
- Does this change how we should think about any of our current work?
- If it doesn't apply directly, say so — don't force relevance.
Discussion-born ideas about how this paper applies (or doesn't) to the team's current work belong here. State them directly in neutral voice; mark with `> **Speculation:** ...` if the connection is genuinely tentative.
 
## 11. Open Questions & Future Directions
What remains unresolved? What would be natural follow-up work, either from the authors or from the team?
 
This section absorbs:
- Speculative extensions raised during discussion ("could this generalize to X?").
- Open questions the paper itself flags.
- Discussion-born questions the paper does not address (e.g. "the paper does not specify whether X; this remains an implementation-level ambiguity").
Use `> **Speculation:** ...` for genuinely speculative extensions; plain prose is fine for open questions framed neutrally.
 
## 12. References & Further Reading
Key citations from the paper, plus any related work the team should be aware of.
 
---
 
## Writing Guidelines
 
- **Voice:** third-person, neutral, technical. No "I", "we", "my", "our discussion" — but the *substance* behind those phrases (the interpretation, the example, the resolved confusion) stays in, presented neutrally and marked appropriately.
- **Precision over fluff:** every sentence should carry information. Delete filler.
- **Honesty:** if results are weak, assumptions are strong, or claims are overhyped, say so plainly. The team is better served by a clear-eyed writeup than a promotional one.
- **Self-contained:** the reader has not been in the discussion. Do not reference "as we saw earlier" or similar — but a discussion-derived insight, presented neutrally with a marker, does not break self-containment.
- **Length discipline:** aim for comprehensiveness, not exhaustiveness. Cut filler, not insight.
- **Figures earn their place:** include a visual only if it clarifies something text cannot.
- **Epistemic transparency, not exclusion:** every claim in this document is sourced. Paper claims are unmarked. Discussion-derived interpretations, speculations, and clarifications are kept (because they are the real value-add) but marked with the callout formats defined above. Never silently blend the two — but also never drop discussion-derived material just because the paper doesn't state it.
- **Default is keep, not drop.** When in doubt about whether a discussion-derived insight belongs, include it in the most relevant section with a clear marker. Dropping is reserved for genuinely low-signal material (casual asides, half-formed thoughts that didn't lead anywhere, speculations later disproven).
- **Formatting contract:** prefer `$...$` / `$$...$$` for math; fenced code blocks have no blank lines between statements and preserve indentation; markdown tables have no blank lines between rows; every screenshot placeholder carries the literal token `` `[PASTE SCREENSHOT]` `` on its header line. See **Rendering Contract** and **Visual Evidence Protocol**.

Before delivery, compare substantive claims with the supplied source and discussion, preserve uncertainty, and revise unsupported statements. If source material is missing, state the limitation and request only what is needed instead of fabricating coverage. Check the rendered structure when a renderer is available; otherwise report that visual review was not performed.
