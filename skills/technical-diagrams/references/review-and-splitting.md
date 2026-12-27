# Reviewing and splitting diagrams

Load when reviewing, auditing, refactoring, or splitting an existing Mermaid, DOT, SVG, or HTML diagram.

## Verdict first

Start every review with one verdict:

- **PASS**: accurate, readable, syntactically valid, right notation, faithful to facts, and accessible. Do not rewrite it; offer at most one or two genuinely optional checks.
- **FIX**: sound notation and scope, with localized defects (quoting/syntax bugs, missing edge labels, color-only status, unmarked planned boxes, poor IDs, missing direction). Give the exact minimal edits.
- **REDRAW**: fundamentally broken structure (wrong notation for the question, severe mixed abstraction levels, excessive tangled density, or fabricated architecture requiring a split or clean redraw). Provide the split plan and clean replacement(s).

## Audit order (highest impact first)

Work through these in order so minor styling tweaks never bury truthfulness or parsing defects:

1. **Truthfulness and status honesty.** Compare every box and arrow against supplied facts or source code. Flag invented services, databases, queues, caches, auth systems, or protocol guesses. Flag future/planned/proposed items drawn identically to live components, or deprecated paths unmarked beyond color.
2. **Syntax and parser safety.** Check unquoted punctuation (`()`, `[]`, `/`, `:`, quotes) inside Mermaid labels; lowercase `end` node IDs; legacy `graph` vs `flowchart`; wrong arrow syntax (`->` in flowcharts); unquoted DOT identifiers; missing `cluster_` prefix on DOT subgraphs; missing `rankdir`.
3. **Right notation and diagram necessity.** Flag straight linear lists dressed up as heavy C4/sequence/HTML diagrams. Flag flowcharts trying to express database cardinality (use `erDiagram`), time-ordered call traces (use `sequenceDiagram`), or valid lifecycle transitions (use `stateDiagram-v2`).
4. **Abstraction consistency.** Flag peer nodes that sit at incompatible zoom levels — for example mixing a UI control, a helper function name, an ephemeral container/pod instance ID, a SQL column, a microservice, and a cloud region in the same graph. Replace ephemeral instance IDs (like `worker-pod-a91f`) with logical service names (`Order Worker`) unless debugging one specific instance.
5. **Scope, density, and crossings.** Flag diagrams past the rough readability budget (about 10 to 12 primary nodes in block/flowchart views, 5 to 7 participants in sequences, heavy fan-in/fan-out hubs, or multiple crossing backward cycles). Flag meaningless single-letter node IDs (`A`, `B`, `C`).
6. **Edge semantics and direction.** Flag unlabeled arrows, ambiguous sync vs async flows, missing start/end cues, or inconsistent reading direction (fighting vertical and horizontal paths at once).
7. **Accessibility and grayscale clarity.** Flag color-only meaning (red/green, green-for-planned), missing legends when custom line styles appear, low-contrast fills, tiny scaled-down text, and missing text alternatives or `title`/`desc` on SVGs.

## How to split a tangled diagram

When a diagram exceeds its budget or mixes levels, split by **one question per diagram** instead of shrinking fonts:

- **Context vs container vs code**: put system boundaries and external actors in Diagram 1 (README overview); put service-to-store flows in Diagram 2 (design doc); put internal functions, cookies, or columns in prose, a sequence diagram, or an ERD.
- **Sync path vs async/batch path**: separate the live request-response loop from offline indexing, analytics pipelines, and audit streams when they tangle into cycles.
- **Core happy path vs error/operations**: keep the architecture overview focused on major links; push retry/timeout/failure branches into a dedicated sequence or state diagram.

## Presenting the review

- Name what already works in one or two crisp lines before listing defects (especially helpful so teams know what to preserve).
- **Count nodes and edges from the actual source before quoting numbers** — never estimate counts by eye.
- Rank findings by severity (`High` / `Medium` / `Low`) with exact quoted IDs, lines, or labels from the input and a concrete fix for each.
- When giving a cleaned-up replacement for `FIX` or `REDRAW`, keep it strictly grounded in the input's confirmed facts — drop nothing silently, leave no replacement edges mysteriously unlabeled (use `[verify protocol]` or brief action verbs when needed), remove ephemeral instance IDs consistently across the whole replacement, and list unconfirmed details under "Verify with author" only if facts are actually missing.
- For a clean diagram (`PASS`), resist inventing churn: confirm readiness and stop after at most one or two clearly optional notes.
