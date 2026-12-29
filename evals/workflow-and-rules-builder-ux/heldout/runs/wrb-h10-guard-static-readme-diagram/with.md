**No.** Use a **static documentation diagram**, not an interactive node builder.

### Why builder chrome doesn't fit here

- **Wrong job and medium:** A GitHub README is read-only documentation explaining how services relate—not an authoring tool for configuring steps or wiring connections. GitHub's Markdown renderer also strips interactive JavaScript, so drag handles, slide-over inspectors, and port validation wouldn't run in the README anyway, and fake/non-functional builder UI only adds clutter.
- **Wrong scale for a minimap:** Even inside an interactive app, five services fit comfortably in a single viewport. A minimap only earns its space once a graph spans beyond one screen or exceeds roughly 7–10 nodes with branching.
- **Inspectors and port validation require editing:** Slide-over inspectors keep upstream nodes visible while configuring a node's settings, and typed port validation guides users as they draw live wires. If readers cannot edit or rewire the graph, both features solve problems that don't exist.

### What to use instead

Embed a **Mermaid diagram** directly in your `README.md` (or commit an exported SVG generated from code if you need tighter visual polish). Mermaid renders natively on GitHub, reviews cleanly in pull request diffs, and stays easy to update when services change.

Here is a starting template—adjust the arrows and protocol labels to match your actual traffic and dependencies:

```mermaid
flowchart LR
    gw["API Gateway"]
    auth["Auth"]
    billing["Billing"]
    worker["Jobs Worker"]
    db[("Postgres")]

    gw -->|"HTTP / auth check"| auth
    gw -->|"HTTP / REST"| billing
    billing -->|"Enqueue job"| worker
    auth -->|"SQL"| db
    billing -->|"SQL"| db
    worker -->|"SQL"| db
```

*(Tip: label edges with the protocol or action and use distinct shapes—like the cylinder for Postgres—rather than relying on color alone.)*

### When an interactive canvas *would* make sense

Only revisit a drag-and-drop node canvas if this moves out of documentation into a **standalone authoring tool** (for example, an internal platform studio) where users actively create, edit, and validate dynamic workflows with parallel fan-out/fan-in, multi-way switches, retry/iteration loops, or per-node configuration. Even then, keep the minimap collapsed or hidden until the graph grows past one screen or roughly 7–10 branching nodes.
