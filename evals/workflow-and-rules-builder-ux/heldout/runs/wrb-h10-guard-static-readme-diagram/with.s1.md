**No.** Use a **static, read-only diagram** instead — do not add drag-and-drop editing, a right-side inspector, port validation, or a minimap to a GitHub README diagram.

### Why builder chrome doesn't fit here

- **Wrong surface and medium:** A README is read-only documentation, not an authoring tool. GitHub Markdown also strips custom JavaScript, so an interactive canvas wouldn't run inline anyway.
- **Zero benefit for readers:** Drag handles, inspectors, and port rules exist to prevent editing mistakes while users configure live flows. For readers trying to understand how services talk, they are pure visual noise.
- **Too small for a minimap even in an app:** Five services fit comfortably in a single viewport. Minimaps only earn their space once a graph spans beyond one screen or exceeds roughly 7–10 branching nodes.

### What to use instead

| Option | Best when |
| --- | --- |
| **Mermaid fenced block in `README.md`** | You want GitHub to render it natively, keep diffs readable in PRs, and support light/dark mode automatically with zero build step. |
| **Version-controlled SVG** (e.g., from D2, PlantUML, or Excalidraw) | You want stricter visual polish and exact layout control; commit the source file next to the SVG so it stays maintainable. |

A minimal Mermaid starting point (replace the placeholder arrows and labels with your actual calls and protocols):

```mermaid
flowchart LR
  Gateway["API Gateway"]
  Auth["Auth"]
  Billing["Billing"]
  Worker["Jobs Worker"]
  DB[("Postgres")]

  %% Replace with your actual communication paths
  Gateway --> Auth
  Gateway --> Billing
  Billing --> Worker
  Auth --> DB
  Billing --> DB
  Worker --> DB
```

*(If request ordering matters more than component topology — e.g., tracing a single checkout flow — use a Mermaid `sequenceDiagram` alongside or instead of the flowchart.)*

### When an interactive node builder *would* be justified

Only invest in a 2D node canvas with a contextual right-side inspector and live port validation if the goal shifts from **documenting** five services to **authoring and operating** a live orchestration tool where users wire, configure, and run workflows with parallel fan-out/fan-in, multi-way switches, or retry/iteration loops. Even then, keep the minimap collapsed or hidden until graphs actually outgrow a single screen.
