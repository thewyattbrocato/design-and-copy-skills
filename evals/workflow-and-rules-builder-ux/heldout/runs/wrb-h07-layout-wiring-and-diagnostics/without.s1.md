# Node-Based Workflow Builder — Interaction Spec (Behavior Rules)

Scope: deterministic behavioral rules, state transitions, and edge-case invariants for engineering implementation. Visual styling and CSS are intentionally excluded.

---

## Global Precedence & Transaction Rules

- **Pointer hit priority (highest → lowest):** Port hit target → Edge midpoint action → Edge path → Node inline control (input/button/dropdown) → Node drag body → Canvas marquee/pan.
- **Inline control isolation:** Pointer, wheel (while scrollable), `Backspace`/`Delete`, `Cmd/Ctrl+Z`, and single-key shortcuts originating inside editable controls/inputs never bubble to canvas handlers.
- **Atomic transactions:** Compound graph mutations commit as a single history entry and validate synchronously before commit. Aborted interactions (`Escape`, window blur, invalid drop) leave state untouched and push **0** undo entries.

---

## 1. Port Hit Targets, Drag-to-Connect Validation & Blank-Canvas Drop

### Hit Targets & Disambiguation
- **Minimum hit area:** Every port exposes an interactive target of at least `24×24` screen px regardless of zoom level. When adjacent ports would overlap, partition the boundary along their midpoint perpendicular so targets never overlap.
- **Click vs. drag threshold:** Pointer-down on a port followed by release within `≤ 4 px` enters **click-to-connect mode** (persists until target click, blank-canvas click, or `Escape`). Movement `> 4 px` starts **drag-to-connect mode**.
- **Bidirectional initiation:** Connections may start from either an output port (forward) or an input port (backward). Polarity locks for the duration of the interaction; target matching only considers opposite-polarity ports.
- **Occupied single-cardinality input behavior:**
  - *Dragging out of* an occupied single-cardinality input detaches and rewires the **existing** edge (other end stays anchored).
  - *Dragging out of* an output port always starts a **new** edge.
  - *Dropping a new wire onto* an occupied single-cardinality input **atomically replaces** the existing edge on commit (never delete the old edge during hover; canceling restores it intact).
- **Magnetic snap:** While dragging a wire, snap to the nearest *valid* opposite-polarity port within `~28–36` screen px (tie-break by port index order). Never snap to an invalid port. If hovering over a collapsed node or node body with exactly one compatible open port, snap to that port; if multiple exist, require explicit port targeting or open a port picker on drop.

### Validation Rules (Pre-filtered on Start, Enforced on Commit)
Evaluate in order and return a reason code + user-facing message:
1. **Self-loop:** Same node ID → **blocked** (unless node explicitly declares self-loops allowed).
2. **Same polarity:** Output→output or input→input → **blocked**.
3. **Duplicate edge:** Identical `(sourceNodeId, sourcePortId, targetNodeId, targetPortId)` already exists → **blocked** (no-op on drop).
4. **Cycle check (DAG):** Cache the dragged port's reachable ancestor/descendant node set **once on drag start** so hover validation is `O(1)`. Connecting a target that can already reach the source → **blocked** (`"Would create a cycle"`).
5. **Cardinality:** Output at max fan-out or locked/fixed input → **blocked**. Single-cardinality occupied input → **allowed (replace mode)**, flagged visually during hover.
6. **Type / schema compatibility:** Exact match or generic/wildcard → **allowed**; registered implicit adapter/coercion or nullable→non-null → **allowed with warning**; incompatible → **blocked** with explicit type message (e.g., `"Type mismatch: string → number"`).

- **Live feedback rule:** Classify all ports immediately on drag start (valid / replace / coercion-warning / invalid). Keep invalid targets un-snappable and surface the rejection reason on hover; never wait until drop to reject.

### Dropping a Wire on Blank Canvas
- **New wire dropped inside canvas bounds:** Do **not** discard it. Anchor the pending wire endpoint at the drop point and open a **quick-add node picker** (clamped within the viewport, search input auto-focused), pre-filtered to nodes exposing at least one compatible opposite-polarity port.
  - Provide a secondary toggle/fallback to search all nodes and an explicit empty state explaining the constraint (e.g., `"No nodes accept Image[]"`) with a reset-filter action.
  - **On node selection:** Atomically (1) insert the node with its matched port aligned near the drop point (nudged to avoid exact overlap), (2) connect to the primary/first compatible port, (3) select the new node, and (4) push **1 undo entry**.
  - **On cancel** (`Escape`, outside click): close picker, discard pending wire, return focus to originating port, push **0 undo entries**.
