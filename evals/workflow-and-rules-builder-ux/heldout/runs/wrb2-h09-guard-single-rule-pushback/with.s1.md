Build a **plain settings card with an `Active` / `Paused` toggle**—not a node studio.

### What to design instead

A single compact settings screen (or card inside portal settings) containing:

- **Header & state:** Automation name, quiet `Saved` / `Unsaved changes` state, and an `Active` / `Paused` toggle with both an icon and text label (never color alone).
- **Fixed trigger line:** Read-only summary—*When a patient uploads an insurance card photo*.
- **Email action fields:** Front-desk recipient email input (e.g., placeholder `front-desk@clinic.example`), plus optional subject/message template with an insertable review-link variable so staff can preview what arrives without dragging tokens across nodes.
- **Inline validation & pressable save:** Keep `Save` / `Activate` pressable (except during an in-flight request). If the recipient address is missing or invalid, clicking routes focus directly to that field with a clear inline error instead of leaving a silently disabled button.
- **Test (dry-run) control:** A `Send test` action using a clearly labeled sample upload payload so staff can verify the review link and message wording before enabling the live automation.

### Why to skip the infinite-canvas chrome

Every requested canvas feature exists to manage spatial complexity that a single trigger-to-action rule does not have:

- **Dot grid, zoom/pan HUD, and minimap:** Designed for sprawling graphs that exceed one viewport. Here they wrap two fixed elements that fit in a fraction of a screen—and introduce the risk of accidentally panning the rule out of view.
- **Bézier wires, typed ports, and auto-layout:** Solve multi-branch routing, incompatible data links, and overlapping node sprawl. With one fixed trigger feeding one fixed email action, they add connection friction and layout overhead for zero benefit.
- **Operational clarity & accessibility:** Clinic operations staff updating a front-desk inbox need a setting they can read and verify in seconds. A form handles keyboard navigation, screen readers, and error recovery natively—without needing custom non-drag graph controls, padded port hit targets, or drag-grouped undo history.

### When to move up a tier

Use the lightest surface that matches actual workflow topology, not visual flair:

| Surface | Topology trigger (upgrade when...) | Insurance-card example | Leave out |
| --- | --- | --- | --- |
| **Plain settings form / toggle** *(build now)* | One trigger produces one fixed action. | Upload photo → email front desk a review link. | Step cards, `+` insert chains, canvas, minimap, ports, auto-layout. |
| **Vertical linear step list** | The trigger gains a second ordered action, a filter gate, a delay, or one simple inline condition. | Upload → filter by clinic location → email front desk → wait → send reminder if unreviewed. | Freeform x/y dragging, pan/zoom HUD, minimap, Bézier wires, typed ports. |
| **Nested conditional rule tree** *(standalone or embedded)* | Eligibility or routing hinges on grouped `ALL` / `ANY` boolean criteria without multi-step orchestration. | Match uploads needing review by plan type, visit date, and missing card side (can embed inside a linear filter inspector). | Action nodes, execution edges, pan/zoom canvas, scheduler chrome. |
| **2D node-based canvas** | Flows need parallel fan-out/fan-in merges, 3+-way routers/switches, retry or iteration loops, or explicit per-step `On error` fallback branches. | Upload → run OCR and eligibility check in parallel → merge → switch on *verified / unreadable / inactive / timeout* with retry loops and fallback paging. | Giant multi-field forms inside nodes; blocking configuration modals. |

If the clinic lead worries about future-proofing, keep the saved configuration structured as a `trigger` + `action` object so it can cleanly evolve into a step list later without shipping unused canvas chrome today. (Conversely, if a team ever ships a node canvas and real saved automations stay 2–6 straight steps with no merges or loops, demoting back to a linear list is the right move.)
