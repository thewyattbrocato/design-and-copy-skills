For all four, plain-text **Mermaid** is the best fit if your priority is keeping diagrams lightweight, diffable, and natively rendered in Markdown/git hosts—with one optional escape hatch to **Graphviz DOT** on #1.

| # | Question | Diagram Type | Rendering Format |
| --- | --- | --- | --- |
| 1 | Table ownership, PK/FK, nullable joins | Entity-Relationship Diagram (ERD) | **Mermaid (`erDiagram`)** *(or **Graphviz DOT** if ownership clusters/table count grow)* |
| 2 | Lifecycle transitions across webhooks & timers | State diagram (FSM) | **Mermaid (`stateDiagram-v2`)** |
| 3 | Time-ordered calls & error paths across 4 services | Sequence diagram | **Mermaid (`sequenceDiagram`)** |
| 4 | Big-picture boundary for 3 services, 1 DB, 2 providers | C4-style system/container context diagram | **Mermaid (`flowchart LR` with `subgraph`)** |

### Why each fits

1. **Table ownership, keys, and nullability — ERD in Mermaid (`erDiagram`)** *(Graphviz DOT as an alternative)*  
   `erDiagram` gives you `PK`/`FK`/`UK` markers, types, comments, and crow's-foot cardinality/optionality (`|o` / `}o` vs. `||` / `}|`) to express nullable vs. required joins, with zero build step and clean PR diffs.  
   *Caveat:* Mermaid `erDiagram` does not support `subgraph` grouping, so show ownership with table prefixes or entity comments (e.g., `billing_invoices`). If you have more than ~12–15 tables or specifically want boxed ownership boundaries and port-to-port edges from an exact FK row to its target PK row, switch this one to **Graphviz DOT** (`subgraph cluster_*` + HTML-like table nodes)—at the cost of needing a build/CI step to render it to SVG for Markdown viewers.

2. **Subscription lifecycle — State diagram in Mermaid (`stateDiagram-v2`)**  
   Five states (`trialing`, `active`, `past_due`, `paused`, `canceled`) is the sweet spot for `stateDiagram-v2`. It handles initial/terminal markers (`[*]`), labeled webhook/timer transitions, guard notes, and clean text diffs when a transition is added or changed.

3. **Failure flow across 4 services — Sequence diagram in Mermaid (`sequenceDiagram`)**  
   Sequence diagrams make chronological ordering explicit across lifelines, and Mermaid gives you dashed error/response arrows (`-->>`), activation bars, and `alt`/`else` or `opt` blocks for payment failures and retries. You can insert a new call without manually shifting coordinates, which would be painful in SVG and awkward in Graphviz.

4. **README big-picture boundary — C4-style context diagram in Mermaid (`flowchart LR`)**  
   At 6 nodes (3 services, 1 DB, 2 external providers), a `flowchart` with a `subgraph` for your system boundary, cylinder notation (`[(Database)]`), and labeled directional arrows communicates C4-level boundaries cleanly and renders reliably across GitHub, GitLab, and IDE previews. Prefer standard `flowchart` over Mermaid's experimental `C4Context`/`C4Container` syntax for more predictable layout and renderer compatibility.

### Why not custom SVG or interactive HTML here?
- **Custom SVG** produces noisy diffs, requires manual layout updates whenever a service or transition changes, and needs extra care for light/dark themes in READMEs. Reserve it for static, high-polish brand visuals that rarely change.
- **Interactive HTML** won't render inline in Markdown/READMEs and adds hosting/maintenance overhead for small diagrams that don't need filtering, zooming, or drill-downs.