- **Existing detached edge endpoint dropped on blank canvas:** Disconnects/deletes that edge immediately as **1 undo entry** (unplug semantics). Pressing `Escape` before release snaps the edge back untouched.
- **Edge exit / window blur:** Dragging within `32–48 px` of a viewport edge auto-pans. Releasing outside the canvas window or losing focus cancels cleanly without opening the quick-add picker.

---

## 2. Edge Insertion, Deletion & Graph Cleanup

### Selection & Hit Testing
- **Edge hit area:** Invisible hit corridor of `12–16` screen px around the curve regardless of rendered stroke width.
- **Selection semantics:** Click selects one item; `Shift`/`Cmd`/`Ctrl`+click toggles multi-select (nodes and edges may coexist). Primary-button marquee drag on blank canvas selects nodes touched/enclosed and selects edges only when **both** endpoint nodes are selected.
- **Copy/duplicate scope:** Copy includes only edges whose **both** endpoints are inside the copied set. Paste generates fresh IDs, remaps internal edges, offsets coordinates to avoid exact overlap, and focuses the pasted selection.

### Insertion & Rewiring
- **Insert-on-edge (splice):** Dragging a standalone/unconnected node (from palette or canvas) onto an existing edge marks it as a splice target **only if** it has at least one compatible input for the upstream source and one compatible output for the downstream target, without introducing a cycle or violating cardinality. Dropping atomically replaces `(A → B)` with `(A → N)` and `(N → B)` as **1 undo entry** without triggering global re-layout.
- **Midpoint `+` action:** Clicking the action on a hovered/selected edge opens the quick-add picker filtered to **pass-through compatible** nodes (accepts upstream type AND emits type compatible with downstream input).
- **Rewire preserves metadata:** Dragging an existing edge's endpoint onto a new compatible target updates the edge in place (preserving edge annotations/ID where applicable) as **1 undo entry**.

### Deletion & Graph Cleanup Invariants
- **`Delete` / `Backspace` (when canvas-focused):**
  - *Selected edge:* Removes edge only; endpoints remain intact. Downstream bindings referencing removed upstream outputs become **unresolved diagnostics** (never silently cleared from node config).
  - *Selected node:* Cascade-deletes all incident incoming and outgoing edges inside the **same single undo entry**.
  - *Optional splice/bridge delete:* Provide an explicit command (`Shift+Delete` or context menu `"Delete and reconnect"`) only for compatible 1-in/1-out pass-through nodes. Never auto-bridge on plain `Delete`.
  - *Group/container:* Deleting a selected group deletes its children and incident edges atomically; `"Ungroup"` is a separate non-destructive action.
- **Structural invariants (enforced synchronously per mutation):**
  - **Zero dangling edges:** Any edge referencing a deleted node or removed dynamic port is removed in the same transaction; emit a non-blocking summary toast when dynamic-port removal drops edges (e.g., `"Removed 2 edges from deleted output 'fallback'"`).
  - **Dynamic port edit rules:** Renaming a port (stable `portId`) keeps edges attached. Changing a port's type keeps edges attached and flags type-mismatch diagnostics (never silently drop user wiring mid-edit). Removing a port detaches/deletes its edges atomically.
  - **Metadata purge:** Deleted nodes/edges clear selection membership, diagnostic cache entries, waypoints, and stale run-output references in the same transaction.
  - **Disconnected subgraphs:** Allowed in draft state; never auto-pruned. Flag unreachable/unconnected required nodes in diagnostics (§4).
  - **Focus recovery:** After deleting the focused item(s), move focus deterministically to an adjacent connected node, else the next node in traversal order, else the canvas root (never `document.body`).

---

## 3. Canvas Pan/Zoom, Fit-to-Screen & Minimap Visibility

