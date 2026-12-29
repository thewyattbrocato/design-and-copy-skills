### 1. Ports, Live Type Validation, and Empty-Canvas Drop

**Zoom-invariant hit targets**
- Align input ports consistently on the upstream edge and output ports on the downstream edge matching the graph's flow direction (left-to-right or top-down).
- Keep the visible port dot compact (8–12 px default), wrapped in an invisible **screen-space** hit zone of at least **24×24 px** for pointer input (**40–44 px** for touch). Scale the hit zone inversely with zoom so zoomed-out graphs never shrink ports into unclickable targets.
- Emphasize a hovered or focused port visually (ring/enlargement) and reveal its name and expected data type. While dragging a wire, apply magnetic snapping only toward compatible target ports inside the snap radius.

**Real-time validation while dragging**
- At drag start, mark every compatible target port with a distinct active indicator (ring/shape change, not color alone) and mark incompatible ports as unavailable (crossed indicator plus reduced prominence). Reflect compatibility directly on the in-flight wire.
- Enforce graph rules live: data-type match, port cardinality limits, no connecting into a `Trigger` input, and no self-loops or cycles unless the node explicitly supports iteration.
- **No silent rejections:** dropping on an incompatible port cancels the wire without mutating the graph, displays an inline reason (e.g., *"Cannot connect text output to numeric threshold input"*), and announces that reason to assistive tech.
- **Schema drift:** if an upstream node later changes or removes output fields already wired downstream, keep the connection intact and flag the affected port/edge and downstream node instead of silently unlinking.

**Dropping a loose wire onto empty canvas**
- Releasing an outgoing wire on empty canvas opens a compact, pre-filtered **Add node** menu anchored at the drop point (clamped inside the unoccluded viewport), listing only nodes accepting that port's type and focusing its search box immediately.
- Choosing a node places it at the drop coordinate and connects the wire as a single undoable step. Pressing `Escape` or dismissing outside cancels cleanly with no graph change.

---

### 2. Mid-Edge Actions, Branch Labeling, and Auto-Layout

**Mid-edge insertion and deletion**
- Hovering or keyboard-focusing an edge reveals a midpoint action chip containing `+` (insert) and delete/unlink controls. On touch/coarse pointers, tapping selects the edge and exposes the same chip.
- Activating `+` opens a compatible node picker filtered for the upstream output (flagging clearly if the inserted step breaks downstream type compatibility). Selecting a node inserts it on the edge and rewires both segments atomically in one undo step.
- Deleting/unlinking removes only the edge, preserves both endpoint nodes, clears dead selection state cleanly, and records one undo entry. Keep routed curves smooth (Bézier or orthogonal) with clearance around node cards.

**Explicit branch labeling**
- Every conditional, router/switch, and optional `On error` / `Fallback` output renders a persistent text label directly beside its port and along its outgoing path (e.g., `Yes` / `No`, `High` / `Normal` / `Low`, `On error`). Never identify branches by color alone.
- Branch labels propagate consistently to upstream variable groups in the slide-over inspector and to screen-reader edge descriptions.
- Removing a branch definition that still has connected downstream edges prompts before disconnecting or marks the orphaned connection explicitly as a validation error—never silently delete downstream nodes.

**One-click layout cleanup**
- A toolbar `Clean up layout` / `Auto-layout` action recomputes positions using a layered directed-graph layout matching the active flow direction, aligning parallel branches and minimizing crossings while preserving all connections, settings, labels, and selection state.
- Snapshot pre-layout positions into a single undo entry so one Undo restores manual arrangement. Optional grid snapping (16–20 px default step) governs subsequent manual drags.
- If the cleaned-up graph extends outside the viewport, pan/frame within the unoccluded area so nodes do not land behind open drawers.

---

### 3. Panning, Bounded Zoom, Fit-to-Screen, and Minimap

**Canvas panning**
- Support two-finger trackpad pan, `Space`+drag (allowed even over nodes so authors can pan without moving a card), and middle-mouse drag.
- Show distinct grab-ready vs actively-grabbing pointer feedback during pans so canvas panning is never confused with node dragging or wire drawing. Ending a `Space`+drag never triggers node selection or context menus. Scroll the subtle background grid in lockstep to reinforce spatial movement.

**Pointer-centered bounded zoom**
- Wheel and pinch zoom keep the canvas point directly under the pointer fixed in screen space so the targeted node stays anchored.
- Clamp zoom to a bounded range (default starting range: **15%–250%** or **10%–400%**, tuned to graph density) so users cannot lose the graph to microscopic dust or empty single-pixel space.
- Provide a persistent corner view-controls HUD (placed clear of the right inspector and bottom console, typically bottom-left) with: Zoom Out (`-`), Zoom In (`+`), current zoom percentage (activating resets to `100%`), `Fit to screen`, and an optional read-only lock toggle.

**Fit-to-Screen accounting for open drawers**
- Trigger via HUD control or shortcut (`Cmd/Ctrl+0` or `Shift+1`; optional `Shift+2` for fit selection).
- Calculate the bounding box of all nodes (or selected nodes) and fit it strictly inside the **unoccluded canvas region**—subtracting any open right-side slide-over inspector (default ~380–460 px desktop width), open bottom diagnostics drawer, and corner HUD chrome, plus breathing margin.
- Cap Fit-to-Screen at the maximum zoom bound (avoid blowing up a single node); for an empty graph, reset to `100%` centered on the default origin. Do not auto-reframe/yank the camera merely because a drawer opens during normal editing—only when Fit-to-Screen or a diagnostics jump explicitly runs.

