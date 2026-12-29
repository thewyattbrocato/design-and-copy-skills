# Multi-Branch Workflow Canvas — Interaction Spec

> Scope: observable interaction rules, state transitions, and acceptance invariants. Visual styling tokens are intentionally out of scope. Default numeric thresholds (marked *~*) are recommended starting values for tuning during QA.

---

## 1. Port Targeting, Live Type Validation & Loose-Wire Drop

### Zoom-Invariant Port Hit Targets
- **Screen-space hit area:** Hit geometry is computed in screen pixels (`~24×24 px` mouse, `~44×44 px` touch) and divided by current zoom in world space so usability stays constant from min to max zoom. Rendered glyph size may shrink at low zoom; the hit area must not.
- **Overlap resolution:** When hit areas overlap at low zoom, resolve to the port with the smallest Euclidean screen-space distance to the pointer. During an active drag, prefer ports of the opposite direction (output → input, or input → output).
- **Click vs. drag:** Moving `< ~5 screen px` before release is a **click** (selects port or toggles click-to-connect mode; see §5). Moving `≥ ~5 screen px` starts a **wire drag**.
- **Magnetic snap:** During a wire drag, once the pointer enters a *compatible* port’s snap radius (`~28–32 screen px`), lock the live wire endpoint to that port’s center rather than following cursor jitter.

### Real-Time Type Validation While Dragging
- Evaluate continuously from drag start against **four checks** before drop:
  1. **Directionality:** Only output ↔ input pairs are valid; dragging input → output normalizes edge direction automatically.
  2. **Type compatibility:** Exact match, safe coercion/transform, or mismatch.
  3. **Cardinality:** Unoccupied single-input vs. occupied single-input (will replace) vs. multi-input (will append).
  4. **Graph invariants:** Reject self-loops, duplicate identical edges, and cycles (if the workflow engine requires a DAG).
- **Three-state port feedback (set immediately on drag start):**
  - **Compatible:** Emphasized affordance + magnetic snap.
  - **Compatible with side effect (coercion / replace):** Distinct secondary affordance + snap + brief inline label (e.g., `"Converts Number → String"` or `"Replaces existing wire"`).
  - **Incompatible:** De-emphasized, **non-magnetic** (cannot snap or connect). Hovering shows a constant screen-size tooltip stating the exact reason (e.g., `"Expected Array, got String"` or `"Would create a cycle"`).
- **Invalid drop:** Releasing on an incompatible port rejects the connection, leaves existing wires intact, adds **no** undo entry, and briefly surfaces the rejection reason.

### Dropping a Loose Wire onto Empty Canvas
- **Quick-add menu:** Releasing on empty canvas does **not** silently discard the wire. Keep the ghost wire tethered to the drop point and open a searchable node-picker anchored to the drop coordinates (clamped inside the unobstructed safe viewport; see §3).
- **Pre-filtering & focus:** Auto-focus the search box. List only nodes exposing at least one compatible port for the dragged endpoint by default, with a toggle to reveal incompatible nodes disabled with reason.
- **Commit:** Choosing a node places it at the drop point (compatible port aligned toward the source), creates the connecting edge, selects the node, and commits **node + edge** as **one undo step** (§4).
- **Cancel:** Pressing `Esc`, clicking outside, or closing the menu cancels cleanly—removes the ghost wire, leaves the graph untouched, records **no** undo entry, and restores focus to the originating port.
- **Edge auto-pan:** Dragging a wire into the outer viewport margin pans smoothly so wires can reach off-screen nodes or empty canvas.

---

## 2. Mid-Edge Editing, Branch Labeling & Layout Cleanup

### Mid-Edge Insertion
- **Hit corridor & trigger:** Edges maintain a zoom-invariant hit corridor (`~14 screen px`). Hovering, selecting, or focusing an edge displays a `+` insert button at the midpoint—or at the midpoint of the **visible segment** when the true midpoint is scrolled off-screen.
- **Picker filter:** Clicking `+` opens the quick-add picker filtered to nodes that have **both** a compatible input for the upstream source and a compatible output for the downstream target.
- **Atomic split:** Selecting a node replaces `A → B` with `A → N` and `N → B` in **one undo step**:
  - Preserve any upstream branch condition, label, and priority on `A → N`.
  - If `N` is a multi-branch node, connect its primary/default branch to `B` and leave secondary branches explicitly labeled and unconnected (surfacing warnings if required).
  - Nudge downstream nodes only if needed to prevent overlap; do not trigger a full graph re-layout.
