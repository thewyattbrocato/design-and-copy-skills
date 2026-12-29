# Workflow Builder Interaction Spec (Behavior Rules)

**Shared invariants:** All graph edges are stored canonically as `source (output) → target (input)` regardless of drag direction. Pressing `Esc` during any in-progress gesture (wire drag, node drag, resize, marquee, picker, keyboard connect) cancels the gesture, restores prior state, and pushes nothing to the undo stack. Compound mutations commit as a single atomic transaction.

---

## 1. Port Hit Targets, Drag-to-Connect Validation & Blank-Canvas Drop

### Hit targets & magnetic snapping
- **Target size:** Minimum `24 × 24` screen-px interactive hit zone per port, compensated for zoom so shrinking the canvas never shrinks the usable target below `20` screen px. On dense nodes where adjacent hit zones would overlap, clamp each zone at the midpoint between neighbors.
- **Magnetic snap:** While actively dragging a wire, expand the effective snap zone on *valid* complementary ports to a `32` screen-px radius. Snap to the nearest valid port (tie-break: Euclidean distance, then top-to-bottom port order). Incompatible ports do not magnetize.
- **Input precedence:** Port > edge > node body > marquee/pan. Acquire pointer capture on `pointerdown` so fast drags leaving the canvas keep tracking.
- **Click vs. drag:** Pointer movement `≤ 4 px` before release counts as a click (enters keyboard/menu connect flow on a port); `> 4 px` starts a wire drag.
- **Auto-pan:** Dragging a wire within `40 px` of a viewport edge smoothly pans the canvas proportional to proximity and stops immediately on release or `Esc`.

### Drag-to-connect validation
Evaluate continuously on drag start and pointer move (not only on drop). On drag start, highlight valid target ports, dim incompatible ones, and keep rejection reasons available via hover/focus tooltip and live status.

- **Hard rejections (block connection, snap back with zero mutation):**
  1. Same port direction (`output → output` or `input → input`).
  2. Self-loop (`sourceNodeId === targetNodeId`, unless the node type explicitly allows recursion).
  3. Exact duplicate (`same sourcePortId → targetPortId`).
  4. Cycle creation (if graph is a DAG: reject when `source` is reachable from `target`; exempt edges explicitly scoped to a loop construct).
  5. Incompatible data type with no supported implicit coercion.
- **Single-input fan-in rule:** Dropping onto an already-occupied single-input port is allowed as **Replace** (unless it is the exact duplicate edge). Preview the existing wire as dimmed/marked for removal; detach old and attach new atomically on drop. Multi-input ports append.
- **Rewiring an existing edge:** Dragging a connected wire off its target keeps the original edge reserved/dimmed until drop:
  - Drop on another valid port → rewire atomically (one undo entry).
  - Drop on incompatible port → reject and restore original edge.
  - Drop on blank canvas → **delete** the edge (one undo entry).
  - `Esc` → cancel and restore original edge.

### Dropping a wire on blank canvas
- **Ignore out-of-bounds drops:** Releasing outside the canvas viewport (sidebar, toolbar, window chrome) cancels silently without opening any UI.
- **Quick-Add Node Picker:** Releasing on blank canvas opens a searchable node picker anchored at the drop point (clamped inside viewport bounds), pre-filtered to nodes offering a compatible complementary port for the dragged end (reverse-dragging from an input lists compatible outputs).
  - Auto-focus search; `ArrowUp`/`ArrowDown` navigate; `Enter` inserts the node with its first compatible port aligned near the drop point, connects the wire, closes the picker, and commits **one atomic undo entry**.
  - Dismissing (`Esc` or outside click) cancels cleanly with zero mutation and returns focus to the source port.
  - If no compatible node types exist, display an empty state (`"No compatible nodes"`) with an option to browse all nodes or cancel.

---

## 2. Edge Insertion, Deletion & Graph Cleanup

### Insertion & splitting
- **Normal insert:** Commits `createEdge` (plus any replaced single-input edge removal) atomically.
- **Insert node on edge (split):** Dragging a node from the palette or canvas over an existing edge highlights the edge as a split target *only* if the node has at least one compatible input and one compatible output. Dropping atomically executes `delete(A→B) + create(A→N) + create(N→B)` as one undo entry. If types are incompatible, do not highlight and place `N` unattached without altering `A→B`.
- **Rewiring:** Updating an edge's endpoint preserves edge metadata/ID where possible and runs inside one transaction.

