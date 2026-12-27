For a git-maintained design doc and README, plain-text diagrams that render natively in Markdown win on readability, diff cleanliness, and zero build tooling. Here is the best fit for each question:

| # | Diagram type | Rendering format | Core reason |
|---|---|---|---|
| 1 | **Entity-Relationship Diagram (ERD)** (crow's-foot notation) | **Mermaid** (`erDiagram`) — *use **Graphviz DOT** if ownership boxes or column-to-column edges matter* | Native `PK`/`FK` fields, nullable/optional cardinality, and clean text diffs; DOT adds what Mermaid lacks. |
| 2 | **State Machine Diagram** (UML statechart) | **Mermaid** (`stateDiagram-v2`) | Models states, event-labeled transitions, and terminal states cleanly with 1-line diffs. |
| 3 | **Sequence Diagram** | **Mermaid** (`sequenceDiagram`) | Purpose-built for chronological calls, return/error paths, and `alt`/`else` retry branches. |
| 4 | **C4 Container / System Context Diagram** | **Mermaid** (`flowchart` with `subgraph` boundaries) | Clean system-boundary framing and reliable rendering directly inside a repo README. |

---

### Why each fits

1. **Table ownership, PK/FK, and nullable joins → ERD in Mermaid (`erDiagram`) — or Graphviz DOT**
   - **Mermaid `erDiagram`** works well if the schema is modest: it renders directly in GitHub/GitLab Markdown, supports `PK`/`FK`/`UK` annotations and comments (e.g., nullable notes), and encodes optional/nullable joins via crow's-foot cardinality (`||--o{`, `|o--||`).
   - **Step up to Graphviz DOT** if *exact* ownership boundaries and FK tracing are central: Mermaid `erDiagram` can neither group tables into ownership boxes nor connect an arrow to a specific column row. DOT handles both (`subgraph cluster_*` + HTML-like table nodes with `<port>` anchors) and still diffs as plain text—at the cost of needing a build/render step (e.g., `dot -Tsvg` in CI) or a viewer extension since GitHub doesn't render DOT natively.

2. **Subscription lifecycle across webhook and timer events → State Diagram in Mermaid (`stateDiagram-v2`)**
   - Directly represents the 5 states, start/end markers (`[*]`), and labeled transitions distinguishing webhook vs. timer triggers (plus guard conditions or `<<choice>>` nodes). With only 5 states, Mermaid's auto-layout stays legible, and changing a transition is a single-line PR diff. *(Pair it with a compact transition table in Markdown if you also need idempotency or retry-count rules.)*

3. **Renewal failure across 4 services → Sequence Diagram in Mermaid (`sequenceDiagram`)**
   - 4 lifelines fit comfortably across a standard screen, and Mermaid natively handles time ordering, solid call vs. dashed error/return arrows, activation bars, and `alt`/`else` branches for retry vs. hard failure. Graphviz DOT struggles with vertical time alignment and lifelines, making it a poor fit here.

4. **Big-picture boundary in the README → C4 Container-level diagram in Mermaid (`flowchart`)**
   - 3 services and 1 database inside a boundary communicating with 2 external providers outside it is a textbook C4 Container view. Using a standard `flowchart` with a `subgraph` boundary and cylinder syntax (`[(DB)]`) is more predictable than Mermaid's experimental `C4Container` syntax—it renders reliably across GitHub, GitLab, and IDE previews and stays effortless to update when a service or provider is added.

---

### Why not custom SVG or interactive HTML here?
- **Custom SVG** gives pixel-perfect layout, but produces noisy XML diffs in PRs and forces manual coordinate tweaks (or a separate drawing tool) whenever a table, service, or edge changes. Save it for static, brand-polished docs where the diagram rarely changes.
- **Interactive HTML** adds a runtime/hosting burden, doesn't render inline in GitHub READMEs or standard Markdown previews, and is overkill for small diagrams (5 states, 4 lifelines, 6 nodes). Save it for large, sprawling graphs where pan/zoom/filtering is the only way to keep them readable.
