# Node-Based Workflow Builder — Interaction Spec

> Behavior and edge-case rules only. Visual tokens, layout dimensions, and styling are left to the design system; every semantic cue below (compatibility, category, branch, status, error, mode) must pair color with shape, icon, border style, or text label so it stays legible in grayscale.

---

## 1. Port Hit Targets, Drag-to-Connect Validation, and Blank-Canvas Drops

### Port Placement & Hit Targets
- **Consistent flow direction:** Place input ports on the leading edge and output ports on the trailing edge matching one graph direction (left-to-right or top-to-bottom). Label every branch output directly beside its port (`True`/`False`, `High`/`Normal`/`Low`, `On error`).
- **Zoom-invariant hit targets:** Keep the visible port dot modest (`~8–12 px`), but wrap it in an invisible **screen-space** hit zone of at least `24×24 px` on pointer devices (`40–44 px` on touch) by scaling the target inversely with canvas zoom. Zooming out must never make ports unclickable.
- **Drag threshold & magnet:** Require a short pointer movement threshold before initiating a wire drag so plain clicks never spawn stray wires. Apply a gentle magnetic snap radius to the nearest compatible target port while dragging; visually ring or enlarge the snapped port.

### Live Drag-to-Connect Validation
- **Compatibility preview while dragging:** Highlight compatible targets (ring/outline + shape/cursor cue), dim or mark incompatible targets (crossed indicator/reduced prominence), and reflect valid vs. invalid status on the active preview wire.
- **Hard connection rules:**
  - Reject mismatched port data types.
  - Enforce directionality (output-to-input only; disallow connecting an input to an input or an output to an output).
  - Enforce cardinality (no incoming wires on Trigger nodes; respect max fan-in per input; block duplicate edges between the same two ports).
  - Disallow self-loops and cycles unless the node explicitly supports iteration.
- **Never fail silently:** Dropping a wire on an incompatible port reverts the wire with zero graph mutation and displays a brief inline rejection message stating the exact reason (e.g., *Cannot connect text output to numeric threshold input*).
- **Upstream schema drift:** If an upstream node changes its output fields after edges exist, keep the edges attached and surface explicit schema-drift warnings on affected downstream nodes/references rather than silently breaking or stripping connections.

### Dropping a Wire on Blank Canvas (Smart-Drop)
- Dropping an active wire onto empty canvas space opens a compact **Add node** menu anchored at the drop coordinates, pre-filtered to node types compatible with that port's direction and data type.
- Picking a node creates it at the drop point and wires it to the source port in **one** atomic undoable transaction.
- Pressing `Escape` or clicking outside dismisses the menu and cancels the wire with no graph change.

---

## 2. Edge Insertion, Deletion, and Graph Cleanup

### Edge Affordances & Midpoint Insertion
- Reveal a compact midpoint action chip on pointer hover or keyboard focus over any edge containing two actions: **`+` (Insert node)** and **Delete / Unlink**.
- Route curves cleanly (Bézier or orthogonal) with clearance around node cards and keep conditional branch labels anchored unambiguously to their outgoing path.
- Clicking **`+`** opens a node picker filtered to nodes compatible with both upstream output and downstream input types. Choosing a node atomically removes the original edge, places the new node between source and target, and creates both replacement edges as **one** undoable entry.

### Deletion, Reconnection, and Orphans
- **Unlink edge:** Deleting an edge removes only the edge—never connected nodes. Downstream nodes that now lack a required input remain on the canvas and immediately switch to an inline error/needs-input state.
- **Reconnecting an existing edge:** Dragging an edge endpoint onto a compatible port swaps the connection atomically. Dropping it onto an incompatible port reverts to the original connection and shows the rejection reason. Dropping an endpoint on empty canvas cancels or unlinks cleanly (pick one consistent rule—recommended: **revert to original** on invalid/accidental miss and use the explicit Delete action to unlink, or show a clear confirmation cue).
- **Deleting a node:** Removes the node and its attached edges in one undo step. Do **not** silently bridge upstream-to-downstream edges unless the user invokes an explicit *Delete and reconnect* action.
- **Orphaned/unreachable subgraphs:** Never auto-delete disconnected nodes. Flag unreachable nodes or dead-end branches as non-blocking warnings in diagnostics.

