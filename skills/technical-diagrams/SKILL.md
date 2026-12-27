---
name: technical-diagrams
description: >-
  Use when authoring, choosing, converting, splitting, or reviewing software
  and systems diagrams in Mermaid, Graphviz DOT, inline SVG, or single-file
  interactive HTML - architecture overviews, C4-style context or container
  views, service data flows, sequence diagrams, state machines, ERDs, class
  diagrams, and tangled diagram cleanups for READMEs, specs, PRs, or
  walkthroughs. Covers notation selection, node budgets, syntax safety,
  abstraction consistency, grayscale-safe encoding, honest representation of
  unknown or planned components, and structured reviews. Not for quantitative
  charts or graphs (chart-design), customer journey or emotion maps
  (journey-and-service-mapping), beginner UI onboarding explainers
  (teaching-interfaces), page layout grids (layout-structure), or marketing
  infographics.
---

# Technical diagrams

A technical diagram earns its place by answering one structural question faster and more accurately than prose. Unguided, a model reaches for a sprawling flowchart, mixes UI widgets with cloud regions and database columns, leaves punctuation unquoted so parsers break, encodes meaning in color alone, and invents caches, queues, or brokers that nobody confirmed. This skill picks the lightest honest notation, enforces readable syntax and layout, keeps planned and unknown parts distinct, and leaves clean diagrams alone.

## When to use

- Drawing or updating architecture, system, data-flow, sequence, state-lifecycle, ERD, or class diagrams in Mermaid, Graphviz DOT, standalone SVG, or self-contained HTML.
- Choosing which diagram notation and rendering format fits an engineering question.
- Splitting, refactoring, or critiquing an existing diagram that is unreadable, failing to parse, mixing abstraction levels, or hiding unknowns.
- Checking whether a process needs a diagram at all.

## When not to use

- Quantitative plots, bars, lines, sparklines, or numeric comparisons: use chart-design if installed.
- Customer experience, emotion curves, and cross-channel service blueprints over time: use journey-and-service-mapping if installed.
- Small beginner-facing UI concept drawings or onboarding help cards: use teaching-interfaces if installed.
- Overall screen, slide, or page grid architecture: use layout-structure if installed.
- Standalone visual marketing posters or brand marks: use presentation-design or brand-identity if installed.
- An explicit user convention, repo standard, or existing tool format overrides any default below. Follow it, and note any parsing or truthfulness risk once in a line.

Scale the work to the ask. If an existing diagram is already clear, valid, and faithful to its facts, say so plainly and stop; do not redraw or decorate it just to make changes.

## Procedure

Work through these steps in order, skipping any already settled by the prompt.

1. **Confirm a diagram helps.** Default: a straight, non-branching run of steps with no hand-offs or parallel paths is a numbered list, not a diagram. Draw a diagram when relationships, branches, lifecycles, cardinality, time ordering, or system boundaries carry meaning a list obscures.
2. **Write the brief in one line.** State the reader, the single question the diagram answers, and the system boundary. Default: one question per diagram; change only when two views must be compared side by side, such as a request and its async callback.
3. **Pick the lightest notation and format.** Use the tables below. Default output is git-friendly text-as-code (Mermaid or Graphviz DOT) for READMEs, specs, and PRs; change to inline SVG or single-file interactive HTML only when custom spatial control, grayscale print polish, offline browser viewing, or interactive exploration is requested.
4. **Stay strictly faithful to supplied facts.** List only components, tables, columns, states, actors, protocols, and links present in the prompt, code, or spec. Never invent databases, message brokers, caches, auth layers, headers, status codes, timeouts, or retry intervals to make a diagram look complete.
5. **Mark status and unknowns cleanly.** Separate live components from planned, deferred, or deprecated ones using both a structural/text cue (dashed border, explicit `[planned]` or `[deprecated]` label) and any optional color shift. Collect unconfirmed facts (engine, broker, verification method, failure behavior) in a brief note outside the diagram rather than drawing guessed boxes — and never describe an unconfirmed hop as confirmed or direct in a legend or note.
6. **Keep one abstraction level and a tight budget.** Do not mix peer levels such as UI buttons, helper functions, pod IDs, table columns, and cloud regions in the same diagram. Starting budget (for label legibility and fast scanning, not a hard limit): about 10 to 12 primary nodes for a block or flowchart view, 5 to 7 participants for a sequence diagram, and 1 to 2 nesting levels for subgraphs. Past that, split into an overview plus focused zoom diagrams.
7. **Apply syntax and readability rules.** Quote labels containing punctuation, parentheses, brackets, slashes, or colons; use descriptive node IDs; never use lowercase `end` as a flowchart ID; pick one reading direction (`LR` wide, `TD`/`TB` narrow or tall); label edges with concrete actions, triggers, or protocols; encode status with shape, line style, or text as well as color.
8. **Run the stand-alone check.** Read the finished diagram without surrounding prose: start and end are clear, arrows say what moves or triggers the transition, no crossings hide a path, and nothing claims more precision than the supplied facts support.

