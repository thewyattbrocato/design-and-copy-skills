**Pick a static documentation diagram, not an interactive builder.**

An internal engineering RFC is read-only documentation for explaining system design, not an authoring surface for configuring or executing automations. Embedding builder chrome works against readers:

- **Unneeded authoring controls:** Drag-and-drop handles, typed connection ports, and a diagnostics console suggest editable, executable state that doesn't exist in an RFC—and add visual noise and maintenance cost.
- **Hidden context:** A right-side slide-over inspector tucks key communication details behind clicks when RFC reviewers need to scan contracts, call direction, sync/async boundaries, and failure handling inline on the page.
- **Unnecessary minimap:** Six services (`Ingress`, `Identity`, `Orders`, `Inventory`, `Ledger`, `Warehouse`) fit comfortably in a single viewport. Even in a real interactive canvas, a minimap should stay hidden unless the graph exceeds one screen (roughly 7–10+ branching nodes).

**What to use instead**
- A **static architecture/topology diagram** (for how the six services connect and own boundaries) and/or a **static sequence diagram** (for step-by-step call order and error/retry paths), rendered directly in the RFC (e.g., Mermaid or clean SVG) with brief prose or a compact table beneath it for protocols, payloads, and failure modes.

**When to upgrade later**
Move to an interactive 2D node canvas only if the product need shifts from *documenting* communication to *authoring, validating, or dry-running* orchestration flows—particularly once users manage parallel fan-out/fan-in, multi-way routing, retry loops, or explicit error-catch branches (and add a minimap only once the graph outgrows one viewport).