### Deletion
- **Deliberate triggers only:** Never delete an edge on a bare single click. Require explicit selection + `Delete`/`Backspace`, edge context menu, or the focused/hovered edge's explicit delete control.
- **Multi-select:** Deleting a mixed selection of nodes and edges executes in a single transaction.

### Graph cleanup & orphan handling
- **Node deletion cascade:** Removing a node deletes all incident incoming and outgoing edges in the same transaction—never leave dangling edge references.
- **No silent auto-bridging:** Plain `Delete` never guesses reconnection across removed nodes. Offer an explicit **"Delete & Reconnect"** action (`Shift+Delete` or context menu) *only* when the node has exactly one incoming edge and one type-compatible outgoing edge.
- **Disconnected/orphan nodes:** Do **not** auto-delete parked WIP nodes. Flag them as non-blocking warnings (`"Unreachable from trigger"`) and exclude them from live runs (dry-run still allows explicit run-from-node).
- **Schema/port changes on existing nodes:** Never silently vanish wires when a node's config changes port types or availability. Keep invalid/incompatible edges visible in an error state with a quick-fix (`"Disconnect"` / `"Remap"`). Only remove structurally dangling references (missing node/port IDs) during import/paste normalization, reporting the count in a toast.
- **Copy/paste & duplicate:** Copy only edges whose *both* endpoints are inside the copied node set; remap node IDs and edge endpoints deterministically; never auto-wire clones to external unselected nodes.
- **Post-mutation invariant check:** Assert unique IDs, valid endpoint references, and DAG acyclicity (where enforced) after every mutation so corrupted states cannot persist.

---

## 3. Canvas Pan/Zoom, Fit-to-Screen & Minimap Visibility

### Pan & Zoom
- **Controls (default, trackpad-first):** Two-finger scroll / plain wheel pans; `Ctrl`/`Cmd`+wheel or pinch zooms; `Space`+drag or middle-drag pans; left-drag on blank canvas marquee-selects. (Offer an optional user preference to swap plain mouse wheel to zoom.)
- **Zoom anchor:** Wheel/pinch zooms anchored at the cursor; toolbar buttons and keyboard shortcuts (`Cmd/Ctrl + +/-`) zoom around the viewport center.
- **Bounds & reset:** Clamp zoom to `20%–200%` (step ~15% relative increments for button/key zoom; continuous for pinch). `Cmd/Ctrl + 0` resets to `100%` centered on selection (or viewport/graph centroid).
- **Semantic zoom (detail thresholds):** Below `50%`, hide inline field previews and secondary port labels (keep header, title, status badge). Below `30%`, render simplified node silhouettes + edge routing only.
- **Scroll containment:** Capture wheel events only when the pointer is over the canvas and the canvas/window context allows editing so surrounding panels still scroll normally.
- **Persistence:** Persist viewport pan/zoom per workflow per session. Never reset viewport on save, undo/redo, or config edits.

### Fit-to-Screen
- **Shortcuts:** `Shift+1` fits the entire graph; `Shift+2` fits the current selection.
- **Bounds math:** Compute bounding box of target nodes plus curved edge extents, add padding (`~10%` or minimum `48 px` per side), and **subtract open docked overlays** (inspector, diagnostics/logs drawer, visible minimap) so no node ends up hidden behind chrome.
- **Caps & edge cases:**
  - **Max zoom cap:** Never zoom above `100%` on Fit-to-Screen (center tiny 1–2 node graphs instead of magnifying them).
  - **Empty graph:** Reset to `100%` centered at origin.
  - **Oversized graph:** Clamp at the `20%` min-zoom floor, anchor view on entry/trigger nodes (or top-left if none), and notify (`"Fitted at minimum zoom — showing entry nodes"`).
- **Timing:** Animate transitions (~200–300 ms) only on explicit user trigger; snap immediately when `prefers-reduced-motion` is set; cancel animation on the first user pan/zoom input.
- **Auto-fit:** Run Fit-to-Screen only on first load of a workflow with no saved viewport and at least one node. Never auto-refit while adding, dragging, or deleting nodes.

### Minimap show/hide rules
- **Auto-visibility defaults (manual override persisted per user, toggle hotkey `M`):**
  - **Show** when the workflow bounding box overflows the viewport at current zoom (apply hysteresis so panning near the edge does not flicker) **or** node count `≥ 10`, *provided* viewport size meets minimum clearance (`≥ 900 px` wide and `≥ 500 px` tall).
  - **Hide** on empty/small graphs (`< 4` nodes fully inside viewport), on narrow/short viewports where it would occlude work, or when explicitly toggled off by the user.
  - **Precedence:** Manual hide overrides auto-show until re-enabled; manual show overrides small-graph auto-hide (still yield/collapse temporarily when a competing modal, picker, or drawer overlaps that corner).