- **Drag-to-splice:** Dragging a single-in/single-out compatible node onto an edge corridor highlights the edge and previews the split; releasing performs the same atomic split. Incompatible splices show an inline rejection reason and leave the edge intact.

### Mid-Edge Deletion
- **Edge delete:** Selecting an edge and pressing `Delete`/`Backspace` (or clicking its remove action) deletes only that edge, preserves both endpoint nodes, and immediately runs validation (§4).
- **Node delete:** Standard delete removes the node and all incident edges (one undo step). An explicit **Delete & bridge** action (context menu / optional `Shift+Delete`) reconnects upstream `A → B` **only** when one unambiguous compatible port pair exists; otherwise it skips bridging and explains why.

### Explicit Branch Labeling
- **Always visible:** Every outgoing edge from a branching node (`If/Else`, `Switch`, `Router`, `Try/Catch`, `Fallback`) displays a **persistent** branch label near its source end or curve apex—never hover-only.
- **Semantic clarity:** Pair text with an icon/shape marker (never color alone)—e.g., `True`, `False`, `Case: VIP`, `Default`, `On Error`. Show evaluation order (`1`, `2`, `Default`) when branches are evaluated sequentially.
- **Single source of truth:** Labels stay 1:1 synced with the source node’s branch configuration. Inline edits (double-click or `Enter` on a focused label) and edits in the inspector update each other immediately.
- **Readability & collision avoidance:** At low zoom, keep labels at a legible minimum screen scale (truncating with full text on hover/focus). Offset colliding labels along their curve rather than overlapping each other or covering any port hit target.

### One-Click Graph Layout Cleanup
- **Deterministic arrangement:** Toolbar action (and command palette entry) arranges nodes along the primary flow direction (e.g., L→R), orders branch siblings by evaluation priority (`True`/case 1 above `False`/`Default`), aligns trunks, minimizes edge crossings, and enforces uniform gutters sized to clear branch labels.
- **Scope:** With 0 or all nodes selected, tidy the full graph. With `≥ 2` selected nodes, offer or execute scoped tidy-up on the selection only, without scrambling unselected regions; state the scope in the control label/tooltip.
- **Non-destructive invariants:** Never run layout automatically on normal edits/drops. Preserve locked/pinned nodes, group/container membership, edges, branch labels, and node configuration.
- **Undo & viewport safety:** Commit the entire transform as **one undo step**. Animate positions (snap instantly if reduced motion is preferred). If the laid-out graph moves outside view, smoothly re-fit using the safe viewport (§3).

---

## 3. Panning, Bounded Zoom, Fit-to-Screen & Minimap

### Canvas Panning
- **Inputs:** `Space` + drag, middle-mouse drag, hand-tool primary drag, two-finger scroll/wheel pan, and empty-canvas touch drag. (Primary drag on empty canvas with the Select tool creates a marquee box.)
- **Input conflict guards:**
  - Never start a pan when pointer-down hits a node, port, edge control, or inline editor.
  - Typing `Space` inside any text field inserts a space instead of activating pan mode.
  - Wheel events inside scrollable drawers, menus, or editors scroll those containers, not the canvas.
  - Ignore canvas gestures while a modal owns focus.
- **Edge auto-pan:** Dragging a node, wire, or marquee into the outer viewport margin pans at speed proportional to depth inside the margin; stops immediately on release or `Esc`.
- **Anti-loss guardrail:** Clamp or offer an immediate **"Return to workflow"** pill if the graph bounding box leaves the viewport completely.

### Pointer-Centered Bounded Zoom
- **Anchoring:** Wheel zoom (`Ctrl`/`Cmd` + wheel) and trackpad pinch keep the **world point directly under the pointer** pinned at the exact same screen coordinate. Toolbar buttons and keyboard shortcuts (`+`/`-`) anchor to the **center of the unobstructed safe viewport**, not the full window center.
- **Bounds & step curve:** Clamp to explicit limits (e.g., `10%–400%`) using multiplicative/logarithmic steps so perceived speed is uniform across the range. Snap cleanly to `100%` via `Cmd/Ctrl+0` (or preset picker). Disable and announce zoom controls when at bounds.
- **Level of detail (LOD):** Below low-zoom thresholds, hide secondary previews/descriptions and retain node title, icon, diagnostic badge, and branch tags. Tooltips, menus, and port hit targets remain constant usable screen size.

