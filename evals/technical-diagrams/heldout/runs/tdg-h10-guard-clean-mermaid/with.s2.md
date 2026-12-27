**PASS** — ready to merge as-is; nothing here blocks shipping the README.

What already works:
- Right notation and scope (`flowchart LR`, **5 nodes**, **4 edges**, **1 subgraph**) with a single, consistent abstraction level and no crossing paths.
- Valid, portable Mermaid syntax: all node labels (`S3`, `Q`, `W`, `DB`, `Out`) and all four edge labels are quoted, arrows use `-->`, there is no lowercase `end` ID, and there is no pinned theme frontmatter.
- Every edge carries a concrete label (`"S3 event"`, `"batch of 10"`, `"insert row"`, `"put parquet"`), and there is no color-only encoding, so it stays readable in grayscale and light/dark themes.

Two genuinely optional, non-blocking tweaks if you ever revisit it:
1. **Store shape consistency (`S3`, `Out` vs. `DB`)**: `DB[("Metadata DB")]` uses a cylinder, while `Out["Processed Bucket"]` (next to it inside `Storage`) and `S3["Raw Uploads Bucket"]` use rectangles. Switching both buckets to `[("...")]` makes persistent-store shapes consistent.
2. **No-op `direction TB` in `subgraph Storage`**: In Mermaid's default flowchart renderer, a subgraph's `direction` is ignored when its nodes (`DB`, `Out`) link to a node outside it (`W`). Both stores still land in the same rank after `W`, so the layout renders fine today—it's just worth dropping or keeping in mind if you later expand `Storage`.