### One-Click Graph Cleanup (`Auto-layout`)
- Provide a toolbar **Clean up layout / Auto-layout** action backed by deterministic layered DAG routing aligned to the graph's flow direction.
- Preserve sibling/branch reading order, eliminate node overlaps, and push the entire pre-layout position snapshot as **one** undoable history entry so a single undo restores the manual arrangement.

---

## 3. Canvas Pan/Zoom, Fit-to-Screen, and Minimap Visibility

### Spatial Grounding & Navigation
- Render a subtle dot or fine line grid moving with the canvas for optical flow. Offer optional snap-to-grid during node drags (starting step: `16–20 px`).
- **Pan gestures:** Support trackpad two-finger scroll/pan, `Space`+drag, and middle-mouse drag. Switch cursor state (`idle` / `grab` / `grabbing`) so users always know whether they are panning the plane or dragging a node. Do not hijack scroll events originating inside the inspector drawer, popovers, or diagnostics console.
- **Pointer-centered, bounded zoom:** Zoom toward the cursor focal point so the node under the pointer stays anchored. Clamp zoom to a sensible range (starting default: `15%–250%` or `10%–400%` depending on max graph density). HUD `+`/`-` buttons zoom toward viewport center; clicking the zoom percentage readout resets to `100%`.

### Persistent View-Controls HUD & Fit-to-Screen
- Anchor a compact HUD in an unobstructed corner (typically bottom-left, clear of the right inspector and bottom console) with accessible controls for: zoom out (`-`), current zoom readout/reset (`100%`), zoom in (`+`), **Fit to screen** (`Cmd/Ctrl+0` or `Shift+1`; optional `Shift+2` for fit-selection), and an optional read-only lock toggle.
- **Unoccluded bounding box:** `Fit to screen` frames the graph (or selection) strictly inside the **visible unoccluded canvas region**—subtracting any open right-side inspector, corner HUD, and bottom diagnostics bar, plus breathing margin—so no node lands behind chrome. Clamp Fit zoom at `100%` for small 1–2 node flows so cards don't balloon.

### Minimap Visibility Rules
| Condition | Minimap state |
| --- | --- |
| Entire graph fits within the unoccluded viewport **and** ≤ ~7–10 nodes | **Auto-hidden** (or collapsed to a compact toggle chip) |
| Graph bounds extend past the viewport **or** > ~7–10 nodes with branching | **Shown** in a free corner; user may still collapse/expand manually |

- **Behavior:** Clicking the minimap recenters the viewport on that point; dragging the viewport rectangle pans live. Mirror node semantic states (selected/error borders) on minimap blocks. Mark decorative minimap SVG layers `aria-hidden="true"`, placing any toggle button outside the hidden subtree.

---

## 4. Undo/Redo Granularity, Dry-Run vs. Live Mode, and Validation Diagnostics

### Undo/Redo Granularity
- Record **logical edit transactions**, never per-pixel events:
  - **1 undo entry each:** complete node drag or multi-node move (commit on pointer-up), burst of keyboard arrow nudges (coalesce on idle/blur), edge create/delete/reconnect, smart-drop add+connect, midpoint splice, bulk delete, `Auto-layout` run.
  - **Inspector typing:** Keep standard focused text-input undo separate from graph history; commit property edits to graph history on logical blur/commit/debounced pause so undo never steps back one character at a time across canvas edits.
  - **Excluded from history:** pan, zoom, `Fit to screen`, selection changes, inspector/drawer open-close, mode switches, dry-run runs.
- Expose visible toolbar Undo/Redo buttons alongside `Cmd/Ctrl+Z` and `Cmd/Ctrl+Shift+Z` (plus `Ctrl+Y` on Windows/Linux).

### Mode Separation: Design, Test (Dry-Run), and Live
Separate modes unmistakably with text labels, icons, and surface cues:
- **Design (Draft):** Default authoring mode. Display quiet saved/unsaved draft status beside the workflow title.
- **Test (Dry-run):** Executes against sample/sandbox payloads with **zero external side effects**. Show a persistent label (`Dry-run · Sample payload`), per-node execution status using icon + text (`Passed`, `Skipped`, `Needs input`, `Error`), and inspectable sample input/output payloads so authors verify downstream variables safely. Clearly label any placeholder sample values.
- **Live (Active):** Show explicit `Live` / `Paused` status text (never a standalone colored dot). Pausing is reversible. Explicitly state edit semantics when a user modifies a live workflow: either edits go to a draft awaiting publish, or they apply immediately to new runs.

