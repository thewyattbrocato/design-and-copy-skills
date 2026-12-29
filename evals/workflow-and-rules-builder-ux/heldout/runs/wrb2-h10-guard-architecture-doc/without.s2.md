**Pick a different format.** An interactive drag-and-drop workflow builder is the wrong tool for documenting six services in an engineering RFC.

### Why not an interactive builder?
- **Read vs. author mismatch:** An RFC is a proposal meant to be read, scanned, and critiqued. Reviewers need to understand fixed service interactions, not drag nodes around or rewire edges.
- **Disproportionate complexity and clutter:** Six services fit comfortably in a single viewport. A minimap, drag-and-drop canvas, typed ports, and diagnostics console add substantial build and maintenance cost while obscuring the actual design.
- **Hidden details:** A slide-over inspector tucks key information (contracts, payloads, timeouts, error handling) behind clicks instead of keeping it visible for quick comparison and review.
- **Poor RFC ergonomics:** Embedded interactive apps are hard to diff in version control, comment on inline, search, archive, or export cleanly.

### What to use instead
- **1 static architecture diagram** (e.g., Mermaid `flowchart`, PlantUML, or D2) showing `Ingress`, `Identity`, `Orders`, `Inventory`, `Ledger`, and `Warehouse`, with labeled sync/async edges and protocols.
- **1–2 sequence diagrams** covering the primary flow and key failure/retry paths (e.g., order placement and rollback/compensation).
- **A concise contract table** listing each service's inputs/outputs, protocol, SLA, and failure behavior so everything is scannable at once and diffable in PRs.

Only build an interactive canvas if the RFC is actually proposing a reusable, user-facing workflow builder—and even then, keep the RFC diagrams static and link to a separate prototype.
