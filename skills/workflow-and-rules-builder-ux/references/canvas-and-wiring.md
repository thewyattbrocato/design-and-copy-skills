# 2D node canvases and wiring

When topology truly earns a 2D node canvas (parallel fan-out/fan-in, multi-way switches, loops, or complex merges), spatial orientation, compact card anatomy, forgiving connections, and keyboard access keep the workspace trustworthy as graphs grow.

## Spatial grounding and navigation

- **Subtle grounding grid.** Render a quiet dot matrix or fine light grid behind nodes so panning creates immediate optical-flow feedback and alignments read naturally. Enable optional grid snapping (for example 16px or 20px starting step) while dragging so cards line up without pixel fidgeting.
- **Pan gestures and cursor cues.** Support trackpad two-finger scroll/pan, `Space`+drag, and middle-mouse drag. Show `grab` / `grabbing` cursor feedback during canvas pans so users know whether they are dragging the plane or a node.
- **Pointer-centered, bounded zoom.** Zoom toward the cursor focal point so the node under the pointer never flies off screen. Bound zoom to a sensible starting range (for example 15%–250% or 10%–400% depending on graph density) so users cannot zoom to microscopic dust or a single blank pixel.
- **Persistent view-controls HUD.** Anchor a compact corner HUD (typically bottom-left, keeping clear of the right inspector and bottom console) containing:
  - Zoom out (`-`) and zoom in (`+`) buttons with accessible names
  - Current zoom percentage readout (`100%`; clicking resets to `100%`)
  - `Fit to screen` button (common shortcut `Cmd/Ctrl+0` or `Shift+1`, with `Shift+2` optional for fit-selection) that frames the graph inside the **unoccluded canvas region**—subtracting any open side inspector, corner HUD, and bottom diagnostics bar, plus modest breathing margin—so nodes never land tucked behind chrome.
  - Optional interactive lock/read-only toggle when reviewers inspect live graphs
- **Auto-hiding interactive minimap.** Show a compact minimap in a free corner once the graph spans beyond the current viewport (or roughly beyond 7–10 nodes with branching). Support clicking to recenter and dragging the viewport rectangle to pan. Reflect semantic states on minimap blocks (matching error/selected borders, not only tiny color flecks). Hide or allow collapsing the minimap whenever the entire graph fits on screen. Mark decorative minimap SVG layers `aria-hidden="true"` (or expose a toggle button outside it) so screen readers do not wade through redundant node boxes.

## Compact node anatomy and contextual inspector

Keep the graph readable as a map, not a wall of form controls.

- **Glanceable card face.** Each node displays only:
  1. **Category header:** icon + concise category tag text (e.g., `Trigger`, `Transform`, `Condition`, `Action`) + editable node title
  2. **Status cue:** configured vs needs-input/error vs paused badge (icon + text + border change, readable in grayscale)
  3. **Active-setting summary:** 1–2 short lines summarizing what the node actually does (for example: *Threshold: soil moisture < 28%*)
  4. **Labeled ports:** named outgoing branch labels (`True` / `False`, `High` / `Normal` / `Low`) directly beside each output handle on branching nodes
- **Distinct visual states.** Design four clear node states using border weight/style, shadow/ring, and text cue (never tint alone): `default`, `hover`, `selected` (crisp high-contrast ring), and `error` (dashed/thickened border plus explicit warning/error badge).
- **Avoid inline form walls.** Do not embed credentials dropdowns, SQL editors, retry counts, timeouts, tags, and notes inside canvas cards. Move all editing into a contextual inspector.
- **Right-side slide-over inspector.** Selecting a node opens a persistent right-side panel (starting desktop width around 380–460px; responsive full sheet on narrow viewports) while the graph remains visible on the left. Avoid centered blocking modals with dark backdrops—users need to see upstream node names, branch labels, and error positions while configuring a step.
- **Upstream variable chips with sample context.** Inside the inspector, surface clickable upstream output tokens (for example `{{Reading.moisture_pct}}` or structured chips) grouped by source node, showing an expected data type tag and a sample value when available so authors do not guess field names.

## Forgiving ports, typed wiring, and smart-drop

Small brittle ports ruin drag-to-connect workflows.