### Pan, Zoom & Input Mapping
- **Scroll / wheel:** Wheel or two-finger trackpad scroll **pans** (`dx`, `dy`). `Ctrl`/`Cmd`+wheel and trackpad pinch **zoom centered on the cursor** (the world coordinate under the cursor remains stationary). Guard against browser zoom/back-forward overscroll only while events target the canvas.
- **Inner scroll precedence:** If the cursor is over a scrollable region inside a node that can scroll in the gesture direction, scroll that region instead of panning the canvas; avoid chaining immediately into canvas pan mid-gesture.
- **Drag panning:** Primary drag on blank canvas = **marquee select** (Hand tool switches primary drag to pan). `Space`+primary drag (outside text inputs) and middle-mouse drag always pan.
- **Zoom bounds & discrete steps:** Clamp zoom between `0.15×` and `2.5×` (configurable floor/ceiling). Toolbar/shortcut steps (`+`, `-`, `100%` reset) zoom multiplicatively (e.g., `×1.25` / `÷1.25`) around the **viewport center**.
- **Zoom-based interaction LOD:** Below `~0.4×` zoom, disable interactive inline node controls so clicking small nodes drags/selects them instead of accidentally mutating inputs.
- **Auto-pan:** During node drag, wire drag, or marquee selection, staying within `32–48 px` of a viewport edge smoothly pans in that direction; stops immediately on release, `Escape`, or blur.
- **Soft pan guard:** Allow panning freely around the graph, but keep a recovery affordance visible (`"Recenter / Fit to Screen"`) whenever `0` nodes intersect the viewport so users cannot get stranded in empty space.

### Fit-to-Screen & Frame Selection
- **Bounds:** Union bounding box of all *visible* nodes (including visible port overhangs and expanded labels; excluding collapsed children).
- **Safe-area padding:** Apply `40–64 px` viewport padding after subtracting open floating sidebars/drawers/HUD bars so nodes are never obscured behind panels.
- **Zoom cap:** Cap auto-fit zoom at **`1.0×` (`100%`)**. If the graph exceeds `minZoom`, clamp at `minZoom` and center on the selected/entry node or graph centroid.
- **Edge cases:**
  - *Empty canvas (0 nodes):* Reset to origin at `1.0×`.
  - *Frame selection (`Shift+2`):* Uses the same safe-area and `1.0×` cap for selected nodes; falls back to Fit All (`Shift+1`) if selection is empty.
  - *Initial load vs. user edits:* Auto-fit once on first open only when no valid persisted camera state exists (or persisted state puts 0 nodes on screen). Never hijack the camera after edits, undo/redo, panel resizes, or validation runs.
  - *Animation:* Briefly ease fit transitions (`200–300 ms`), skip animation when `prefers-reduced-motion` is enabled, and **cancel immediately** on any user pointer or wheel input.

### Minimap Show / Hide Rules
User manual toggle always overrides automatic visibility for the session (stored as a view preference, outside undo history).

| Condition | Default State |
| :--- | :--- |
| Canvas has 0–1 nodes | **Hidden** |
| Viewport width `< 768 px` or modal/picker covers canvas | **Hidden** |
| All nodes fit inside viewport (nothing clipped) | **Hidden** (unless pinned On) |
| `≥ 2` nodes **and** any node (or `> 10%` of graph bounds) is off-screen | **Shown** |

- **Anti-flicker hysteresis:** Use a wider hide margin than show trigger (or `400–600 ms` dwell before auto-hiding) so panning near the boundary does not toggle the minimap rapidly.
- **Minimap interaction:** Clicking or dragging inside the minimap jumps/pans the main viewport center 1:1 without affecting selection or undo history. Mirror error/run-status markers for off-screen nodes.

---

## 4. Undo/Redo Granularity, Dry-Run vs. Live Mode & Validation Diagnostics

### Undo / Redo Rules
- **Tracked (document state only):** Node/edge add, delete, splice, replace, rewire, group/ungroup, node move/resize, config/field edits, dynamic port changes, auto-layout, and diagnostic quick-fixes.
- **Excluded (ephemeral/view state):** Pan/zoom/fit, selection, hover/in-flight drags, minimap toggle, sidebar/filter state, search text, dry-run outputs/logs, and live telemetry.
- **Coalescing:**
  - *Node move/resize:* Snapshot pre-drag state on pointer-down; push **1 entry** on release only if net delta `≠ 0`.
  - *Field typing:* Coalesce sequential edits to the same node field within `500–800 ms` idle; flush immediately on blur, `Enter`, or focus move to another field.
  - *Compound actions:* Quick-add + connect, input replacement, splice-on-edge, cascade delete, paste/duplicate, auto-layout, and quick-fix each push **1 entry**.
