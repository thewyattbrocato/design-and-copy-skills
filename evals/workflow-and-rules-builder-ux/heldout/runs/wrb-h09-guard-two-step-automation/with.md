Build a **plain settings card with an enable/disable toggle and inline email/PDF configuration**—not an infinite-canvas node builder.

### Why the canvas chrome hurts here
Your automation has one fixed trigger (**monthly invoice is marked paid**) and one fixed action (**email the customer a PDF receipt**). That topology has no branching, merging, loops, or multi-step sequencing.
- **Dot grid, pan/zoom HUD, minimap, and auto-layout** exist to keep sprawling graphs navigable and tidy. On a two-part rule, they are empty chrome that wastes viewport space and introduces ways to lose content off-screen or zoom into nothing.
- **Bézier connector wires and typed ports** exist to clarify complex fan-out/fan-in and block invalid connections. With only one valid source-to-destination pair, wiring turns an obvious on/off billing preference into a fragile manipulation task.

### What to actually design
- **Rule header & status toggle:** State the rule in plain language (*"When a monthly invoice is marked paid, email the customer a PDF receipt"*) beside a reversible `Active` / `Paused` toggle paired with an explicit text label and icon (never a color-only dot), plus a quiet saved/unsaved state.
- **Compact receipt settings form:** Show only the editable billing controls users actually care about—for example, sender/reply-to details, email subject and body (with insertable invoice tokens like invoice number or billing period), and a live PDF receipt preview. Keep everything in a single calm card instead of hiding fields inside nodes or blocking modals.
- **Safe test / dry-run action:** Add a clearly labeled test control (e.g., `Send test receipt · Sample data`) that previews or sends a sandbox copy without emailing real customers, keeping live sending unmistakably separate from testing.
- **Inline validation & pressable primary action:** Validate fields inline right where the issue lives (e.g., missing subject or malformed reply-to address). Keep `Save` / `Enable` pressable (except while a request is in flight); clicking it with unresolved errors should jump focus straight to the first broken field instead of silently disabling the button.
- **Baseline accessibility:** Rely on standard form tab order and keyboard controls—no drag gestures required—and pair status and error cues with text and icons so everything reads clearly in grayscale.

### When to upgrade later
You aren't boxing the product in by starting with a settings card. Wait until a concrete topology change forces a heavier surface:

| Surface | Topology trigger to move here | Still leave out |
| --- | --- | --- |
| **Plain settings card / toggle** *(build now)* | One fixed trigger driving one fixed action. | Step lists, `+` inserters, dot grids, pan/zoom, minimaps, ports, auto-layout. |
| **Vertical linear step list** | The billing trigger gains a second ordered action, a filter gate, a delay, or a conditional skip. | Freeform x/y dragging, pan/zoom HUD, minimap, Bézier wires, typed ports. |
| **Nested conditional rule tree** *(standalone or embedded)* | Pure `ALL`/`ANY` boolean eligibility rules determine whether the automation applies, with no extra orchestration steps. | Execution edges, action nodes, scheduler chrome, pan/zoom canvas. |
| **2D node-based canvas** | Users need parallel fan-out/fan-in, 3+-way routers, retry/iteration loops, or explicit per-step failure-recovery branches (demote back to a linear list if most saved flows stay straight 2–6 step chains). | Multi-field forms crammed inside node cards; centered blocking config modals. |

If the founder wants a visual "automation" feel for stakeholder demos, put a compact read-only flow summary line inside the settings card (e.g., `Invoice marked paid → Email PDF receipt`) rather than shipping builder chrome users have to fight to turn on receipts.
