# Multi-Branch Workflow Canvas — Interaction Spec

> **Cross-cutting rule:** Every semantic state (port compatibility, node status, branch label, execution mode, error, minimap block, focus) MUST combine color with text, icon, shape, or border-style cues so the canvas stays readable in grayscale and for color-blind users.

---

## 1. Ports, Live Validation & Loose-Wire Smart-Drop

### Zoom-invariant port hit targets
- Place input ports on the entry side of the graph's flow direction (left for left-to-right) and output ports on the exit side (right). Do not mix directions within one canvas.
- Keep visible port dots modest (~8–12 px), wrapped in an invisible **screen-space** hit zone that scales inversely with zoom: minimum **24×24 px** on pointer devices and **40–44 px** on touch. Zooming out never shrinks a port below that target.
- Hovering or focusing a port enlarges or rings it clearly. While dragging a wire, apply magnetic snapping only to **compatible** target ports; incompatible ports never pull the wire.

### Real-time type validation while dragging
- On drag start, immediately evaluate every target port against three rules:
  1. **Type compatibility** (output schema matches input schema).
  2. **Cardinality** (port input limit not exceeded; `Trigger` nodes reject all incoming edges).
  3. **Topology** (reject self-loops and cycles unless the node explicitly supports iteration).
- Visually highlight compatible targets (distinct ring/outline + active cursor cue) and mark incompatible targets as blocked (dimmed + crossed/blocked symbol—not green vs. red alone). Mirror compatibility state on the in-flight wire (e.g., solid vs. dashed/blocked cue).
- **No silent rejections:** Releasing on an incompatible port leaves the graph unchanged, logs zero undo entries, and shows a brief inline rejection message explaining *why* (e.g., `"Cannot connect text output to numeric threshold input"`).
- **Schema drift:** If an upstream node later alters or removes fields referenced downstream, keep the existing edge intact and flag the downstream node/field explicitly rather than silently disconnecting or clearing the binding.

### Dropping a loose wire onto empty canvas
- Releasing an outgoing wire on empty canvas opens a compact, pre-filtered **Add node** menu anchored at the drop point (clamped inside the unoccluded viewport so it never clips under drawers or edges).
- List only node types accepting the source port's data type (show an explicit empty state if none match).
- Selecting an item inserts the node at the drop coordinates and wires the edge atomically as **one** undo step, then selects the new node and opens its inspector.
- Pressing `Escape` or clicking outside closes the menu and discards the loose wire cleanly with zero graph mutations and zero undo entries.

---

## 2. Mid-Edge Actions, Branch Labeling & Layout Cleanup

### Mid-edge insertion and deletion
- Draw smooth Bézier or orthogonal paths with generous clearance around cards so edges remain selectable and unobscured.
- Hovering or focusing any edge reveals a compact midpoint action chip containing **`+` (Insert node)** and **Delete/Unlink**.
- Activating `+` opens a pre-filtered node picker compatible with both upstream output and downstream input. Choosing a node inserts it at the midpoint and atomically rewires `source → new node → target` (preserving any branch association on the incoming edge) as **one** undo step.
- Deleting an edge removes only the connection, leaves both nodes intact, and triggers immediate validation re-evaluation on the affected nodes.

### Explicit branch labeling
- Render a persistent, concise text label beside every outgoing handle (and/or along the edge) on branching nodes—e.g., `True` / `False`, `High` / `Normal` / `Low`, or user-defined router case names.
- For side-effectful action nodes that support explicit error routing, expose an optional `On error` / `Fallback` output port labeled with text + icon rather than burying failure routing solely in global settings.
- Branch labels stay visible at normal zoom and remain distinguishable without edge color.

### One-click graph layout cleanup
- Provide a persistent toolbar button (`Clean up layout` / `Auto-layout`) backed by deterministic layered DAG routing aligned to the canvas flow direction.
- Optionally snap manual node drags to a subtle background grid (~16–20 px step).
- Snapshot all pre-layout positions into **one** undo entry so a single undo restores the prior manual arrangement.
- Handle edge cases gracefully: place disconnected subgraphs in predictable separate rows/lanes without overlapping or hiding nodes; if nodes end up outside the viewport after cleanup, re-frame using `Fit to screen`.

