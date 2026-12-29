### 1. Port Hit Targets, Drag-to-Connect & Blank-Canvas Drop

- **Flow-aligned ports & zoom-invariant hit targets**
  - Enforce one consistent graph direction (inputs on left/top, outputs on right/bottom).
  - Keep visible port dots compact (8–12 px), wrapped in an invisible **screen-space** hit zone of at least **24×24 px on pointer devices** and **40–44 px on touch**. Scale the hit zone inversely with canvas zoom so zoomed-out graphs never shrink ports into unclickable specks.
  - Enlarge/ring the port on hover or focus, and apply a gentle magnetic snap radius when dragging a wire near a compatible target port.
- **Live typed-connection validation**
  - As soon as a wire drag starts, evaluate every candidate port against: data-type compatibility, port cardinality limits (single-input vs. fan-in, exclusive vs. multi-output), no incoming connections on `Trigger` nodes, and no self-loops or cycles (unless an explicit iteration/loop construct is supported).
  - Visually distinguish compatible targets (emphasis ring + cursor/shape cue) from incompatible targets (dimmed state + crossed/blocked glyph)—never rely on color alone. Reflect compatibility status on the active drag wire itself.
  - **Never fail silently.** Dropping on an incompatible port cancels the new wire and shows a persistent inline rejection message explaining why (e.g., *"Cannot connect text output to numeric threshold input"*), plus announces the reason to assistive tech.
  - **Reconnecting existing edges:** Dragging a wired endpoint detaches it for retargeting; cancelling (`Escape` or invalid drop) restores the original edge untouched with zero history entries.
- **Smart-drop on blank canvas**
  - Releasing an outgoing wire on empty canvas opens a compact, pre-filtered **Add node** menu at the drop coordinate (clamped inside the unoccluded viewport), listing only nodes compatible with that port's data type and focusing the menu search input immediately.
  - Selecting a node places it at the drop point (snapped to the grid if enabled), auto-wires the pending edge, logs creation + connection as **one** undo entry, and opens the slide-over inspector.
  - Pressing `Escape` or clicking outside cancels the drop and discards the preview wire without polluting undo history.
- **Downstream schema drift**
  - If an upstream node removes, renames, or retypes an output field, preserve wired edges and explicitly flag affected downstream nodes/references in diagnostics instead of silently deleting wires or clearing mappings.

---

### 2. Edge Insertion, Deletion & Graph Cleanup

- **Routing, labels & midpoint controls**
  - Route edges as smooth curves (Bézier) or clean orthogonal paths with clearance around node cards. Label every conditional/branch output explicitly (`True`/`False`, switch case name, `On error`/`Fallback`) directly beside the source handle and/or edge.
  - Hovering or focusing an edge reveals a compact midpoint action chip with **`+` (Insert node)** and **Delete/Unlink**.
- **Edge insertion (`+`)**
  - Activating `+` opens the Add-node menu filtered to nodes compatible with the upstream output and downstream input (or flagging if insertion introduces a type mismatch).
  - Choosing a node splices it atomically (`A → B` becomes `A → New → B`), recording **one** undo entry. Cancel leaves `A → B` unchanged.
- **Deletion behavior**
  - **Delete edge:** Removes only the link with no confirmation dialog, leaving both nodes intact and immediately re-running validation (e.g., flagging newly unsatisfied required inputs or unreachable nodes).
  - **Delete node:** Removes the node and all incident edges cleanly as **one** undo entry, flagging any orphaned downstream references in diagnostics. Do not silently guess auto-reconnections across branching nodes.
- **One-click auto-layout**
  - Provide a `Clean up layout` / `Auto-layout` action backed by a layered DAG layout aligned to the graph's flow direction (separating parallel branches, minimizing crossings, preserving label clearance).
  - Save all pre-layout node positions in a **single** undo entry so one undo restores manual arrangement completely. Never rearrange unrelated nodes automatically outside explicit auto-layout (or minimal overlap relief when inserting a node onto an edge).
