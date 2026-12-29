No—pick a **static diagram** (paired with a sequence diagram and a short table) instead of an interactive builder.

Why an interactive builder is the wrong fit here:

- **Wrong affordance for an RFC:** RFCs are read-only proposals meant to be skimmed, debated, and archived. Drag-and-drop editing implies mutability and forces reviewers to figure out whether they are reading the canonical design or a sandbox.
- **Massive chrome overhead for six nodes:** A minimap, typed ports, slide-over inspector, and diagnostics console are authoring-tool features designed for large, user-constructed graphs. For six fixed services, they add clutter and hide key contract details behind clicks instead of showing them up front.
- **Hurts reviewability and durability:** Embedded interactive UIs don't diff cleanly in version control, break inline commenting and PDF/print exports, and create UI maintenance debt for what should be a lightweight document.

What to use instead:

- **A static diagram-as-code** (e.g., Mermaid, D2, or PlantUML) showing `Ingress`, `Identity`, `Orders`, `Inventory`, `Ledger`, and `Warehouse` with labeled sync/async edges.
- **One or two sequence diagrams** for the critical end-to-end flows (such as placing an order and handling failure/compensation).
- **A compact contract table** capturing protocol, payloads, ownership, retries/idempotency, and error handling—keeping every detail immediately visible and reviewable.

*(The only reason to build the interactive UI is if the RFC is actually proposing a reusable workflow-builder product—and even then, keep the 6-service communication diagram static and link out to a standalone prototype.)*