---

## 3. Panning, Bounded Zoom, Fit-to-Screen & Minimap

### Panning and spatial grounding
- Render a subtle dot or fine-line grid behind nodes that pans and scales with the canvas for optical-flow feedback.
- Support three pan gestures: two-finger trackpad scroll/pan, `Space` + primary drag, and middle-mouse drag. Show `grab` while panning is armed and `grabbing` during an active drag so plane pans never feel like node drags.
- Suppress `Space`-to-pan whenever focus is inside an editable input, textarea, or inspector control.

### Pointer-centered bounded zoom
- Wheel and pinch zoom pivot around the pointer coordinates so the canvas point beneath the cursor remains stationary.
- Clamp zoom to explicit bounds (starting default: **15%–250%**, or **10%–400%** for dense graphs). Reaching either bound halts scaling without drifting the focal point.
- Anchor a compact view-controls HUD in a free corner (bottom-left by default, clear of the right inspector and bottom diagnostics bar) exposing:
  - Accessible `Zoom out` (`-`) and `Zoom in` (`+`) buttons (zoom around viewport center)
  - Current zoom readout button (e.g., `100%`) that resets zoom to `100%`
  - `Fit to screen` button (`Cmd/Ctrl+0` or `Shift+1`; optional `Shift+2` for fit selection)
  - Optional read-only/lock toggle for reviewing Live graphs

### Fit-to-Screen accounting for open drawers
- Calculate the bounding box of all nodes and visible branch labels, then frame it with breathing margin inside the **unoccluded canvas region**—explicitly subtracting the footprints of:
  - An open right-side slide-over inspector (~380–460 px desktop default)
  - Any expanded bottom diagnostics or dry-run console
  - The corner view-controls HUD
- Respect zoom bounds and cap maximum auto-fit zoom (e.g., do not inflate a 1–2 node graph past `100%`).
- Opening or resizing a drawer does not hijack the user's current pan/zoom; invoking `Fit to screen` again immediately adapts to the new unoccluded area.

### Minimap show/hide rules
- **Auto-show** an interactive minimap in a free corner when either (a) the graph bounding box exceeds the unoccluded viewport, or (b) the graph exceeds roughly **7–10 nodes with branching**.
- **Auto-hide** (or collapse to a quiet toggle) whenever the entire graph fits comfortably on screen. Provide a manual collapse/expand toggle so users can override visibility anytime.
- Interactions: click anywhere on the minimap to recenter the viewport; drag the viewport rectangle to pan continuously.
- Reflect key node states (selected, error) via border/shape cues in addition to fill tone. Exclude decorative minimap internals from assistive tech traversal, exposing only the external show/hide control.

---

## 4. Undo Grouping, Mode Separation & Proactive Diagnostics

### Logical undo/redo grouping
- Expose visible toolbar `Undo` / `Redo` buttons bound to `Cmd/Ctrl+Z` and `Cmd/Ctrl+Shift+Z` (`Ctrl+Y` on Windows/Linux).
- Commit **exactly one** undo history entry per discrete user action:
  - One complete pointer node drag or multi-node move (pointer-down to release—never per move event)
  - One keyboard nudge burst (commits when movement pauses or focus leaves)
  - One edge connection, reconnection, deletion, smart-drop create+wire, or mid-edge insert+rewire
  - One `Clean up layout` run
- Cancelled gestures (`Escape`, invalid port drop, dismissed smart-drop menu) leave the history stack untouched.

### Design vs. Dry-run vs. Live separation
- Separate three states unmistakably with persistent mode text, icons, and distinct header/strip cues (never a lone colored dot):
  - **Design (Draft):** Default authoring mode. Show quiet draft status (`Saved draft` / `Unsaved changes`) beside the title. Edit node settings in a right-side slide-over inspector that leaves upstream graph context visible (no blocking centered modals); list clickable upstream output chips showing field name, data type, and sample value when known.
  - **Dry-run (Test):** Executes against a sample/sandbox payload with zero external side effects. Display a persistent `Dry-run · Sample payload` strip, annotate traversed nodes with icon + text badges (`Passed`, `Skipped`, `Needs input`, `Failed`), and show sample input/output values per step. Clearly label sample payloads so they are never mistaken for live execution counts.
  - **Live (Active):** Show explicit `Live` / `Paused` status text and a reversible pause control. Clearly indicate whether edits apply to a draft copy or take effect immediately on active executions—never let authors silently mutate production runs.

