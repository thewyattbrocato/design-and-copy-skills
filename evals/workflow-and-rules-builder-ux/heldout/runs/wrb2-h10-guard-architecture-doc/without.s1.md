**Pick a different format**—use static, text-based diagrams (like Mermaid, PlantUML, or D2) paired with short prose or a contract table.

Why an interactive workflow builder is the wrong fit here:

- **Wrong interaction model:** RFC readers are reviewing and critiquing a specific proposed design, not authoring pipelines. Making it draggable/editable blurs what the canonical proposal actually is and hides critical details behind slide-over clicks instead of letting reviewers scan them at once.
- **Massive overkill for six services:** A minimap, typed ports, drag-and-drop editing, and a diagnostics console solve authoring problems for complex, user-defined graphs—not documenting six services (`Ingress`, `Identity`, `Orders`, `Inventory`, `Ledger`, `Warehouse`).
- **Poor RFC reviewability and durability:** Text-backed static diagrams diff cleanly in PRs, work in exports/offline/comments, take minutes to build, and don't rot. An embedded builder adds frontend maintenance, hosting/dependency risk, and review friction for zero design benefit.

**What to use instead:**
1. A static **sequence diagram** showing call order, sync vs. async boundaries, and failure/retry paths (e.g., `Ledger` / `Inventory` / `Warehouse`).
2. Optionally, a simple **component diagram** for topology and a compact table listing contracts (protocol, payload/event, owner, timeout/retry).

If the engineer truly needs live schema validation or simulation, link to it as a separate companion prototype—don't make it the RFC's diagram.