**Minimap visibility**
- Show the interactive minimap in an unobstructed corner once the graph spans beyond one viewport or exceeds roughly **7–10 nodes with branching**.
- Hide or collapse the minimap automatically whenever the entire graph fits comfortably inside the unoccluded viewport (keep a manual toggle if reviewers want to show/hide it).
- Clicking the minimap recenters the viewport there; dragging its viewport box pans continuously. Represent semantic node states with matching borders/markers (not color flecks alone). Hide decorative minimap layers from assistive technology traversal, exposing only its toggle outside.

---

### 4. Undo Grouping, Mode Separation, and Diagnostics

**Logical undo/redo grouping**
- Commit **one** undoable history entry per logical action: an entire drag (pointer-down to pointer-up), multi-node move, arrow-key nudge burst (committed when movement ends), wire creation/reconnection, mid-edge insert, smart-drop insert+wire, auto-layout run, or delete. Never record per-frame pointer moves.
- Expose visible Undo and Redo controls alongside `Cmd/Ctrl+Z` and `Cmd/Ctrl+Shift+Z` (inactive only when the respective stack is empty). Undo/redo restores valid selection/focus and leaves validation state recalculated without adding undo entries.

**Design vs Dry-run vs Live mode separation**
- Separate the three modes clearly with text label, icon, and distinct surface state (never color alone):
  - **Design (Draft):** Default authoring surface; full graph editing and undo/redo enabled, with quiet saved/unsaved draft status beside the workflow title.
  - **Test (Dry-run):** Runs against sample/sandbox payloads without real external side effects. Displays an unmistakable `Dry-run · Sample payload` label, per-step status (`Passed`, `Skipped`, `Needs input` / error with icon + text), and sample input/output values. Never silently mutate a live snapshot or run snapshot while inspecting results.
  - **Live (Active):** Shows explicit `Live` vs `Paused` text label and reversible toggle (never a bare glowing dot). If edits are permitted while active, state explicitly whether changes write to a draft version or apply immediately; otherwise keep live inspection read-only while allowing pan, zoom, inspector reads, and diagnostics navigation.

**Proactive jump-to-node validation diagnostics**
- **Inline node flags:** Mark broken or incomplete nodes directly on the card face with a persistent badge (icon + short text, e.g., `Missing field`) plus border style change, paired with inline field errors inside the slide-over inspector.
- **Persistent error-count trigger:** Keep a compact badge or collapsed bottom bar showing exact counts (e.g., `1 error · 2 warnings`), calming to a neutral `All checks passed` / collapsed state at zero errors.
- **Diagnostics drawer with jump-to-node:** Opening the drawer lists actionable rows identifying the node/edge and specific defect (e.g., *Node title — Missing required input*). Selecting a row or pressing `Enter` pans and centers the unoccluded viewport on that node, selects it, opens the slide-over inspector, and moves focus straight to the offending field.
- **Keep primary actions pressable:** Never silently disable `Save`, `Publish`, or `Activate` because of validation errors (disable only while a request is in flight). Pressing it with blocking errors opens the diagnostics drawer and jumps focus to the first blocking issue rather than displaying a fleeting toast.

---

### 5. Keyboard and Screen-Reader Authoring Routes

**Non-drag authoring parity**
- **Traversal:** `Tab` / `Shift+Tab` moves through nodes and edges in logical reading order with high-contrast visible focus rings; focusing an off-screen node auto-pans it into the unoccluded viewport.
- **Adding steps:** Toolbar `+ Add step` button and command shortcut (`Cmd/Ctrl+K` or equivalent) insert a node and optionally attach it to the currently selected node/edge without mouse dragging.
- **Wiring & unlinking:** Inside the selected node's slide-over inspector, provide upstream and downstream connection pickers listing valid compatible targets (with explicit reasons for blocked targets or unavailable ports) plus disconnect controls. Focusing an edge allows deleting/unlinking via `Delete` / `Backspace` or its midpoint controls.
- **Selecting & nudging:** `Enter` / `Space` selects a focused node and opens its inspector. Arrow keys nudge selected nodes (`Shift+Arrow` for larger grid steps), grouping each movement sequence into one undo entry.
- **Delete safety guard:** `Delete` / `Backspace` removes selected nodes or edges **only** when focus is on the graph—never while typing in an inspector input, search box, or inline title field.

**Screen-reader semantics and live announcements**
- Give each node a descriptive accessible name combining title, category, status, and connected neighbor summary; give each edge an accessible name specifying source, target, and branch label.
- Label every HUD button, port picker, mode control, and diagnostics row explicitly.
- Emit polite live-region announcements for discrete outcomes: node added/deleted, wire connected, wire rejected with reason, auto-layout applied, undo/redo executed, mode switched, and diagnostics jump completed. Suppress per-pixel drag/nudge coordinate announcements.
- Keep decorative layers (grid pattern, minimap internal SVG graphics) hidden from screen readers.

**Shortcut discoverability and non-color parity**
- Do not silently override browser-critical or text-editing shortcuts. Expose a concise keyboard-shortcuts help trigger inside the HUD or toolbar.
- Verify every semantic state—node category, status, selection/focus, port compatibility, branch label, mode, and error—pairs color with text, icon, shape, or border style so authoring works reliably in grayscale and for color-blind users.