### Proactive jump-to-node diagnostics
- **Inline at the source:** Flag invalid/incomplete nodes on the card face with a distinct border style plus an icon + text badge (e.g., `Missing field`, `Disconnected`, `Schema mismatch`), mirrored with inline field guidance inside the inspector.
- **Persistent error-count trigger:** Anchor a compact status badge or collapsed bottom bar showing exact counts (e.g., `2 errors · 1 warning`), calming to neutral (`All checks passed`) when clear.
- **Diagnostics drawer:** Expanding the bar lists every issue as an actionable row naming the exact node and problem (e.g., `Send Digest — Missing recipient`). Clicking or pressing `Enter` on a row smoothly pans/centers the node into the unoccluded viewport, selects it, opens the inspector, and focuses the offending field or connection picker.
- **Pressable primary actions:** Keep `Save`, `Publish`, and `Activate` pressable whenever no request is in flight—never silently disable them. Pressing `Activate` or `Publish` while blocking issues exist opens the diagnostics drawer and jumps focus to the first blocking issue.

---

## 5. Keyboard & Screen-Reader Authoring Routes

### Traversal, selection, nudging & safe deletion
- Make nodes, edges, and controls reachable in logical reading order (upstream-to-downstream, branch-by-branch) via `Tab` / `Shift+Tab` (or a roving tabindex inside the canvas so users can exit without stepping through every node). Show high-contrast focus outlines and auto-pan off-screen targets into the unoccluded viewport when focused.
- `Enter` / `Space` selects the focused node and opens its inspector (or activates edge controls). `Escape` unwinds one layer at a time: transient menu/picker → active drag/wire state → selection/inspector.
- Arrow keys nudge a selected node by a small increment; `Shift+Arrow` nudges by one full grid step. Group the nudge sequence into a single undo entry on settle.
- `Delete` / `Backspace` deletes the selected node(s) or edge, **strictly suppressed** whenever focus resides inside any inspector input, textarea, select, or editable field.

### Non-drag authoring equivalents
Every drag interaction has a first-class keyboard route:
- **Add node:** Persistent `+ Add step` toolbar button and command shortcut (`Cmd/Ctrl+K`, avoiding browser-reserved conflicts).
- **Wire / rewire / unlink:** Inside the slide-over inspector, provide accessible pickers for valid upstream inputs and downstream targets/branches (pre-filtered by type, with clear inline reasons when a target is unavailable), plus explicit `Remove connection` controls. Optionally allow keyboard-initiated wiring from a focused output port (`Enter` → choose compatible target → `Enter` to commit, `Escape` to cancel).
- **Mid-edge insert/delete:** Focusable edge chip exposes `+ Insert node` and `Delete` in tab order using the same keyboard-navigable picker.
- **Shortcut reference:** Include a discoverable keyboard-shortcuts help trigger in the HUD or toolbar; do not silently override browser-native shortcuts.

### Screen-reader naming & live announcements
- **Nodes:** Include title, category, status, and neighbor summary (e.g., `"Moisture Check, Condition, error: Missing threshold. Upstream: Normalize Zones. Downstream: Open Valve on True, Skip on False."`).
- **Edges:** Include source node/port, branch label, and target node (e.g., `"Edge from Moisture Check, True branch, to Open Valve"`).
- **Icon-only controls:** Assign explicit accessible names (`Zoom in`, `Zoom out`, `Reset zoom to 100%`, `Fit graph to screen`, `Insert node on edge`, `Delete edge`, `Clean up layout`, `Undo`, `Redo`).
- **Polite live region:** Announce discrete outcomes concisely—node added/deleted, connection created or rejected with exact reason, auto-layout applied, undo/redo action name, mode switch, and diagnostic jump target (`"Focused Send Digest: Missing recipient"`). Never spam per-pixel drag or pan coordinates.