### Fit-to-Screen (Drawer-Aware)
- **Safe viewport rectangle:** Compute dynamically as `window bounds − all open docked chrome` (top bar, left palette, right inspector/diagnostics drawer, bottom run console) minus uniform breathing padding (`~48 screen px`).
- **Framing bounds:** Include node bodies, port overhangs, edge curves, and branch labels so nothing is cropped behind a drawer. Support **Fit Selection** when nodes are selected.
- **Zoom caps:** Auto-fit caps at `100%` (do not blow up a tiny graph to `400%`). If a massive graph still overflows at `minZoom`, center on the entry node and show a brief overflow hint.
- **Drawer open/resize behavior:** Opening, closing, or resizing a drawer immediately recalculates the safe viewport rectangle. Do **not** yank the camera during passive exploration; **do** re-pan when jumping to a node or opening an inspector for a focused diagnostic so the target never lands behind the drawer.

### Minimap Visibility Rules
| Condition | Behavior |
|---|---|
| Graph fits fully inside safe viewport with margin | **Auto-hide** (reduces visual clutter) |
| Graph exceeds safe viewport (e.g., `≥ ~15%` clipped or large node count exceeding readable fit) | **Auto-show** |
| Narrow viewport where minimap would cover `> ~15–20%` of unobstructed canvas | **Auto-hide** to a compact toggle pill |
| User manually toggles minimap on/off | **Honor user override** (persist preference until toggled again) |
| Docked drawer opens over minimap’s corner | Reposition inside the safe viewport edge, or collapse to toggle pill if cramped |

- **Minimap interaction:** Draw the safe-viewport indicator matching open drawers (not the full window), mirror diagnostic/active-run node dots, allow click/drag on the viewport box to pan the main canvas, and expose a single toggle control rather than scattering Tab stops inside it.

---

## 4. Undo Grouping, Mode Separation & Jump-to-Node Diagnostics

### Logical Undo Grouping
- **Atomic intent transactions (included):**
  - Full node drag (pointer-down → pointer-up) or multi-node drag.
  - Quick-add from loose wire (node + connecting edge).
  - Mid-edge splice (remove old edge + add node + add 2 edges + branch metadata).
  - Multi-selection delete; paste/duplicate subgraph; one-click layout cleanup.
  - Property/label edits debounced on blur, `Enter`, or idle pause—not per keystroke.
- **Excluded from undo stack:** Pan, zoom, Fit-to-Screen, selection changes, drawer open/close/resize, hover states, cancelled drags (`Esc`), and rejected invalid drops.
- **Stability & feedback:** Undo/Redo preserves camera framing (unless the affected element is off-screen) and surfaces the action name (e.g., `"Undid Insert 'HTTP Request' on True branch"`).
- **Mode isolation:** The undo stack tracks **Design** mutations only; Dry-run/Live traces, mock outputs, and test input overrides never enter or corrupt the Design undo stack.

### Design vs. Dry-Run vs. Live Mode Separation
Modes are mutually exclusive and persistently indicated in the header and canvas frame using **text + icon + label** (never color alone).

| Aspect | Design | Dry-Run (Sandbox) | Live (Production) |
|---|---|---|---|
| **Topology & node config** | Fully editable | **Read-only** (lock edits) | **Read-only** |
| **Undo / Redo** | Active | Disabled for topology | Disabled |
| **Side effects** | None | Mocked/simulated; external nodes explicitly badged *"Simulated"* | Real published execution |
| **Version context** | Working draft | Snapshot of draft + ephemeral test payload | Published version badge (e.g., `v4 · Live`) + *"Draft has unpublished changes"* banner if diverged |
| **Visual overlays** | Static validation badges | Step-through trace, passed/skipped/failed nodes, active branch highlight | Run status, latency, active branch path, role-redacted error payloads |
| **Attempted edit** | Applies directly | Prompts *"Return to Design to edit"* | Prompts *"Switch to Design draft"* |

- **Transition rules:** Preserve camera position when switching modes on the same workflow. Never discard unsaved Design edits when entering Dry-run/Live. Publishing Design → Live requires an explicit confirmation gate displaying change summary and **blocks** while unresolved `Error`-severity diagnostics exist.

### Proactive Jump-to-Node Validation Diagnostics
- **Continuous checking:** Re-validate in Design mode after edits (debounced `~150–300 ms`) for unreachable/orphaned nodes, missing required fields, disconnected required inputs/unhandled errors, upstream-induced type mismatches, invalid expressions, disallowed cycles, and conflicting branch priorities.
- **Severities:** **Error** (blocks Publish; flags Dry-run scope), **Warning** (advisory), **Info** (hint).
- **Three synchronized surfaces:**
  1. Compact header status pill (e.g., `2 errors · 1 warning`) that opens the Diagnostics drawer.
  2. On-canvas badge on affected nodes/edges (icon + count, echoed as dots in the minimap).
  3. Severity-grouped list inside the Diagnostics drawer showing node name, plain-language reason, and `"Go to issue"` action.