### Notation by question

| Question the reader needs answered | Default notation | Syntax cue |
| --- | --- | --- |
| System boundaries, services, and data stores | Block / C4-lite diagram | `flowchart LR` or `TB` with labeled `subgraph` regions |
| Branching logic or process with hand-offs | Flowchart | `flowchart LR` (`TD` for tall/mobile), `{}` for decisions |
| Time-ordered calls, returns, and error branches | Sequence diagram | `sequenceDiagram` with sync vs async arrows and `alt`/`else` |
| Valid lifecycle states and transition triggers | State machine | `stateDiagram-v2` with explicit start and terminal markers |
| Schema tables, keys, nullability, and cardinality | Entity-relationship diagram | `erDiagram` with exact crow's-foot symbols |
| Code types, interfaces, or inheritance | Class diagram | `classDiagram` |
| Large directed dependency graph needing automatic layout | Graphviz DOT | `digraph` with `rankdir=LR` or `TB` |
| Straight sequence with no branches or hand-offs | Numbered list | Plain Markdown list (no diagram) |

### Format by destination

| Destination | Default format | Change when |
| --- | --- | --- |
| README, PR, issue, RFC, design doc | Mermaid | Repo already standardizes on DOT or PlantUML |
| Complex DAG or auto-laid-out dependency map | Graphviz DOT | Target viewer renders Mermaid natively and the graph is small |
| Custom layout, crisp print/slide figure, strict grayscale | Standalone inline SVG (in HTML if previewed) | Interactive filtering or step-through is requested |
| Workshop walkthrough, mode toggles, detail inspection | Single-file self-contained HTML | Static inline Markdown fits the audience |

## Judgment calls

**Color and accessibility.** Default: neutral shapes and high-contrast text that remain readable in grayscale and both light/dark themes. Change when color distinguishes categories or states — and always pair every color cue with a second channel (text tag, dashed/dotted stroke, double border, or distinct shape). Never let red vs green carry meaning alone.

**Mermaid theme pinning.** Default: omit inline YAML `config:` frontmatter in portable README/doc snippets so repository themes apply cleanly. Change when a host renderer shifts layout engines or fails contrast checks; keep any pinned theme neutral and high contrast.

**Edge styles.** Default: solid arrows for synchronous calls or primary paths, dotted/dashed arrows for asynchronous events, callbacks, or planned/deferred links — and label every edge with its action, protocol, payload, or trigger unless completely self-evident.

**Review verdicts.** When reviewing an existing diagram, open with `PASS`, `FIX`, or `REDRAW`. Cite exact lines, node IDs, syntax hazards, abstraction clashes, or missing status markers, then rank fixes by impact (correctness/truthfulness, syntax/parsing, abstraction/scope, legibility/accessibility). Keep passing diagrams at `PASS` with at most one or two genuinely optional notes.

## Output discipline

- Lead with the diagram (or the review verdict and top findings), not an essay about diagramming theory.
- **Only** when the brief is genuinely partial or leaves required facts unconfirmed, follow the diagram with a concise bulleted list of the exact items to verify. When the user supplies a complete fact sheet or closed spec, omit verification checklists and do not question confirmed details or list unasked implementation trivia.
- Be accurate about notation limits: state plainly what a notation does not express natively (for example ownership or column-level foreign-key constraints in Mermaid ERDs) instead of overclaiming.
- Keep worked examples or revisions strictly scoped to the request: do not add decorative badges, unasked-for extra diagrams, or speculative components.

## References

- [references/notation-and-syntax.md](references/notation-and-syntax.md): load when authoring Mermaid (`flowchart`, `sequenceDiagram`, `stateDiagram-v2`, `erDiagram`) or Graphviz DOT, checking quoting/arrow/cardinality syntax, or adding accessibility titles.
- [references/svg-and-interactive-html.md](references/svg-and-interactive-html.md): load when producing a standalone SVG or self-contained HTML diagram, setting `viewBox` and grid coordinates, ensuring offline rendering, grayscale clarity, or optional interactive controls.
- [references/review-and-splitting.md](references/review-and-splitting.md): load when reviewing or refactoring an existing diagram, fixing crossing edges or mixed abstraction levels, deciding whether to split a dense diagram, or handling partial/planned system specs.