### Validation Diagnostics & Activation
- **Inline at the source:** Flag invalid/incomplete nodes directly on the card face (border style change + icon + short text such as `Missing field`) and show field-level guidance inside the right-side inspector.
- **Persistent diagnostics summary:** Keep a compact error/warning count trigger anchored at the bottom (`1 error · 2 warnings`), collapsing to a neutral calm state (`All checks passed`) when empty. Separate blocking **errors** from non-blocking **warnings** (e.g., unreachable node, schema drift).
- **Jump-to-node drawer:** Clicking or pressing `Enter` on a diagnostics row smoothly pans and centers the unoccluded canvas on the failing node/edge, selects it, opens the slide-over inspector, and moves focus straight to the offending field.
- **Never silently disable primary actions:** Keep `Save`, `Publish`, and `Activate` pressable (disabled only while a network request is in flight). Pressing `Activate` while blocking errors remain opens the diagnostics drawer and jumps to the first blocking issue—never rely on a fleeting toast alone.

---

## 5. Keyboard and Screen-Reader Accessibility (No-Drag Paths)

### Traversal, Focus, and Spatial Movement
- **Logical reading order:** Make nodes and edges focusable via `Tab` / `Shift+Tab` in topological reading order with high-contrast visible focus outlines distinct from selection and error rings. Auto-pan the unoccluded viewport whenever focus lands on an off-screen node or edge.
- **Nudging:** Pressing `Enter` or `Space` selects the focused node (and opens/updates the inspector). Arrow keys nudge selected node(s) by one grid step (`Shift+Arrow` for a larger step), coalesced into a single undo entry once movement stops. Provide `Auto-layout` so users never have to manually nudge to tidy a graph.
- **Layer-by-layer `Escape`:** Unwind one transient state per press (`wire drag / smart-drop menu` → `popover/picker` → `inspector/selection`) and restore focus predictably to the trigger element.

### Full Non-Drag Authoring & Wiring
Every drag gesture must have a direct keyboard equivalent:
- **Add node:** Toolbar `+ Add step` button or command shortcut (`Cmd/Ctrl+K`).
- **Connect / disconnect / reconnect:** Inside the right-side slide-over inspector, provide keyboard-operable pickers listing valid, type-compatible upstream and downstream targets (explaining why incompatible options cannot be linked).
- **Insert / unlink on edge:** Focusing an edge reveals its midpoint `+` insert and Delete actions to keyboard navigation.
- **Delete:** `Delete` / `Backspace` removes the selected node(s) or edge(s) — **strictly suppressed** while focus is inside any text input, textarea, select, or editable control inside the inspector, search bar, or dialogs.

### Screen-Reader Semantics, Announcements & Shortcut Hygiene
- **Accessible names:**
  - Nodes announce: title, category, status (`configured`, `needs input`, `error`), and connected upstream/downstream neighbors with branch labels.
  - Edges announce: source node + branch/port label → target node + input port label.
  - Every HUD, toolbar, and inspector icon button exposes a descriptive accessible name.
  - Mark decorative canvas grid and minimap graphics `aria-hidden="true"`.
- **Polite live-region announcements:** Announce discrete state changes via `aria-live="polite"`—node added, edge connected, connection rejected *with reason*, edge deleted, `Auto-layout` applied, undo/redo executed, mode switched, dry-run completed, jumped to diagnostic error. **Never** spam per-pixel coordinates during drags or continuous nudges.
- **Shortcut discipline:** Do not silently override critical browser/OS shortcuts. Expose a concise keyboard-shortcuts reference trigger in the HUD or help menu.

---

### Quick QA Checklist (Before Ship)
- Can a user create a branching workflow, wire it, insert a mid-edge node, fix a validation error, run a dry-run, and undo an `Auto-layout` using **only the keyboard**?
- Does clicking a port at `25%` zoom still reliably initiate a wire (`≥ 24×24 px` screen-space hit target)?
- Does `Fit to screen` leave every node unobstructed when both the right inspector and bottom diagnostics drawer are open?
- Are all node categories, port compatibility cues, branch labels, errors, and Live/Test/Design modes distinguishable in grayscale?
