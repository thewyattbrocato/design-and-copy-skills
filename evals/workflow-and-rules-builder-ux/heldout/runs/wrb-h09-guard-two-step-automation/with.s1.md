Design a **plain settings card with an On/Off toggle**—not an infinite-canvas node builder.

### Why skip the canvas

Your workflow has a **1-trigger, 1-action** topology (*when a monthly invoice is marked paid → email the customer a PDF receipt*). There are no branches, merges, loops, parallel paths, or user-authored steps to arrange.

- **Minimap, dot grid, and pan/zoom HUD** solve navigation for graphs larger than a viewport; here, two items already fit comfortably in one compact card.
- **Auto-layout and Bézier wires** organize spatial tangles that cannot occur with a single connection.
- **Typed ports** prevent invalid wiring across many incompatible nodes; with one fixed action, they add interaction overhead with zero protection benefit.
- **Added UX and build cost:** an infinite canvas forces you to solve drag undo, keyboard traversal, port hit-targets, and viewport recovery just so a billing admin can flip a receipt email on—slowing down the primary task.

### What to actually design

A single **Automatic receipt email** settings card containing:

- **One clear summary sentence** matching the rule (*"When a monthly invoice is marked paid, email the customer a PDF receipt."*).
- **Explicit status toggle** with a text label (`On` / `Off` or `Live` / `Paused`), not a color-only dot.
- **Only the real configuration controls** inside the card—for example, sender/reply-to address, recipient field (billing contact), email subject/body or PDF receipt preview, and a clearly labeled **Send test email (sample payload)** action so admins can verify output safely without emailing a real customer.
- **Inline validation** directly on missing fields, keeping **Save** / **Turn on** pressable so clicking it focuses the first incomplete field instead of leaving a silently disabled button or a fleeting toast.

### When to move up a tier

Only add heavier UI chrome when the underlying product topology actually changes:

| Surface | Fits when… | Upgrade trigger from the tier above | Leave out |
| --- | --- | --- | --- |
| **Plain settings card / toggle** *(build this now)* | One fixed trigger produces one fixed action. | — | Step cards, `+` insert chains, canvas, minimap, ports, auto-layout. |
| **Vertical linear step list** | Sequential steps (`Trigger → Filter → Actions → Delay`), optionally with one simple inline condition. | Users can add a second ordered action (e.g., notify Slack after emailing), a filter gate (e.g., skip invoices under `$X`), or a delay. | Freeform x/y dragging, dot grid, pan/zoom HUD, minimap, Bézier wires, typed ports. |
| **Nested rule tree** *(embedded in a filter/condition)* | Pure boolean eligibility rules using `Match ALL` / `Match ANY` groups. | Eligibility requires nested `AND`/`OR` customer or invoice conditions (not just one simple filter). | Action nodes, execution wires, canvas chrome. |
| **2D node-based canvas** | Parallel fan-out/fan-in, 3+-way routers, retry/iteration loops, or explicit error-catch branches. | Workflows need parallel actions that merge back together, multi-way routing, loops, or visual failure-recovery paths. | Giant multi-field forms inside node cards; blocking configuration modals. |
