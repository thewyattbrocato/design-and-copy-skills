Design a **plain settings card / form with an explicit on/off toggle**, not an infinite-canvas node studio.

### What to design instead

A single, calm card on your portal's settings page containing only what clinic operations actually needs to control:

- **Fixed trigger line (read-only):** *When a patient uploads an insurance card photo*
- **Action settings:** front-desk recipient email input (validated for one or more addresses) and, if ops actually needs to customize it, optional subject/note text with the review link previewed
- **Explicit status toggle:** `Live` / `Paused` using both text and an icon/state label (never a color-only dot)
- **Dry-run verification:** a `Send test email` button using a clearly labeled sample upload payload so staff can confirm inbox delivery and link behavior without waiting for a real patient upload
- **Forgiving validation:** keep `Save` pressable rather than silently disabled; if a recipient address is missing or malformed, flag the field inline and move focus straight to it on submit

### Why skip the infinite-canvas node studio

Every piece of the requested chrome solves a graph-navigation or topology problem that a single trigger-to-action rule does not have:

- **No graph to navigate:** With one trigger and one fixed action, there are no splits, merges, loops, or spatial clusters. A dot grid, zoom/pan HUD, and auto-layout add visual clutter and layout mechanics around a single sentence of logic.
- **No off-screen canvas:** An interactive minimap only earns its viewport space once a graph spans beyond one screen or exceeds roughly 7–10 branching nodes.
- **No wiring errors to guard against:** Bézier wires and typed ports prevent invalid connections across many heterogeneous steps. Here, they turn flipping a toggle and editing an email address into drag-and-drop plumbing—slowing down routine ops edits, adding keyboard/accessibility overhead, and leaving your team maintaining canvas infrastructure nobody needs.
- **Zero risk of "form crammed into a card":** Putting email fields into a compact floating node card forces cramped inputs or extra inspector hops for a screen that would fit cleanly in a standard form with full keyboard tab order.

### When to upgrade (and to what)

Match the authoring surface strictly to workflow topology—not visual flair—and revisit only when one of these structural changes arrives:

| Surface | Exact topology trigger to move here | Clinic portal example |
| --- | --- | --- |
| **Plain settings form / toggle** *(build now)* | 1 trigger → 1 fixed action | Card photo uploaded → email front desk a review link |
| **Vertical linear step list** | Trigger gains a 2nd ordered action, a filter gate, a delay, or a single simple conditional skip (no merges or loops) | Uploaded → filter step → wait buffer → email front desk → log follow-up task |
| **Nested conditional rule tree** *(embeddable sibling)* | Pure boolean eligibility/matching logic (`Match ALL` / `Match ANY` groups) with no multi-step orchestration or delays | Rules deciding whether an upload matches criteria inside a single filter or condition inspector |
| **2D node-based canvas** | Parallel fan-out/fan-in that merges back, a 3+-way router, retry/iteration loops, explicit per-step `On error` branches, or multi-step async paths triggered by different rule matches | Uploaded → run two checks in parallel → merge results → switch across 3+ queues with retry/fallback branches |

*(Note: Even after upgrading, keep checking actual usage—if a canvas later ends up holding mostly 2–6 straight steps with no merges or loops, demote it back to a linear list rather than forcing everyone onto a graph.)*

If you'd like, I can sketch the layout and interaction spec for the settings card—or a vertical linear version if a second step is already on the roadmap.