- **Behavior:** Clicking/dragging inside the minimap pans the main canvas 1:1 with live preview (zero undo entries). Show viewport frame, node blocks, and error/warning dots only (no text labels). Remove from keyboard tab order while hidden.

---

## 4. Undo/Redo Granularity, Dry-Run vs. Live Mode & Validation Diagnostics

### Undo/Redo granularity
- **In scope (graph document mutations):** Node add/delete/duplicate, config edits, edge add/delete/rewire/replace, committed position/resize changes, paste, group/ungroup, Quick-Add-from-wire.
- **Out of scope:** Pan/zoom, Fit-to-Screen, selection changes, panel/minimap toggles, hover states, execution logs/traces, and dry-run test payloads (text inputs keep native field undo).
- **Coalescing rules:**
  - Continuous gestures (node drag, multi-node drag, resize, auto-layout): push **one entry** on gesture commit (`pointerup`); push nothing if net delta is zero.
  - Inspector text/form inputs: coalesce keystrokes on pause debounce (`~500 ms`) or blur/`Enter`—never one entry per character.
  - Compound operations (wire-drop Quick-Add, edge split, delete cascade, paste, single-input replace): **one atomic entry**.
- **Stack behavior:** Linear history (`100`-step cap); a new mutation after undo clears the redo stack. Isolated per workflow document; saving does not clear the stack.
- **Shortcuts & focus:** `Cmd/Ctrl+Z` undo, `Cmd/Ctrl+Shift+Z` (plus `Ctrl+Y` on Windows/Linux) redo. Defer to native browser undo whenever focus is inside a text input; disable while a drag gesture is active.
- **Selection & camera:** Preserve surviving selected IDs (drop deleted ones). **Never hijack the camera** on undo/redo; if the affected items are completely offscreen, show a brief toast with a `"Locate"` action.

### Dry-Run / Test Mode vs. Live Mode
| Aspect | Dry-Run / Test Mode | Live Mode |
| --- | --- | --- |
| **Graph version** | Current draft (including unsaved edits) | Last published, immutable valid version only |
| **Triggers** | Manual trigger, run-from-node, step-through, pinned/mock payloads | Live webhooks, schedules, and event triggers |
| **External side effects** | Mocked/skipped by default with preview output; explicit per-run opt-in required to hit real systems (with confirmation) | Executes real side effects |
| **Mid-run edits** | Safe to edit; outputs from modified/downstream nodes are marked **stale** (`"Re-run to refresh"`) | Edits fork into Draft; in-flight Live runs remain isolated to the published snapshot |
| **Caching** | Reuses cached upstream outputs unless invalidated | None (executes fresh per trigger) |

- **Switching rules:** Viewing the Live revision is always allowed (read-only); editing from Live view either prompts to switch to Draft or transitions directly into Draft without mutating the published revision. Publishing from Draft requires zero blocking errors. Canceling a running execution halts downstream scheduling without altering graph state.
- **Status overlays:** Distinct per-node execution states (`idle`, `running`, `succeeded`, `skipped/mocked`, `failed`) scoped strictly to the active mode so test badges never impersonate live health.

### Validation diagnostics
- **Severity tiers:**
  - **Error (blocks Publish / Live run):** Missing required config, disconnected required input, type-mismatched/broken edge, illegal cycle, duplicate/invalid trigger, missing credential reference.
  - **Warning (non-blocking):** Unreachable/orphan node, unused output, implicit type coercion, stale dry-run output, unmocked external write in Test mode.
  - **Info (advisory):** Optional branch unused, performance/deprecation hints.
- **Timing:** Run incremental validation debounced (`~200 ms`) during authoring—never interrupt active drags or shift canvas layout. Keep untouched newly dropped nodes in a soft `"incomplete"` state until interaction or publish attempt. Run full validation synchronously on Publish / Live run.
- **Surface & navigation:** Synchronize three views: inline badge on affected node/port/edge, severity counter in the toolbar, and collapsible Diagnostics panel grouped by severity. Clicking a diagnostic selects the target, pans/zooms smoothly to reveal it (respecting max zoom cap), and focuses the offending field without stealing focus while the user is typing.
- **Quick-fixes & publish gate:** Attach deterministic one-click fixes where possible (`"Disconnect invalid edge"`, `"Select credential"`). Block publish on any error, opening the Diagnostics panel at the first error; warnings show a summary confirmation allowing override.

