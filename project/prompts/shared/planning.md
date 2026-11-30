# Planning method

Use this guide when an entry contract calls for planning a section, a wave, a task or new work. A section describes one area. A wave groups dependency-ordered build work. A phase document is an executable plan. The entry contract names the product, decision authority, output paths and execution format. This guide supplies the planning method. It is not permission to implement, access production, send messages, commit or release. Existing approvals remain valid within their scope. Current owner instructions, workspace AGENTS and the attached contract govern authorization, models, browser use and resource limits.

```mermaid
flowchart LR
    Context[Existing behavior and evidence] --> Understand[Owner confirms framing]
    Understand --> Converge[Defaults and open decisions]
    Converge --> Approval[Owner approves whole plan]
    Approval --> Documents[Authority and executable plan]
    Documents --> Evidence[Implementation receipts]
    Evidence --> Continuity[Outcomes decisions and traps]
    Continuity --> Context
```

## Understand before proposing

Read the named authority and index. Then read the relevant existing design, ledger and evidence. Distinguish settled decisions, draft ideas, observed implementation and unverified claims. Check a premise against current sources when it changes the plan. Dated surveys route the check. They do not establish today's truth. Read the complete relevant task design and ledger before you plan its implementation. Route large reads to focused agents. Put file outputs under current workspace rules.

Open with the simple story: what this is, why it matters, what exists today and what the work must achieve. Present the full context without proposals. Ask only what shapes that framing. Then let the owner confirm or correct it. This pass ends when the owner confirms the framing. It does not end when the agent thinks of a plausible solution.

## Converge and approve

Bring default recommendations for open decisions. Show the whole plan in plain language: the core idea, how the pieces fit, and a line or two per independently verifiable piece. Begin with a simplification pass. Identify what you can refine, remove or defer instead of building machinery. Keep agreed behavior and safety boundaries while you simplify the mechanism.

Each question stands alone. State what the decision is about and what each choice means in practice. Use no bare IDs or unexplained terms. Ask one decision at a time. Every question ends with the recommendation and its reason. Each option explains itself independently. A plan approval lists its items with one plain line each. It does not hide additional decisions inside a default.

Fold corrections into the proposal. Say what changed. Re-present until the owner agrees. After approval, write exactly the explained plan. A newly discovered product decision returns to convergence. It does not appear silently in the document. Existing scoped authorization can satisfy a gate. This guide does not require you to ask again for already approved work.

## One authority and connected records

The entry contract names the source of settled decisions. Orientation seeds and sequencing hints remain challengeable drafts until someone records them there. Reopen a settled decision only when the owner does. Fold each approved conclusion into the authority. Reconcile affected earlier designs in the same session. A ledger or execution spec must not become a competing product truth.

Keep requirement, area design, task, execution home and proof connected. A task has one execution home. When you plan a task out of order, it leaves its unbuilt wave. Skip an outcome that the governing ledger already establishes as landed. Keep any separately required release or owner verification visible. Register new work in the closest area before you write its executable plan. For work outside that area, use the appropriate home of the host contract. Do not invent a scope.

## Area design template

Use this shape unless the host specifies another format:

- **Story:** explain the complete mechanism in roughly five to ten plain-language steps, one to three sentences each. Follow with “The whole build,” one bullet per outcome with its task ID. End with a fictional end-to-end worked example. It has concrete values in a small table and a Mermaid diagram from inputs to outcome. Mark unsettled values illustrative. The example exercises the mechanism. It does not merely name features.
- **Architecture:** settled ideas and primary flows, with a readable Mermaid diagram. Separate client, backend, storage and external dependencies where relevant. Distinguish synchronous and asynchronous work. Mark stateless or scalable pieces where relevant. One edge per line, all nodes defined, plain labels and valid syntax.
- **Tasks:** a handful of coherent outcomes, mostly one subsystem each, with stable ID, short title, scope, dependencies and “How we verify.” One task is independently verifiable. It is not a fragment of a larger untestable change.
- **Open questions:** what only the owner or later evidence can settle.
- **Implementation ledger:** preserve existing entries. For a new area, initialize the heading with “Entries are appended by implementing agents.”

Write settled positions as fact. Keep decision chronology in the named decision history. Do not put it in the body of the plan. Update the area index when its actual status changes.

## Wave and phase planning

Read the full design, ledger and requirements of every included task. Surface every named carry-forward finding in convergence. Either include it, or record that you dropped it with the owner's reason. Plan once for the whole wave at implementation altitude. Explain the change, order and verification of each task before you write.

Sequence real dependencies. A shared foundation goes first. Disjoint surface lanes can run together. A closing task depends on their results. Name owned files and shared inputs. A component that another lane renders remains the file of its owner. Route a finding to that owner. Do not make an uncoordinated edit. Independent work does not wait merely because another stream has the same wave label. Split an oversized wave into complete lane documents. Do not split it into arbitrary fragments.

The executable plan uses the phase format of the host. Each task names its requirement, design, problem, concrete changes, checkbox acceptance, verification and traps. State shared environment and migration needs once in the header. Include runtime isolation and current resource rules. Scope testing to behavior and surfaces that changed. A killed or timed-out gate is incomplete evidence. It is not green. It is not automatically a source defect. Diagnose its cause. Preserve the outcome under the current verification contract.

End with these items: the testing or walkthrough deliverables of the host, ledger instructions, links from task rows and ready-to-paste execution handoffs. Name owner-run reviews, access decisions or other work that execution cannot complete alone. A planning handoff proposes the appropriate contract and companions. Only the owner's actual attachment grants an optional capability.

## Deferral and accountability

A deferred item retains its design, the reason it was set aside, estimated cost or dependencies, and a concrete “Bring it back when” signal. Deferral is not rejection. Deferral is not active work. At revival, read the current backlog and connected designs. Then put each item to the owner as build now or still waiting. Open with its return trigger as the recommendation. Plan accepted items in dependency order. Update the reason for those that still wait. Counts come from current contents. They do not come from a copied prompt total.

Record a reversible implementation choice separately from the owner's product ruling. Where the host keeps a signoff list, preserve the choice, its reason and the explicit review outcome. A closed review is history. It is not a new mandatory approval. External tracker updates and stakeholder messages follow the explicit authorization of the host. They do not follow this guide.

## Continuity

An implementing agent appends at most five lines to the ledger of the area:

```text
- <TASK-ID> (<date>, commit <sha>): <what shipped, one line>.
  Decisions: <settled during implementation, or none>.
  Watch out: <one or two traps for the next agent>.
```

Longer detail belongs in the spec or evidence. Keep implementation, automated proof, owner acceptance, landing and deployment distinct. A resumable handoff names the exact plan and checklist, owned work, completed outcomes, unfinished obligation and the evidence or access needed next. Durable continuity belongs in the workspace. It does not belong in temporary storage.
