---
name: save-notes
description: Produce reusable workflow or concept notes from the conversation when the user explicitly asks to save notes or make a cheat sheet.
---
 
# Save Notes
 
Synthesize the current conversation into reusable, Notion-ready reference notes
the user can come back to later.
 
## Step 1: Pick the right template
 
Read the conversation and decide:
 
- **Workflow** → the discussion was about *doing* something (commands ran, steps
  followed, config files created). Use the **Step-by-Step template**.
- **Concept** → the discussion was about *understanding* something (how a
  technology works, mental models, explanations). Use the **Concept Notes template**.
- **Both** → use both sections, workflow first.
---
 
## Template A: Step-by-Step (Workflows / How-Tos)
 
````markdown
# <Topic Title>
 
## Overview
One or two sentences: what this workflow accomplishes and when you'd use it.
 
## Prerequisites
Bullet list of what must already be in place. Omit if nothing needed.
 
## Steps
 
### 1. <Step Name>
Short sentence describing the goal.
 
```bash
# comment explaining the command
<command>
```
 
> **Why?** One sentence explaining the reason. Only if non-obvious.
 
### 2. <Step Name>
...repeat...
 
## Configuration / File Templates
Only if config files or dotfiles were involved. Show full content with file path
as a comment on line 1.
 
## Diagram
Include a Mermaid diagram if it genuinely helps (e.g., multi-service architecture,
request flow, network topology). Skip if the steps are self-explanatory.
 
```mermaid
<diagram>
```
 
## Troubleshooting
Common failure modes from the discussion. Omit if none came up.
 
## Quick Reference
Compact bullets of the most important commands/facts.
Format: `command or key` — what it does
````
 
---
 
## Template B: Concept Notes (Understanding / Mental Models)
 
````markdown
# <Concept Title>
 
## What It Is
1-2 sentences: the simplest accurate definition.
 
## How It Works
Explain the core mechanics. Use numbered steps if there's a sequence,
bullet points if it's a set of properties.
 
## Diagram
Include a Mermaid diagram when it genuinely clarifies the concept (e.g., request/
response flow, component relationships, network topology). Skip if the concept
is simple enough without it.
 
```mermaid
<diagram>
```
 
## Key Terms
`term` — definition. Only terms that came up in the discussion.
 
## Mental Model / Analogy
A concrete analogy or framing that makes it click. Only if one was discussed
or if there's a well-known one that genuinely helps.
 
## Examples from Our Discussion
Concrete examples that came up in the conversation to illustrate a concept.
- Only include examples that were actually worked through in the chat — do NOT invent new ones.
- Keep each one brief (a few lines) — just enough to make it tangible.
- Omit this section if no concrete examples came up.
## Common Gotchas
Things that trip people up. Only if discussed or well-known.
 
## Quick Reference
Compact bullets of the most important facts/distinctions.
````
 
---
 
## Rules
 
1. **Fidelity.** Only include what was actually discussed. Don't pad with
   generically useful but undiscussed content.
 
2. **Uncertainty fidelity.** If something was guessed, unresolved, or only
   tentatively established in the discussion, preserve that uncertainty in the
   note. Do not flatten hedged statements into confident claims. Use a short
   inline marker like *(unverified)* or *(not tested)* after the relevant fact,
   or place uncertain items under a `## Open Questions` heading. A note that
   overstates certainty is worse than one that admits gaps.
 
3. **Examples.** If concrete examples were used in the discussion to explain
   a concept, include them in the Concept Notes template under "Examples from
   Our Discussion". Must come from the actual conversation, never fabricated.
 
4. **Mermaid diagrams.** Add one when it genuinely aids understanding: flows,
   architectures, network diagrams, sequences. Don't force it for simple topics.
   Check the target workspace's Mermaid support; preserve the source block if rendering is unavailable.
 
5. **Code blocks.** Every shell command in a fenced ```bash block. Inline code
   for file paths, flags, variable names only.
 
6. **Why? callouts sparingly.** Only when the reason is non-obvious.
 
7. **Notion-compatible Markdown.** Standard Markdown only, no HTML, no custom tags.
 
8. **Title.** Derive from the topic, not the user's request.
 
9. **Tone.** Second-person, imperative. Terse but complete. Someone returning
   months later should follow it without the original chat.
 
## Output Delivery
 
- Present inside a four-backtick markdown code block when the notes contain triple-backtick fences for clean copy-paste into Notion.
- After the block, one-line note: any caveats, version-specific details, or
  things the user said they'd revisit.
- Offer to adjust any section if something looks off.

Before delivery, check fence nesting and rendering where available, then compare commands, examples, and certainty with the conversation. Revise unsupported content and preserve unresolved caveats.