- **Stack semantics:** New mutation truncates the redo branch. Cap stack at `100–200` entries (drop oldest). Action labels name the mutation (e.g., `"Undo: Delete HTTP Request"`). Do not hijack camera on undo/redo.
- **Input-local undo:** While focus is inside an inline text field, `Cmd/Ctrl+Z` performs native field undo; outside text inputs, it performs graph undo.

### Draft vs. Dry-Run (Test) vs. Live Mode
- **Draft (Authoring):** Mutable graph with undo/redo active. Changes affect the draft only—never alter live execution until explicitly published.
- **Dry-Run / Test (Sandboxed Execution):**
  - Freezes an **immutable graph snapshot at Run click** so in-flight execution never corrupts if the user edits the draft concurrently.
  - External side-effect nodes (writes, emails, webhooks, mutations) run **mocked/stubbed by default**; live side effects require an explicit per-run/per-node opt-in with warning confirmation.
  - Captures per-node status (`pending`, `running`, `succeeded`, `skipped`, `failed`, `timed-out`), duration, and redacted/truncated I/O payloads (never expose raw secrets in logs).
  - Editing the draft after a run marks modified nodes and all downstream nodes **`stale`** (`"Graph changed since last run"`). Enable `"Run from here"` only when upstream cached output exists and is not stale/schema-mismatched.
- **Live (Published Production):**
  - **Read-only** for topology and config. Any edit prompt switches to Draft or branches a draft copy—never silently hot-mutates a live version.
  - If draft diverges from live, display an explicit banner (e.g., `"Viewing Live v3 · Draft has unpublished changes"`).
- **Mode-switch behavior:** Switching Draft ↔ Test ↔ Live preserves camera pose and matching node selection, cancels any active drag, and pushes **0 undo entries**.

### Validation Diagnostics
| Severity | Dry-Run | Publish / Live | Examples |
| :--- | :--- | :--- | :--- |
| **Error** | Blocked for broken/unreachable target (upstream partial run allowed) | **Blocked** | Missing required field, cycle, dangling ref, post-edit type mismatch, duplicate trigger |
| **Warning** | Allowed | Allowed (optional confirm) | Disconnected node, implicit coercion, deprecated node, missing timeout/retry, stale output |
| **Info** | Allowed | Allowed | Optional branch unused, draft mock active, optimization hint |

- **Timing & anti-noise:** Structural/graph rules run synchronously per committed mutation. Schema/remote field checks debounce `300–500 ms` after typing pauses and never open modal interruptions. Defer `"missing required"` error severity on newly created untouched nodes until blur, run attempt, or publish attempt (show neutral `"Required"` hint meanwhile).
- **Surfacing & jump-to-issue:** Synchronize diagnostics at three levels: (1) inline field/port, (2) node summary badge (highest severity + rollup count on collapsed groups), (3) global filterable **Diagnostics Panel** (node, message, rule ID). Clicking a diagnostic expands collapsed containers if needed, minimally pans/frames the target (zooming only if illegible), selects it, and focuses the offending field/port.
- **Quick-fixes:** Deterministic repairs (e.g., `"Insert converter"`, `"Remove incompatible edge"`) execute atomically as **1 undo entry** and re-validate immediately.

---

## 5. Keyboard & Screen-Reader Accessibility (No-Drag Parity)

Every drag/pointer workflow MUST have a complete keyboard alternative (WCAG 2.2 AA 2.5.7).

### Focus Model & Traversal
- **Single tab stop:** The canvas container uses roving tabindex (`tabindex="0"`), not one tab stop per node/port.
- **Logical order:** Traverse in **topological order** (entry/trigger → downstream, tie-breaking top-to-bottom, left-to-right), with disconnected islands last—never DOM insertion order.
- **Two-tier navigation:**
  - *Graph level (node wrapper focused):* Arrow keys move between connected/neighbor nodes. `Enter` drills into the node's interior (`header → input ports → inline controls → output ports` via `Tab`/`Shift+Tab`); `Escape` returns focus to the node wrapper.
  - *Quick-jump:* `Cmd/Ctrl+K` searches and jumps focus directly to any node, port, or diagnostic.
  - *Focus visibility:* Whenever keyboard focus moves to an off-screen node/port/edge, pan minimally to bring it into the viewport safe area. Never drop focus to `document.body` or leave it uncontained inside closed dialogs.