- **Flow-aligned port placement.** Put inputs on the left (or top for vertical graphs) and outputs on the right (or bottom), matching one consistent layout direction across the graph.
- **Padded, zoom-invariant hit targets.** Keep the visible port dot modest and crisp (for example 8–12px), but wrap it in an invisible **screen-space** interactive hit zone of at least ~24×24px on pointer devices (aligned with modern pointer-target guidance; ~40–44px on touch screens) that scales inversely with zoom so zoomed-out graphs never shrink ports into unclickable specks. Add a gentle magnetic snap radius while dragging toward a compatible port, and subtly enlarge or ring the port on hover/focus.
- **Live typed-connection validation.** While dragging a wire:
  - Visually emphasize compatible target ports (outline/ring + cursor/shape cue) and dim or mark incompatible ports (for example, crossed ring or reduced opacity—not green vs red alone).
  - Style the active wire to indicate compatibility status.
  - Enforce cardinality and cycle rules (for example, no connecting a Trigger's input, no self-loop unless explicit iteration is supported, clear input limits), and flag downstream schema drift explicitly whenever an upstream node changes its output fields rather than silently breaking wired references.
  - **Never fail silently.** If a user drops on an incompatible port, keep a brief inline feedback message explaining *why* (for example: *Cannot connect text output to numeric threshold input*).
- **Smart-drop on empty canvas.** Dropping an outgoing wire onto empty canvas space opens a compact, pre-filtered **Add node** menu positioned at the drop point, showing nodes that accept that port's data type; choosing one inserts and auto-wires the node in a single step. Pressing `Escape` cancels the drop cleanly.
- **Edge affordances.** On hover or keyboard focus over any edge, reveal a compact midpoint action chip with `+` (insert a node between source and target, rewiring both ends cleanly) and delete/unlink. Always draw smooth readable curves (Bézier or clean orthogonal routing) with generous clearance and explicit labels on conditional outputs.
- **One-click auto-layout.** Provide a toolbar action (`Clean up layout` / `Auto-layout`) backed by layered graph routing (e.g., top-down or left-right DAG layout) to rescue spaghetti graphs instantly, saving the pre-layout positions in the undo stack so a single undo restores manual arrangement.

### Worked example (unrelated domain): Greenhouse irrigation control

A commercial greenhouse monitors moisture zones:
- `Sensor Reading` (Trigger) -> `Normalize Zones` (Transform) -> `Moisture Low?` (Condition)
- `Yes` branch -> `Open Valve` (Action) + parallel `Record Cycle` (Action) -> `Send Shift Digest` (Action)
- `No` branch -> `Skip & Record` (Action) -> `Send Shift Digest` (Action)

Because two branches run and converge onto a summary action, a left-to-right 2D canvas with dot grid, labeled `Yes`/`No` Bézier paths, compact cards, zoom HUD, minimap, and right-side slide-over inspector matches the actual topology cleanly.

## Undo granularity and keyboard accessibility

Drag-only canvases exclude keyboard users and frustrate mouse users when one nudge pollutes history.

- **Logical-edit undo/redo.** Group an entire node drag, multi-node move, edge reconnection, or auto-layout run into **one** undoable history entry—never push an entry per mousemove pixel. Keep undo/redo controls visible in the toolbar alongside `Cmd/Ctrl+Z` and `Cmd/Ctrl+Shift+Z`.
- **Keyboard focus traversal.** Make nodes and edges focusable in logical reading order (`Tab` / `Shift+Tab`) with visible high-contrast focus outlines; auto-pan the viewport whenever focus lands on an off-screen node.
- **Arrow-key nudging.** Let keyboard users select a focused node (`Enter` / `Space`) and nudge it with arrow keys (`Shift+Arrow` for larger grid steps), recording one grouped undo step when movement stops.
- **Non-drag authoring and wiring.** Offer a keyboard route for every drag action: adding nodes via toolbar button or command shortcut (`Cmd/Ctrl+K` or `+ Add step`), connecting/disconnecting upstream and downstream links inside the slide-over inspector (dropdown/picker of valid target nodes), and deleting selected items with `Delete`/`Backspace` (guarding against accidentally deleting while typing inside an inspector text input!).
- **Screen-reader naming and live announcements.** Provide descriptive accessible labels for each node (title, category, status, connected neighbors), each edge (source -> target and branch label), and control buttons. Announce key state changes (node added, connection rejected with reason, auto-layout applied, undo performed, validation error jumped to) via a polite live region without spamming per-pixel coordinates.
- **Shortcut discipline.** Avoid overriding browser-critical shortcuts silently; show a concise keyboard shortcuts trigger inside the HUD or help popover.
- **Static-first HTML mockups.** When building a single-screen HTML/SVG canvas mockup, emit nodes, edges, HUD, minimap, and inspector directly in static markup so the full canvas renders reliably without depending on client-side script execution.
