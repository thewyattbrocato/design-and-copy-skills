For all four, **Mermaid** is the best primary format: it keeps diffs readable in git, requires no build pipeline, and renders natively in GitHub, GitLab, and most Markdown doc viewers.

1. **Table ownership, PK/FK, and nullable join rules**
   - **Type:** Entity-Relationship Diagram (ERD) with crow's-foot notation
   - **Format:** **Mermaid (`erDiagram`)**
   - **Why:** Supports `PK`/`FK`/`UK` column markers, inline comments (for ownership/notes), and optionality symbols (`|o` / `o{` for nullable joins vs. `||` / `|{` for required ones) in clean, reviewable text. If the schema gets large enough that auto-layout tangles or you need visual service-ownership boxes with column-port arrows, switch this one to **Graphviz DOT** (`cluster_` subgraphs + HTML-like table nodes).

2. **Subscription lifecycle across webhook and timer events**
   - **Type:** State diagram (finite state machine)
   - **Format:** **Mermaid (`stateDiagram-v2`)**
   - **Why:** Models the 5 states, terminal transitions, and labeled webhook/timer events (plus guard conditions in notes) directly. One transition per line makes PR diffs trivial to cross-check against your billing state enum and transition handlers.

3. **Time-ordered calls and error responses across 4 services on renewal failure**
   - **Type:** Sequence diagram
   - **Format:** **Mermaid (`sequenceDiagram`)**
   - **Why:** Purpose-built for chronological request/response flows with 4 participants, covering error returns, `alt`/`else` failure branches, and `loop` retries. Adding or reordering a call is a one-line text edit—unlike fixed layouts where one inserted step shifts everything underneath.

4. **Big-picture boundary of 3 services, 1 database, and 2 external providers in the README**
   - **Type:** C4 Container diagram (system boundary diagram)
   - **Format:** **Mermaid (`flowchart` with `subgraph` boundaries)**
   - **Why:** Renders natively inside a repo README (raw DOT and interactive HTML don't), uses `subgraph` to separate your system boundary from external providers, and auto-lays out 6 nodes cleanly. Use standard `flowchart` rather than Mermaid's `C4Container` syntax for more predictable rendering and layout across Markdown viewers.

**When to use the other formats:**
- **Graphviz DOT:** Fallback for #1 only—better deterministic routing, column-level edges, and ownership clusters on large schemas, at the cost of a CLI/CI step to render images for Markdown.
- **Custom SVG:** Fallback for #4 only if the boundary rarely changes and you want exact visual layout/icons, at the cost of noisy XML diffs and a separate design source to keep in sync.
- **Interactive HTML:** Skip for all four. None of these is complex enough to justify maintaining HTML/CSS/JS, and Markdown READMEs won't execute it inline.