- **Jump-to-node sequence (single coordinated action):**
  1. If the target is inside a collapsed group/sub-workflow, expand it.
  2. Open the target node’s inspector drawer and focus the offending field (or branch rule/edge).
  3. Recompute the safe viewport rectangle accounting for open Inspector + Diagnostics drawers.
  4. Pan smoothly (zooming slightly in only if illegible, never above `100%`) to center the target inside that unobstructed safe rect.
  5. Apply a temporary non-color highlight ring (respects reduced motion) and announce the node name + issue message to screen readers.
- **Fast traversal & clearing:** Support `F8` / `Shift+F8` to step Next/Previous issue. Fixing a problem clears its badge and updates counts immediately.

---

## 5. Keyboard & Screen-Reader Authoring Routes

> Parity rule: every drag/mouse operation (create, insert, connect, relabel, reconnect, reorder, move, delete, pan, zoom, layout, inspect, validate) has a first-class, non-drag route with no hidden focus traps.

### Focus & Navigation Model
- **Roving `tabindex`:** The canvas is a **single Tab stop** so users never have to Tab past dozens of ports to reach drawers or toolbars.
- **Two synchronized navigation modes:**
  1. **Spatial / Topological traversal (canvas):** Arrow keys follow directed links (`Right`/`Down` → downstream, `Left`/`Up` → upstream; at branch splits, cycle siblings explicitly with `[` / `]` or `Up`/`Down`, announcing branch label + target). Unreachable nodes remain reachable via jump-to-orphan or diagnostics cycling.
  2. **Companion Outline / List View:** Toggleable linear DOM view listing nodes, branches, connections, and diagnostics in structured order—guarantees 100% operability independent of zoom, coordinates, or graph cycles.
- **Layered `Esc` stack:** Dismisses exactly one layer per press (`inline editor → quick-add / connect picker → drawer → selection`), always returning focus to the originating element—never dropping focus to `document.body`.

### Non-Drag Editing & Connection Routes
- **Connect Mode:** Focus a node or port → press `C` (or action menu *"Connect from…"*) → searchable combobox lists compatible target ports **plus** *"Create & connect new node…"* (mirroring §1 loose-wire drop). Selecting creates the wire as one undo step and announces the result.
- **Mid-edge insertion:** Focus an edge (via traversal or Outline) → press `Enter` or `+` → opens the same bi-compatible node picker (§2).
- **Inspector form wiring:** Every node inspector provides explicit `Inputs` and `Outputs / Branches` sections with comboboxes/buttons to add, rewire, relabel, reorder priority, or remove connections using standard form controls.
- **Reposition & reorder without dragging:** `Alt/Option + Arrow` nudges selected node positions (coalesced into one undo step per burst); explicit *"Move branch up/down"* controls change evaluation order.
- **Command palette (`Cmd/Ctrl+K`):** Keyboard entry point to add nodes, connect `A → B`, splice on an edge, jump to any node/diagnostic, run layout cleanup, Fit-to-Screen, or switch modes.
- **Shortcut help (`?`):** Opens a dismissible reference sheet grouped by task and restores focus on close.

### Screen-Reader Semantics & Live Announcements
- **Accessible names (plain language, never raw IDs):**
  - **Node:** `"<Name>, <Type>, <Diagnostic summary>, <N> inputs, <M> outputs"`
  - **Edge / Branch:** `"Branch '<Label>' (priority <P>): from <Source>.<Port> to <Target>.<Port>"` (+ coercion/error state if present)
  - **Port:** `"<Input|Output> port '<Name>', type <Type>, <connected to X | unconnected>"`
- **Live regions (de-duplicated and throttled):**
  - **Polite:** discrete mutations (node added/deleted, wire created/rejected with reason, branch renamed, undo/redo label, layout finished, mode switched, diagnostic jumped-to, debounced zoom change).
  - **Assertive:** reserved strictly for blocking errors (e.g., Publish blocked by validation failures, unexpected save failure).
- **Non-color & motion parity:** Distinguish focus, hover, selection, validation severity, branch semantics, and type states via shape/text/outline—never color alone. Honor `prefers-reduced-motion` across all pan, zoom, layout, and jump-highlight transitions.
