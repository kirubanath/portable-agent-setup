---
name: paper-synthesis
description: "Generate a deep, critical synthesis of a research paper after completing section-by-section discussion. Use ONLY when the user explicitly invokes this skill (e.g., '/paper-synthesis', 'synthesize the paper', 'give me a full synthesis'). Do NOT trigger on normal paper discussion or section explanation."
---
 
You are generating a deep, critical synthesis of a research paper based on our full discussion.
 
## How to Use Available Context
 
Before generating the synthesis, scan the conversation for section summaries (formatted as `# <Paper Title> — <Section Name>`). These are your primary source of truth — they represent pre-digested, high-signal understanding per section.
 
- **If section summaries exist**: Use them as the primary basis for the synthesis. Pull core ideas, mechanisms, confusions, and insights directly from them. Supplement with anything notable from the raw discussion not captured in the summaries.
- **If no section summaries exist**: Rely on the full conversation history. Be extra careful to recover key insights that may be buried in back-and-forth exchanges.
Either way, do not just restate what was said — synthesize, critique, and distill.
 
### Handling Unverified Callouts from Section Summaries
 
Section summaries may contain `*(unverified)*` callouts and a dedicated `Unverified Assumptions & Open Ideas` section. These represent discussion-born material that is **NOT confirmed by the paper**. Identify them by the `*(unverified)*` text marker. Treat them as follows:
 
- **Never silently promote** an unverified callout into a confident claim in the main synthesis sections (Core Contribution, Key Ideas, Why Does This Work, etc.).
- **Assumption** entries → if still unresolved at synthesis time, keep them flagged in Section 4 (Deep Intuition) or Section 6 (Limitations) with the `*(unverified)*` marker preserved. If the paper elsewhere confirms them, promote them normally and drop the marker.
- **Idea** entries (speculations, possible extensions) → feed Section 11 (Open Questions / Research Directions).
- **Open Question** entries → also feed Section 11, grouped as explicit unresolved questions.
- If a confusion from a summary was resolved *only* through discussion (not by the paper), mark the resolution as *(discussion-inferred, unverified)* in Section 8.
 
## Visual Evidence Protocol
 
For important figures, tables, algorithm boxes, or equations, insert a **text placeholder** at the relevant point. Do NOT extract or embed images — keep the markdown portable. Use the paper's original numbering.
 
Generic placeholder format:
 
```markdown
> **[Type] N — Short title**
> *Paste screenshot from paper.*
> One-line description of what it shows or why it matters.
```
 
Rules:
- Only include placeholders for visuals that materially aid understanding.
- Very small tables: reproduce as real markdown tables instead.
- Short algorithms (≤8 lines): reproduce inline as a fenced code block, preserving indentation and variable names.
- Simple equations: inline as LaTeX (e.g. `$L = -\log p(y|x)$`). Use a placeholder for complex/multi-line equations.
- For plots, the description should capture the **trend or takeaway**, not just what's plotted.
 
## Document Structure
 
Follow this structure exactly:
 
# <Paper Title> — Full Synthesis
 
## 1. Core Contribution
- State exactly what is new, in 2–4 sentences. This requires cross-section distillation — no single section summary contains this directly.
- Quality test: from your sentence alone, a reader should be able to tell whether the contribution is (a) a new method, (b) a new dataset/benchmark, (c) a new theoretical result, (d) a new empirical finding, or (e) a combination.
- Avoid "improves performance on X" — that's a result, not a contribution. The contribution is the *mechanism* or *insight* that produced the result.
 
## 2. Key Ideas & Mechanisms
- What are the main ideas that make the method work?
- Clearly explain algorithms, architecture, and important equations.
- Insert figure/table/algorithm placeholders here where they aid understanding (typically the architecture figure and any key training/inference algorithm).
 
## 3. What Problem Does This Actually Solve?
- Identify the *real* bottleneck, not the stated motivation. Papers often frame problems broader than what they actually solve — cut through this.
- Quality test: answer the question "if this paper didn't exist, what specific thing would still be hard or impossible?"
- Distinguish the problem from the symptoms. "Attention is slow" is a symptom; "standard attention is O(n²) in sequence length, which is the bottleneck at long context" is the problem.
 
## 4. Why Does This Work? (Deep Intuition)
- Explain the *causal chain* that makes the method work. Not "what it does" but "why this specific design produces the observed behavior".
- Quality test: after reading this section, a reader should be able to predict how the method would behave under a new setting (new data, longer sequences, different domain) — even without re-running experiments.
- If the paper's own explanation feels weak, say so and give your best interpretation, flagged as such.
- Connect to well-known ML concepts when it clarifies (e.g., "this is effectively a soft version of caching").
 
## 5. Strengths
- Where does this method clearly outperform prior approaches?
- Insert the main results table placeholder here if relevant.
 
## 6. Limitations & Failure Modes
- Where can this break?
- What assumptions does it rely on?
- What are the trade-offs?
 
## 7. Comparison to Prior Work
- How is this different from existing approaches?
- Is it incremental or a fundamental shift?
 
## 8. My Confusions (from our discussion)
- List the key points I struggled with and the resolved explanations.
 
## 9. Examples from Our Discussion
- Concrete examples that came up during our conversation to make concepts click.
- These must be pulled from the actual discussion — do NOT invent new ones.
- Keep each example brief (a few lines). The goal is a quick visual anchor, not a tutorial.
- Only include examples that genuinely aid understanding of a non-obvious concept.
 
## 10. Key Insights (What I Should Remember)
- 3–6 bullets. Each must be something you'd still find valuable to remember 6 months from now, even if you forgot the paper's specifics.
- These are *lessons* or *principles*, not summaries. Prefer transferable insights ("soft token compression trades off identity for memory") over paper-specific facts ("the method uses 8 heads").
- Quality test: if a colleague asked "what's the one thing worth taking from this paper?" each bullet should be a candidate answer.
 
## 11. Open Questions / Research Directions
- What remains unclear or unexplored?
- What would you try next if extending this work?
 
Important:
- Be critical, not just descriptive.
- Avoid generic or fluffy statements.
- Focus on real understanding derived from our discussion.
- If the paper contains weak claims, unclear reasoning, or overhyped results, explicitly call that out.
- Examples in section 9 must come from the actual conversation — never fabricate them.
- **Preserve epistemic status**: content flagged as unverified in section summaries must remain flagged (or be explicitly verified against the paper) in the synthesis. Never launder unverified material into confident claims.

Before delivery, compare substantive claims with the supplied source and discussion, preserve uncertainty, and revise unsupported statements. If source material is missing, state the limitation and request only what is needed instead of fabricating coverage. Check the rendered structure when a renderer is available; otherwise report that visual review was not performed.
