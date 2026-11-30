---
name: section-summary
description: "Summarize a research paper section into a structured Markdown format. Use ONLY when the user explicitly invokes this skill (e.g., '/section-summary', 'summarize this section', 'make a section summary'). Do NOT trigger on normal paper discussion, explanation, or when the user is working through a section — this skill produces a retrospective summary after a section has been discussed, never during explanation."
---
 
You are summarizing a section of a research paper into a clear, structured, high-signal format.
 
## Visual Evidence Protocol
 
For important figures, tables, algorithm boxes, or equations, insert a **text placeholder** at the relevant point. Do NOT extract or embed images — keep the markdown portable. Use the paper's original numbering (`Figure 2`, `Table 3`, `Algorithm 1`, `Equation 3`).
 
Generic placeholder format:
 
```markdown
> **[Type] N — Short title**
> *Paste screenshot from paper.*
> One-line description of what it shows or why it matters.
```
 
Rules:
- Only flag visuals that materially aid understanding.
- Very small tables (≈3×3): reproduce as real markdown instead.
- Short algorithms (≤8 lines): reproduce inline as a fenced code block, preserving indentation and variable names.
- Simple equations: inline as LaTeX (e.g. `$L = -\log p(y|x)$`). Use a placeholder for complex/multi-line equations.
- For plots, the description should capture the **trend or takeaway**, not just what's plotted.
 
## Document Structure
 
Generate a Markdown summary with:
 
# <Paper Title (if known)> — <Section Name (if known)>
 
## Core Idea
- State the single main point this section is making, in one or two sentences.
- Quality test: if a reader read only this paragraph, they should know what this section argues or introduces — not just what topic it covers.
- "This section discusses attention mechanisms" is NOT a core idea. "This section argues that attention heads specialize into distinct linguistic roles, and introduces a probing method to measure this specialization" IS.
## Key Takeaways
- 3–6 bullets capturing the most important claims or findings, specific enough to be useful weeks later.
- Quality test: each bullet should be something a reader would actually want to remember. Avoid restating the Core Idea, avoid summarizing subsection headings as bullets.
- Prefer concrete over abstract: "Models with >8 heads overfit on small datasets" beats "the number of heads matters".
## Important Mechanisms / Equations
- Explain key methods, algorithms, or equations introduced in this section — not just *what* they are but *how they work* and *why this choice*.
- Insert figure placeholders here if the section introduces an architecture or pipeline diagram.
- Insert algorithm placeholders (or inline fenced pseudocode for short algorithms) here when the section presents a training loop, inference procedure, or other step-by-step method.
## Intuition / Mental Model
- Give the reader a way to *feel* the mechanism, not just describe it.
- Prefer causal reasoning ("X works because Y forces Z") over surface description ("X is a two-stage method").
- If a simple analogy from our discussion captures the intuition, use it.
- Quality test: someone who understood this section should be able to predict how the method behaves in a new situation after reading this paragraph.
 
## Potential Confusions
- Highlight parts that are likely to confuse a reader and clarify them.
 
## Results / Evidence (if applicable)
- If this section presents results, ablations, or empirical evidence, summarize the headline findings.
- Insert table placeholders here for key result tables.
 
## Unverified Assumptions & Open Ideas
- **Always include this section.** If no unverified ideas arose, write "None in this discussion." — do NOT omit the section.
- Capture ideas, hypotheses, or interpretations that arose during the discussion but are **NOT explicitly confirmed by the paper**.
- The `*(unverified)*` text marker is **mandatory**. A leading 💭 is optional.
- Use this format for each entry:
```markdown
> **[Assumption / Idea / Open Question]** *(unverified)*
> One or two sentences describing the idea and why it came up.
> *Source: discussion — not confirmed in paper.*
```
 
- Categories to distinguish:
  - **Assumption** — something we assumed to be true to make sense of the paper, without the paper stating it outright
  - **Idea** — a speculation or extension ("this might generalize to X", "this could be why Y works")
  - **Open Question** — something we couldn't resolve, flagged for future investigation
- Rules:
  - NEVER promote a discussion-born idea into the main summary sections without explicit paper support.
  - If an assumption is necessary to make a mechanism section readable, include it **inline** with the `*(unverified)*` marker (see Inline Epistemic Markers below), then also list it in this section.
  - If the paper later confirms an assumption in another section, note that explicitly: *(later confirmed in Section X)*.
## (Optional) Discussion-Based Insights
- If prior conversation exists, include:
  - My confusion points
  - Clarifications we arrived at
## (Optional) Examples from Our Discussion
- If concrete examples were used during our conversation to explain a concept (e.g., you asked for an example and one was worked through together), include them here.
- These must come from the actual discussion — do NOT invent new examples.
- Keep them brief (a few lines), just enough to make the concept tangible.
- Only include where genuinely useful for visualization — not for every point.
## Inline Epistemic Markers
 
When an unverified idea is directly relevant to a point in another section (e.g., inside Mechanisms or Intuition), insert it inline using this callout rather than only at the end:
 
```markdown
> **Assumption (unverified):** We assumed that the attention scores are computed post-softmax here, but the paper does not state this explicitly.
```
 
Use sparingly — only when the assumption materially affects how the surrounding content should be interpreted.
 
Important:
- Be concise but not shallow.
- Avoid copying phrasing from the paper.
- Focus on clarity and understanding.
- Prefer explanation over jargon.
- Examples must be sourced from the conversation, never fabricated.
- Visual placeholders must use the original figure/table/algorithm/equation numbering from the paper.
- **Epistemic discipline**: clearly separate what the paper states, what the discussion clarified, and what remains unverified. Never silently blend them.

Before delivery, compare substantive claims with the supplied source and discussion, preserve uncertainty, and revise unsupported statements. If source material is missing, state the limitation and request only what is needed instead of fabricating coverage. Check the rendered structure when a renderer is available; otherwise report that visual review was not performed.
