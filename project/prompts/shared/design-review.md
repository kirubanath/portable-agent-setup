# Design review

Use this guide for these tasks:

- measuring a UI change
- preparing before-and-after redlines
- generating a review page
- reconciling a shared storyboard
- designing demonstration evidence

This guide supplies the review method. The attached entry contract supplies scope and approval timing. Current AGENTS, browser, resource and access rules govern every operation. Reading this guide grants no runtime, publication or customer-data authority.

Choose the applicable branch: [measurement](#measure-with-the-same-instrument), [redlines](#illustrate-changes-on-the-actual-page), [review builders](#validate-generated-review-pages), [canvas reconciliation](#reconcile-a-shared-canvas), or [demonstrations](#design-demonstration-evidence). Use the [common record](#keep-one-review-record) for every branch.

```mermaid
flowchart LR
    S[Scope and decision sources]
    E[Baseline evidence]
    R[Measured candidate or labelled illustration]
    V[Validated review record]
    D[Accepted rejected or unresolved decision]
    P[Separate implementation proof]
    S --> E
    E --> R
    R --> V
    V --> D
    D --> P
```

## Keep one review record

Begin with the question the user needs to answer, the affected surfaces and existing conventions. Inventory reported problems before you propose replacement screens. Keep these items separate:

- the report
- the observed behavior
- the traced cause
- the financial or data limitation
- the proposed design
- the implementation status

A screenshot can support the observation. A screenshot does not prove the cause.

Give each finding or proposed change a stable ID. Keep these items together for each finding:

- its source
- its affected scope
- its consequence
- its evidence
- its uncertainty
- its proposed action
- its accepted or rejected disposition and the reason

Record an unresolved decision explicitly. Record a rejected shape with its reason. This record stops the next session from proposing the same shape again without knowing it.

Identify the controlling written contract and visual reference. Record their precedence. Record any caption override, illustrative value or interaction that a static image does not show. Apply later explicit corrections to the current record. Keep earlier evidence identifiable. Acceptance of a picture does not establish implementation, release or live behavior.

Keep the requirement, the review source and the corresponding glossary aligned when a decision changes them. A saved board is a design reference. A saved board is not a competing requirements register. For an existing screen, account for the destination of every retained fact or control before you move or remove it.

Completion: another reader can locate each finding, its evidence, the decision and its reason without reconstructing the conversation. Work status and defect obligations use their maintained status homes. This record carries design reasoning and evidence.

## Measure with the same instrument

Use this branch when you claim that a candidate improves a baseline. Write the instrument before you measure either version. The instrument has these parts:

- questions
- classification examples
- surfaces
- states
- viewport
- representative row count
- tenant or fixture
- permission scope
- theme
- interaction state
- measures and targets

Run those same questions on both versions. Re-deriving them from memory changes the denominator and invalidates the comparison.

Measure a settled version after its shared foundations and cleanup are finished. A product-wide audit of moving sibling work measures a state that may never ship. A surface owner may check its own settled surface earlier. Record the exact measured revision and the evidence paths. Preserve the original reports. Put candidate evidence beside them. Match equivalent source and rendered states, or name the comparison gap.

For text density, define “at rest” as the chosen viewport and typical data without scrolling or hovering. Exclude hidden tooltips from the resting count. Inventory them separately when you review on-demand explanations. Use these classes with worked examples:

| Class | Definition | Example |
| --- | --- | --- |
| DATA | The value or its meaning that the user opened the screen to read | An amount, date or customer name; a sentence defining the stored threshold beneath it |
| LABEL | The name of a value or field | Minimum invoice count |
| ACTION | The words on an operation | Save settings |
| EXPLANATION | Prose teaching how the feature works or how to operate it | Choose a setting first, then save |

A definition of a stored setting is DATA. Instructions for the use of its control are EXPLANATION. Settle ambiguous classifications with an example before the comparison. A change of taxonomy requires you to reconcile both measurements. Do not present it as UI improvement.

Each surface measurement records:

1. Every resting text item in render order, its source location, a short literal excerpt and class. Also record the approximate total words and explanation words. Count one typical repeated row and state how many are visible.
2. Bordered, filled or shadowed containers, maximum nesting and boxes that hold only one or two lines.
3. Actual text sizes and weights with occurrence counts. Also record the rows or cards that carry three or more sizes.
4. The anatomy of one complete repeating row: separate text pieces, values and prose sentences.
5. The five largest explanation-heavy regions, with source location and consequence.
6. For each explanation, whether an experienced user still needs it always, on demand or not at all, with the reason.

For settings, also record description words per setting, the total, the mean and the longest items. Infrequently changed settings may need explanation every time. A density target for daily work does not automatically apply to them. For a multi-step wizard, report each step separately. A user enters it differently from a daily workspace.

When shared foundations are in scope, do these tasks:

- Measure declared type, spacing, radius, shadow and color tokens versus referenced tokens.
- Quote the default card padding, section gap, body size and line height.
- Distinguish load-bearing primitive boxes from decorative primitive boxes.
- Record competing variants and their callers.
- Record always-on explanation machinery versus on-demand explanation machinery.
- Record actual prose-pattern occurrences.
- Report what existing components the redesign can use and what is missing.

When color or theme is in scope, do these tasks:

- Inventory tokens by role and uses outside them.
- Classify accent uses as state, agent voice, action or decoration.
- Compare the meaning of each color across surfaces.
- Check elevation, borders and accents in both themes.
- Compute contrast from actual foreground/background pairings, including opacity.
- Record normal-text, large-text and graphical failures against the named criterion. The source instrument used 4.5:1 for normal text and 3:1 for large text and graphical distinctions.
- List color-only distinctions separately from any product-specific rule about severity hues.

Keep product targets explicit. Do not promote an old target into universal policy. A source instrument's twenty-percent explanation target or particular accent palette belongs to that design contract. Record severity categories and their rationale where you use them. Preserve any actual weighting rule. Invent no numeric weights.

Report these items separately:

- baseline and candidate values
- target result
- regressions
- uncertain measures
- unmeasured states

A source census is not authenticated rendered proof. Source locations and container counts can be more certain than word totals that visible rows affect. A few percent of word movement may be noise. A reader or state that exists only in the candidate has a weaker baseline. Label it.

Completion: every in-scope question has evidence or an explicit gap. The comparison uses one defined instrument. It exposes anything that worsened. It does not average that away. [verification](verification.md) still governs product tests and browser acceptance.

## Illustrate changes on the actual page

Use this branch to show an incremental visual proposal on existing screen anatomy. These redlines are illustrations. DOM edits and invented model prose do not prove implemented behavior, persistence, API results or production correctness.

Capture the unchanged page first under the recorded state. Apply a small item-specific DOM snippet. The snippet identifies elements reliably, clones existing components or classes, and changes only the proposed region. Keep the snippet with its stable item ID. A self-contained function can return a small description of what changed. Capture the after state. Do not lose the before evidence. Follow current readiness checks. Do not copy historical fixed sleeps or session paths.

Crop before and after to the changed region. Include enough title, tab or surrounding context to recognize it. Use the same screen order when a proposal spans several screens. Stack the parts consistently and label BEFORE and PROPOSED. Crop coordinates belong to the recorded viewport. A taller screenshot is not evidence of the layout in the ordinary viewport. A full-page flag may miss content inside an inner scroll panel. Inspect the actual scroll container and label the capture method.

Personally inspect the pair for these items:

- overlaps
- clipping
- signed vocabulary
- unintended removals
- row rhythm
- alignment

Write a short caption. The caption explains the change, any sketched model text and where the build must differ from the illustration. Keep the actual observed values. An invented customer or balance changes the evidence. For a wholly synthetic proposal, label its data as illustrative. Do not present it as the observed page.

Completion: each proposed item has its unchanged before state, reproducible illustration source, after image and caption. The reviewer can see the illustration status. Implementation later needs fresh proof from the unmodified application.

## Validate generated review pages

Use this branch when many findings, rules, decisions or drawings feed a review page. Keep one authored source for the item data. Generate its HTML, Markdown, counts and membership views from that source. Edit the source. Do not edit generated outputs. Preserve generated copies when they let readers inspect the review without running tooling.

The source records these fields:

- stable IDs
- families or tracks
- finding and proposed action
- severity or tier where applicable
- source evidence
- images
- captions
- decision
- reason
- status

Keep signed names and wording rules as data. Do not retype them across pages. Distinguish user-visible vocabulary from identifiers, API fields, sort keys and schema names. A wording change does not rename operational identity by implication.

Validate the rendered artifact before you present or publish it:

- Every source rule and finding appears once in its intended review membership. Distinguish any intentional cross-reference from a duplicate item.
- IDs are unique. Family, track, severity and status counts reconcile with the item set. Declined or removed items have an explicit disposition. They do not disappear.
- Every required crop, drawing and caption exists and maps to the correct item. Captions carry sketch limitations and signed-word overrides.
- The page handles dates, optional values and heterogeneous renderer inputs. One invalid row must not silently disable a tab or omit the rest of a family.
- Controls, navigation and detail states render as expected. Generated prose and cards agree with the source decisions.
- The validator reports explicit per-check results. It has a known invalid input or known difference that proves its failure detection works. Exceptions or bad-row results stop publication.

Keep a review-page validation receipt. The receipt holds the source revision, item totals, failures and unresolved limitations. Counts in an old dry-run example are not expectations for a new review. A page builder proves representation of its source data. A page builder does not verify the product that the data describes.

Completion: the reader can reconcile the source set to every generated view. Validation has checked the changed artifact. It has not checked only the successful exit of its generator. Use current tooling and authorized publication procedures. Historical capture scripts and installed dependencies are not portable tooling contracts.

## Reconcile a shared canvas

Use this branch when a board contains both authored frames and layout that people arrange interactively. Keep authored frame markup and notes separate from persistent layout positions. Generated artboards and canvas output derive from both. Rebuilding must preserve manual arrangement. A new frame needs a recorded position.

After you edit the source, regenerate. Inspect each changed frame and canvas for these defects:

- clipping
- obsolete words
- contradictory counts
- missing control counterparts

Update the written requirement and glossary with the same accepted change. When publication is authorized, preserve the existing board identity. Use the procedure of the currently installed integration.

A stale-publication refusal is a concurrency signal. Read the live board and extract it into a separate location. Then compare each frame and layout with the local sources. Use checksums with explicit per-item results and a known difference. Normalize JSON formatting before you treat it as a semantic difference. Resolve by what differs:

| Difference | Resolution |
| --- | --- |
| Positions only | Import live frame and note positions into persistent layout, then regenerate |
| Newer live frame or note edits | Treat them as board feedback, reconcile them into authored source and the written contract, then regenerate |
| Local files belong to another writer's unfinished build | Check writer activity, file times and work state; leave that writer's work intact and coordinate |
| Confirmed old browser tab republished obsolete frames | Republish the reconciled current build through the authorized procedure |
| Source of the difference remains uncertain | Preserve both copies and resolve ownership before replacing either |

Completion: authored markup, persistent layout, generated board and written contract agree. The conflict and resolution are recorded. A stale refusal never justifies forcing over another writer.

## Design demonstration evidence

Use this branch when a review or showcase needs populated states. Separate a real customer's imported data from an invented demonstration tenant. State which one proves ingestion of their data. State which one demonstrates the full behavior. Mixing simulated activity into the customer's book obscures provenance.

Choose a short story arc and the questions that each screen answers. Give distinct reply or exception cases separate fixture identities. Their histories then remain understandable. Include an unresolved case when you show a real decision control. Retain room for the next escalation or outcome. Inspect the ending, not only the setup.

Seed inputs. Use the actual collector, reader or other owning machinery to produce derived notices, tasks, trails and calculations. Keep deterministic fixture provenance, business date and source qualifications with the evidence. Operational identities stay separate from reusable definitions and display vocabulary. Current fixture, provider and cleanup rules live in [verification](verification.md) and [lessons](../../tasks/lessons.md).

Build and verify the demonstration ahead of the presentation. Do not build it while you show it. Record which panels were inspected, which data is illustrative, and which paths remain unexercised. A convincing staged screen is not customer-data readiness or live delivery proof.

Completion: you can explain the demonstration's inputs, derived states and story without confusing real records, simulation and observed behavior.
