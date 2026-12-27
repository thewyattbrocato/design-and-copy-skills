For all four, **Mermaid** is the right rendering format: it keeps diagrams plain text in git, diffs cleanly in PRs, and renders natively in most README and engineering doc viewers with zero build step.

1. **Table ownership, primary/foreign keys, and nullable join rules — Entity-relationship diagram (`erDiagram`) in Mermaid**
   - **Why:** Native support for `PK`/`FK`/`UK` column tags, identifying (`--`) vs. non-identifying (`..`) relationships, and exact crow's-foot cardinality—including `|o` for optional/nullable foreign keys—in readable text.
   - **Limit to note:** Mermaid `erDiagram` does not natively model service/team **ownership**, visually wire a specific FK column to its referenced PK column, or enforce nullable/dual-path join constraints. Cover those with short inline notes directly beneath the diagram (or use **Graphviz DOT** with `cluster_` subgraphs and port-level edges if you specifically need drawn column-to-column FK arrows and ownership boxes).

2. **Subscription lifecycle across webhook and timer events — State machine (`stateDiagram-v2`) in Mermaid**
   - **Why:** Purpose-built for discrete states (`trialing`, `active`, `past_due`, `paused`, `canceled`) with event-labeled transitions (`StateA --> StateB : trigger`). Explicit start (`[*] -->`) and terminal markers make it obvious which states are dead ends versus missing transitions. Keep service/database boxes out of it (use short transition notes only if a trigger needs context).

3. **Time-ordered calls and error responses across 4 services — Sequence diagram (`sequenceDiagram`) in Mermaid**
   - **Why:** Time reads strictly top to bottom, and 4 participants sits comfortably inside the ~5–7 participant readability budget. It separates sync requests (`->>`), replies (`-->>`), failed/rejected calls (`-x` / `--x`), and async events (`-)`), and groups failure branches cleanly inside `alt` / `else` blocks (represent caller-side timeouts with a `Note` rather than a fake response arrow).

4. **Big-picture boundary of 3 services, 1 database, and 2 external providers — Block / C4-lite diagram (`flowchart LR` or `flowchart TB`) in Mermaid**
   - **Why:** Six primary nodes is well within the ~10–12 node budget and fits a README directly. Labeled `subgraph` blocks show the internal vs. external boundary, shapes distinguish services/providers (`["..."]`) from the database (`[("...")]`), and solid vs. dotted arrows separate synchronous calls from async callbacks. (Use `LR` for wide README layouts or `TB` if the view renders narrow.)

**Why not the other three formats by default:** save **Graphviz DOT** for large, tangled dependency DAGs (or the column-to-column/ownership cluster caveat in #1), **custom SVG** for print/slide polish or strict spatial layout, and **interactive HTML** for guided walkthroughs, filtering, or step-through exploration—all three trade away lightweight git maintenance and zero-tooling README rendering that these four diagrams don't need.