- **Explicit failure paths**
  - For side-effectful action nodes that support failure recovery, expose `On error` / `Fallback` as a first-class labeled outgoing branch port rather than burying failure routing in hidden settings.

---

### 3. Canvas Pan/Zoom Navigation, Fit-to-Screen & Minimap Visibility

- **Spatial grounding & grid snapping**
  - Render a quiet dot or fine-line background grid that moves with the canvas to provide optical flow during panning. Support optional grid snapping (16 px or 20 px starting step) during node drag/drop.
- **Pan gestures & cursor feedback**
  - Support two-finger trackpad scroll/pan, `Space`+drag, and middle-mouse drag. Switch cursor feedback between grab and grabbing while panning so users can always tell canvas pan apart from node drag.
- **Pointer-centered, bounded zoom**
  - Wheel/pinch zoom scales around the cursor's world point so the element under the pointer stays anchored.
  - Clamp zoom to a fixed range (e.g., 15%–250% or 10%–400% based on graph density) so users cannot zoom to microscopic specs or empty single pixels.
- **Persistent view-controls HUD**
  - Anchor a corner HUD (e.g., bottom-left, clear of the right inspector and bottom console) containing: Zoom out (`-`), Zoom in (`+`), current zoom readout (clicking resets to `100%`), `Fit to screen` (`Cmd/Ctrl+0` or `Shift+1`; optional `Shift+2` for Fit Selection), and an optional read-only/lock toggle for inspecting live workflows.
- **Fit-to-Screen framing rule**
  - Frame the graph's bounding box inside the **unoccluded canvas region**—explicitly subtracting the open right-side slide-over inspector (~380–460 px on desktop), corner HUD, and bottom diagnostics bar/drawer, plus breathing margin—and clamp to the zoom bounds. Never leave framed nodes tucked behind chrome, and do not unexpectedly reset the camera just because a user opens or closes a panel.
- **Minimap show/hide & interaction rules**
  - **Auto-show** in a free corner once the graph bounding box extends past the unoccluded viewport **or** exceeds ~7–10 nodes with branching.
  - **Auto-hide** (or collapse) whenever the full graph fits comfortably inside the viewport. Keep a manual collapse/toggle button available outside the map.
  - **Interactions:** Clicking the minimap recenters the viewport there; dragging the viewport rectangle pans continuously. Mirror semantic node states (selected, error) via border/shape cues—not tiny color flecks alone.
  - Mark the decorative minimap graphic layer `aria-hidden="true"`.

---

### 4. Undo/Redo Granularity, Dry-Run vs. Live Mode & Validation Diagnostics

- **Undo/redo granularity**
  - Group each logical edit into **one** history entry on completion: an entire node drag, multi-node move, arrow-key nudge sequence (commit when movement stops), edge reconnection, smart-drop add+wire, midpoint edge splice, node delete + incident edges, or full auto-layout run. Never record entries per `mousemove` pixel.
  - Do not push view-only actions (pan, zoom, inspector open/close, minimap toggle, mode switches) or cancelled gestures (`Escape`, rejected drops) onto the undo stack.
  - Keep visible toolbar Undo/Redo controls synced with `Cmd/Ctrl+Z` and `Cmd/Ctrl+Shift+Z` (`Ctrl+Y` where conventional). Let native text undo run inside focused inspector inputs without colliding with canvas graph history.

| Mode | Purpose & side effects | Required visible cues | Edit semantics |
| --- | --- | --- | --- |
| **Design (Draft)** | Default authoring view; no runs execute | Quiet saved vs. unsaved draft state beside title | Edits update the draft and enter undo/redo history |
| **Test (Dry-run)** | Runs against sample/sandbox payload; zero live external side effects | Persistent `Dry-run · Sample payload` strip; per-node icon + text status (`Passed`, `Skipped`, `Needs input`, `Error`) + inspectable sample input/output payloads | Label placeholder/sample data clearly; never show fabricated production counts |
| **Live (Active)** | Executes real traffic | Explicit `Live` / `Paused` text label + icon and reversible toggle (never a bare dot) | Explicitly state whether edits modify a separate draft version or apply immediately to active runs |

