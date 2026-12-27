All four fit **Mermaid** because the scopes are small, Mermaid is git-diffable text-as-code, and it renders natively in Markdown READMEs and design docs with no build step.

| # | Diagram type | Format & syntax | Why it fits (and key limit) |
| --- | --- | --- | --- |
| **1. Tables, keys, ownership & nullable joins** | Entity-relationship diagram (ERD) | **Mermaid** `erDiagram` | Crow's-foot cardinality encodes optional/nullable joins (`|o..o{`), line style distinguishes non-identifying (`..`) vs. identifying (`--`) links, and entity blocks list `PK`, `FK`, and `UK` tags. **Limit:** Mermaid `erDiagram` does not natively model table/service ownership, enforce column-level FK constraints, or visually connect a specific FK column to its referenced PK column — add short inline comments or a 1-line note beneath the diagram for ownership, exact FK-to-PK pairs, and any nullable dual-path rules (or supplement with a compact ownership table). |
| **2. Subscription lifecycle** | State machine | **Mermaid** `stateDiagram-v2` | Directly shows the 5 valid states (`trialing`, `active`, `past_due`, `paused`, `canceled`), explicit start/terminal markers (`[*]`), and the webhook or timer event triggering each transition (`StateA --> StateB : trigger`). Keeps transitions auditable in PR diffs without dragging service boxes into the view. |
| **3. Failure flow across 4 services** | Sequence diagram | **Mermaid** `sequenceDiagram` | Four participants sits comfortably under the ~5–7 readability budget. Time runs strictly top-to-bottom, arrow types separate sync requests (`->>`), replies (`-->>`), async events (`-)`), and failed calls (`-x` / `--x`), and `alt` / `else` / `end` captures error branches. *(If a call times out with no reply, note the caller-side timeout inside `alt` rather than drawing a fake return arrow.)* |
| **4. Repo README boundary overview** | Block / C4-lite diagram | **Mermaid** `flowchart LR` (or `TB`) | Six primary nodes (3 services, 1 DB, 2 external providers) fits easily inside a ~10–12 node budget. Labeled `subgraph` blocks define the internal vs. external boundary, shapes distinguish services (rectangles) from the database (cylinder), and edge labels name protocols or actions — all readable straight in the README. |

**Why not the other formats here**
- **Graphviz DOT:** Better when a dependency graph is too large or tangled for Mermaid's layout (or if your repo already standardizes on DOT).
- **Custom SVG:** Harder to review and edit in git; save it for custom spatial layouts, print/slide figures, or strict grayscale polish.
- **Interactive HTML:** Overkill for static design docs and READMEs; save it for workshops, mode toggles, or interactive drill-down walkthroughs.

*(If your repo already standardizes on DOT or PlantUML, match that convention instead of introducing Mermaid.)*