- **Shortcut conflict safety:** Disable single-character shortcuts (`C`, `M`, `Space`, `?`, etc.) inside text inputs, textareas, contenteditables, and comboboxes. Provide `?` shortcut help sheet.

### Keyboard-First Graph Editing (Zero Dragging)
- **Connect / Rewire (`Enter`, `Space`, or `C` on a port):**
  - Enters connecting mode and opens a **searchable compatible-target picker** (valid targets listed first; invalid targets shown as disabled with explicit reason text if toggled visible).
  - Includes **`"Create new connected node…"`** as a first-class option (full parity with blank-canvas wire drop).
  - `Enter` commits the edge (announcing replacement if overriding a single-cardinality input); `Escape` cancels and restores focus to the originating port.
- **Edge actions (`Enter` on focused edge):** Menu offering *Reconnect source*, *Reconnect target*, *Insert node between A and B* (pass-through filtered picker), and *Delete edge*.
- **Move node (`M` to grab):** Entering Move mode redirects Arrow keys to nudge the node (`16 px` grid step; `Shift+Arrow` `64 px` coarse step). `Enter` commits as **1 undo entry**; `Escape` reverts to pre-move position with **0** entries.
- **Canvas pan/zoom:** `=`/`-` zoom in/out, `0` resets to `100%`, `Shift+1` Fit All, `Shift+2` Fit Selection. Toggle explicit Pan mode when Arrows should pan the viewport instead of traversing nodes.

### Screen-Reader Semantics & Announcements
- **Semantic tree + decorative graphics:** Expose nodes, ports, and edges as structured, labeled elements inside a named region/application landmark; mark raw wire/curve graphics `aria-hidden="true"`. Provide a keyboard-reachable **Linear Outline / Connections list** (clickable `"From:"` / `"To:"` links per node) so users can inspect and edit topology linearly without spatial orientation.
- **Deterministic accessible names:**
  - *Node:* `"<Label>, <Type>, <Severity/Run status>, <N inputs, M outputs>"`
  - *Port:* `"<Port label>, <Input|Output>, <Data type>, <Connected state & peer node/port names>, <Required/cardinality>"`
  - *Edge:* `"Connection from <Source node> <Source port> to <Target node> <Target port>, <Validation status>"`
- **Live-region throttling:**
  - **`aria-live="polite"`:** Connection created/replaced/deleted, node added/deleted, final committed node position (never per-pixel nudge), undo/redo label, mode switch, dry-run summary (`"Test run succeeded: 5 passed, 0 failed"`), rolled-up diagnostic count changes (summarize counts; never read long lists verbatim).
  - **`aria-live="assertive"`:** Immediate blocking rejections triggered by user action (e.g., `"Cannot connect: would create a cycle"`, `"Publish blocked by 2 errors"`).
- **Non-color redundancy:** Never communicate port type, validation severity, connection validity, or execution state by color alone—always pair with text labels, distinct icons/patterns, or accessible descriptions.

---

## Quick Verification Checklist (Before Ship)
- [ ] Port hit areas stay `≥ 24×24` screen px at `0.15×` zoom without overlapping neighbors.
- [ ] Canceling a replacement drop or Move mode leaves graph state and undo stack unchanged.
- [ ] New-port drop on blank canvas opens quick-add picker; detached existing-edge drop deletes the edge.
- [ ] Dynamic port removal drops incident edges atomically; type change keeps edges and flags errors.
- [ ] Deleting the focused node moves focus predictably; camera never hijacks on edit/undo/resize.
- [ ] Concurrent edits during a running dry-run run against a frozen snapshot and mark downstream outputs `stale`.
- [ ] Full core flow (add node → connect → insert-on-edge → move → fix diagnostic → dry-run) works keyboard-only with screen-reader announcements and zero single-key input conflicts.
