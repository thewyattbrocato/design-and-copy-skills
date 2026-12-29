**Pick a different format:** use a **static diagram** (or a pair of them), not an interactive workflow builder.

- **Read-only communication vs. authoring:** An RFC's job is to help reviewers read and critique a design—not edit or execute one. Drag-and-drop handles, a slide-over inspector, typed ports, and a diagnostics console add UI clutter, distract from the architecture, introduce maintenance overhead, and obscure contract details behind clicks instead of keeping them visible on the page.
- **Scale:** Even if this *were* an editable canvas, six services (`Ingress`, `Identity`, `Orders`, `Inventory`, `Ledger`, `Warehouse`) fit easily in a single viewport. A minimap is only useful once a graph spans beyond one screen or roughly 7–10+ branching nodes.

**What to use instead:**
- A **static architecture/system diagram** (e.g., SVG or Mermaid) showing the six services, labeled communication paths, and sync/async boundaries.
- Add a **static sequence diagram** if call ordering, auth hops, retries, or failure paths matter, and put payload schemas, error handling, or service responsibilities in RFC prose or a compact table rather than a hidden inspector.

**When to upgrade:** Move to an interactive 2D node canvas only if this shifts from documentation to an **authoring/orchestration product** where users actually assemble, validate, and run workflows with branching, parallel fan-out/fan-in, multi-way switches, loops, or error-catch paths—and keep the minimap collapsed or hidden until graphs outgrow one viewport (~7–10+ branching nodes).