- **Proactive validation & pressable primary actions**
  - **Inline marking:** Flag broken/incomplete nodes directly on the card face (icon + short text badge like `Missing field` plus border style change) and show inline field errors inside the slide-over inspector.
  - **Persistent error-count trigger:** Anchor a compact bottom bar/badge showing exact counts (e.g., `1 error · 2 warnings`), settling into a calm neutral state (`All checks passed`) when zero issues remain.
  - **Diagnostics drawer & jump-to-node:** Each issue row names the exact node and problem (e.g., *Open Valve — Missing threshold value*). Activating a row (`Click` or `Enter`) pans/centers the unoccluded canvas to that node, selects it, opens the non-blocking right-side inspector (leaving upstream context visible), and focuses the offending field.
  - **Keep `Activate` / `Publish` / `Save` pressable:** Never silently disable primary actions for validation errors (lock only while a request is in flight). Pressing with unresolved issues opens the diagnostics drawer and focuses the first blocking issue instead of firing a fleeting toast.

---

### 5. Keyboard & Screen-Reader Accessibility (Non-Drag Parity)

- **Logical focus traversal & auto-pan**
  - Make nodes and edges focusable via `Tab` / `Shift+Tab` in logical execution/reading order (upstream-to-downstream, branch-by-branch) with unmistakable high-contrast focus outlines. Auto-pan the viewport whenever focus lands on an off-screen node or edge so it sits inside the unoccluded region.
- **Selection, inspection & keyboard nudging**
  - `Enter` / `Space` on a focused node selects it and opens/focuses the right-side inspector. `Escape` dismisses active menus or cancels pending drags before returning focus cleanly to the invoking node/control.
  - Selected nodes nudge with `Arrow` keys (1 grid step) and `Shift+Arrow` (larger step), batching a continuous nudge burst into **one** undo entry when movement stops.
- **Non-drag authoring & wiring parity**
  - **Add node:** Provide a toolbar `+ Add step` button and command shortcut (`Cmd/Ctrl+K`) inserting near the selected node or viewport center.
  - **Connect, reconnect & disconnect:** Expose upstream/downstream connection pickers inside the slide-over inspector filtered to valid, cycle-safe, type-compatible nodes (displaying plain rejection reasons for disabled/incompatible options).
  - **Edge actions:** Ensure edge midpoint `+` insert and Delete controls are reachable via `Tab` when the edge is focused.
  - **Safe delete:** `Delete` / `Backspace` deletes selected nodes or edges, **strictly suppressed** whenever focus is inside a text input, textarea, select, or editable title inside the inspector.
- **Accessible naming & polite live announcements**
  - Give every **node** an accessible name/description covering title, category, status, and connected neighbors. Give every **edge** an accessible label with source node, target node, and branch label (e.g., *"Connection from Moisture Low?, branch Yes, to Open Valve"*). Label all HUD and toolbar icon buttons explicitly.
  - Use a polite ARIA live region to announce discrete outcomes: node added/deleted, wire connected, wire rejected (with reason), node inserted on edge, auto-layout applied, undo/redo executed, mode switched, and diagnostic jumped to. Never announce per-pixel coordinates during drag or pan.
- **Shortcuts & non-color redundancy**
  - Avoid silently overriding browser-critical shortcuts; include a concise keyboard-shortcuts reference trigger inside the HUD or toolbar.
  - Pair every semantic color cue (node category, port compatibility, branch path, `Live`/`Test`/`Error`/`Selected` state) with text, icon, shape, or border style so the graph reads cleanly without color alone.