---

## 5. Keyboard & Screen-Reader Accessibility (No Mouse / No Drag)

### Core requirement & region model
Every authoring operation—create, select, connect, rewire, insert-on-edge, move, delete, pan, zoom, inspect, undo/redo, test—must be completable without a pointer or drag gesture.
- **`F6` region cycle:** Toolbar → Canvas → Inspector → Diagnostics/Logs → Canvas.
- **Roving `tabindex` on canvas:** Expose a single `Tab` stop for the canvas so users do not tab through hundreds of nodes to reach the toolbar or inspector. Entering restores focus to the last-focused node (or entry/first node).

### Navigation, selection & manipulation keys
- **Canvas root focused** (after pressing `Esc` from a node): `Arrow` keys pan the viewport.
- **Node focused:**
  - `ArrowRight` / `ArrowLeft`: traverse outgoing / incoming connected edges (cycle sibling branches in top-to-bottom visual order).
  - `ArrowUp` / `ArrowDown`: move to sibling branch, or nearest spatial node when unconnected.
  - `Shift+Arrow`: extend multi-selection along traversal direction.
  - `Alt/Option+Arrow`: **move/nudge** selected node(s) (`Shift+Alt/Option+Arrow` for large grid step).
  - `Space`: toggle selection on focused item (`Cmd/Ctrl+A` selects all).
  - `Tab` / `Shift+Tab`: drill into the focused node's internal focusables (header → input ports → configure action → output ports → node menu). `Esc` steps back up one level (`port → node → canvas`).
  - `Enter`: open/focus the Inspector panel for the selected node.
- **Canvas actions:** `A` or `Cmd/Ctrl+K` opens the searchable Add-Node palette (inserts near viewport center or downstream of selection, then focuses the new node). `?` opens the shortcut reference sheet. `Cmd/Ctrl + +/-` zooms, `Cmd/Ctrl + 0` resets to `100%`, `Shift+1` fits graph, `Shift+2` fits selection.

### Non-drag Connect, Rewire & Split
- **Pending Connection Mode:** Focus any port and press `Enter` / `Space` (or choose `"Connect…"` from the node menu). This announces source node, port name, direction, and compatible target count, and offers two completion paths:
  1. A searchable **Connect-to dialog/combobox** listing all valid existing ports *plus* `"Add new compatible node…"` (keyboard equivalent of blank-canvas wire drop).
  2. Canvas traversal mode where `Tab`/`Arrow` hops strictly among valid target ports and `Enter` commits.
  - `Esc` cancels and restores focus to the source port with zero mutation.
- **Keyboard edge actions:** Focusing an edge and pressing `Enter` opens an action menu: `"Insert node here…"`, `"Rewire source…"`, `"Rewire target…"`, `"Delete edge"`.

### Screen-reader semantics, announcements & focus safety
- **Semantic exposure:** Expose the canvas as a labeled `region` (e.g., `"Workflow canvas, N nodes, M connections"`). Keep raw decorative wire graphics hidden from tab order and screen readers (`aria-hidden`); expose nodes and connections through semantic accessible elements/lists instead of raw coordinates.
- **Accessible labels:**
  - Node: `"<Label>, <Type>, <Status/Error count>, <X> inputs, <Y> outputs, from <upstream list>, to <downstream list>."`
  - Edge: `"Connection from <Source node> <Source port> to <Target node> <Target port>, <valid | warning | error reason>."`
- **Live-region announcements:**
  - `polite`: node added/deleted/nudged, edge created/deleted, Pending Connection Mode entered/canceled, Fit/zoom updates, undo/redo action summary, dry-run status transitions. Throttle continuous updates (announce nudges once after ~300 ms settle, never per frame).
  - `assertive`: rejected connection reasons (`"Cannot connect: would create a cycle"`), publish-blocking errors, live run failures.
- **Deterministic focus recovery:** Deleting node(s)/edge(s) moves focus to the nearest surviving neighbor (upstream → downstream → nearest spatial node → empty-canvas prompt `"Canvas empty. Press A to add a node"`). Never drop focus to `<body>`. Popovers/pickers trap focus while open and restore focus to the triggering element on close/`Esc`.
- **Non-color & motion guarantees:** Pair every state (valid, invalid, selected, warning, running, mocked) with non-color cues (icon/shape, line dash pattern, text label). Keep focus indicators perceivable at all zoom levels. Honor `prefers-reduced-motion` across Fit-to-Screen, auto-pan, and animated edge indicators.
