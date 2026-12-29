# Node-Based Workflow Builder — Interaction Spec (Behavior Rules)

All numeric thresholds below are behavioral defaults (configure as constants, not hard-coded assumptions). Scope covers state transitions, hit-testing, invariants, and accessibility semantics—visual styling is out of scope.

---

## 1. Port Hit Targets, Drag-to-Connect Validation & Blank-Canvas Drop

### Port Hit Targets
- **Decoupled hit area:** Each port's interactive zone must exceed its rendered dot (default `24–28` screen-px radius, maintained in screen space as zoom changes so targets stay clickable when zoomed out).
- **Overlap resolution:** If neighboring port hit zones overlap at low zoom, split ownership at the geometric midpoint so every pointer position maps unambiguously to the single nearest port. Below `35%` zoom, suspend direct port dragging so clicks select the node instead of mis-firing wires.
- **Click vs. drag threshold:** Call pointer capture on `pointerdown` inside a port zone, but enter wire-drag mode only after moving `≥ 5` screen px. A pointer release under threshold acts as a click (focuses port / opens port actions or click-to-connect).
- **Magnetic snapping & hysteresis:** While dragging an active wire, snap the preview endpoint to any *compatible* port within a `32` screen-px snap radius, with a slightly larger release margin (`+8` screen px) to prevent flicker at the boundary. If hovering a node body (not a port), snap only when the node has **exactly one** compatible port; if it has multiple, leave the endpoint free so the user targets explicitly.
- **Bidirectional initiation:** Dragging output→input or input→output both work; normalize persisted edge direction to canonical `(sourceOutput → targetInput)` on commit.
- **Edge auto-pan:** Dragging a wire within `40` screen px of any viewport edge smoothly pans the canvas in that direction (speed scaled by proximity) so off-screen targets stay reachable.

### Drag-to-Connect Validation
Compute compatibility immediately on drag start (mark ineligible ports up front) and re-check on hover/drop. Never silently reject a drop.

| Rule | Behavior |
|---|---|
| Direction | Output ↔ input only (reject output→output, input→input). |
| Self-loop | Reject same-node connections unless the port explicitly declares loop/retry support. |
| Duplicate edge | Reject exact `(sourceNode, sourcePort, targetNode, targetPort)` duplicates. |
| Cycle check | For DAG workflows (default), run reachability from target→source; reject cycle-forming edges unless connecting to an explicit back-edge/loop port. |
| Cardinality (`maxIn` / `maxOut`) | If a slot is full (`max = 1`) and otherwise compatible, treat as **valid-with-replace**: preview the existing edge marked for removal and atomically swap old→new in one undo step on drop. |
| Data / type match | Exact or subtype matches allow directly. Explicitly coercible mismatches allow with a warning diagnostic (auto-insert converter only if explicit). Incompatible types hard-reject. |

- **Invalid hover/drop:** Do not snap. Keep wire unattached at the pointer and show a concise rejection reason (e.g., `"Would create a cycle"`, `"Already connected"`, `"Incompatible: Image → Number"`).
- **Cancellation:** `Esc`, right-click, `pointercancel`, window blur, or dropping on an invalid port discards the preview with zero graph or undo mutation.

### Dropping a Wire on Blank Canvas
- Releasing a **new** wire (started from a port) over empty canvas opens a **Quick-Add Node Picker** anchored near the drop point (clamped inside the viewport).
- **Pre-filter by compatibility:** Default the list to nodes exposing at least one compatible port matching the dragged wire's direction and type; include a toggle to show all nodes (for manual converters or browsing).
- **Commit (atomic):** Selecting a node inserts it aligned to the drop point (nudged only if overlapping another node), wires the normalized edge to the node's primary compatible port (or first compatible if unmarked), selects the new node, and pushes **one** undo transaction.
- **Cancel:** `Esc`, click outside, or starting a canvas pan/zoom dismisses the picker with no node created and no undo entry.

---

## 2. Edge Insertion, Deletion & Graph Cleanup

### Edge Insertion & Rewiring
- **Direct connect:** Port→port drag, click-to-connect, or Quick-Add drop (Section 1).
- **Split-insert by dragging a node onto an edge:** Dragging a new or unconnected node over an existing edge `A → B` past a short dwell (`~150 ms`) previews splitting it into `A → N → B` **only** if `N` has compatible input for `A` and output for `B`. On drop, atomically remove `A → B`, insert `N`, and add both edges as **one** undo entry. Do not split if the user passes quickly through an edge or holds a bypass-snap modifier.
- **Edge midpoint insert:** Hovering or focusing an edge reveals a `+` insert affordance at its midpoint (or visible segment center on long edges). Selecting it opens Quick-Add filtered to nodes compatible on **both** upstream and downstream sides and executes the same atomic split.
- **Rewiring an existing edge:** Grabbing an existing edge near either endpoint detaches that end and enters drag-to-connect validation with the opposite end anchored. Dropping on a valid port atomically rewires (one undo step). **Dropping a detached existing edge on blank canvas reverts it** (prevents accidental silent deletion); users delete explicitly.

### Deletion Rules
- **Edge hit buffer:** Use a generous invisible stroke hit target (`12–16` screen px wide, zoom-compensated) independent of rendered thickness.
- **Delete edge:** `Delete` / `Backspace` or edge action removes only the edge; never cascade-delete connected nodes.
- **Multi-select delete:** Atomically remove all selected nodes and their incident edges in one undo transaction.
- **Delete vs. Bypass/Reconnect:** Standard node deletion removes the node and all incident edges. Provide an explicit **Delete & Reconnect** action (`Shift+Delete` or context menu) that bridges `A → N → B` into `A → B` when port mapping is unambiguous (1-in/1-out with compatible types); for ambiguous fan-in/fan-out nodes, remove the node without guessing and leave downstream inputs flagged in diagnostics.
- **Containers / groups:** Standard delete removes the container and descendants in one transaction (prompt for confirmation when containing configured nodes or above a count threshold). Expose a separate **Ungroup** action that promotes children while preserving valid boundary edges.
- **Locked / required nodes:** Skip locked items during bulk delete and announce how many were skipped. Required singleton triggers block deletion unless replaced—or delete into a blocking diagnostic state (never silently respawn).

### Graph Cleanup Invariants (Run on Every Mutation)
1. **Referential integrity:** Immediately purge any edge referencing a deleted node or removed `portId` (e.g., removing a branch case in a router node). Retain edges when a port is renamed/reordered with a stable `portId`.
2. **Surface silent losses:** If a config/schema edit drops occupied edges, include the edge removals in the **same** undo entry as that edit and show a transient toast with count + `Undo`.
3. **Never delete orphans:** Disconnected or unreachable nodes are valid work-in-progress drafts; keep them and emit a non-blocking warning diagnostic.
4. **Deduplicate & normalize:** Strip duplicate edges on import, merge, or paste.
5. **Paste / duplicate boundaries:** Remap all node/edge IDs, duplicate edges whose **both** endpoints are inside the copied set, and drop edges crossing outside the selection (never auto-wire clones to original nodes).
6. **No unsolicited layout shifts:** Cleanup never repositions surviving nodes; auto-layout runs only on explicit user command.

---

## 3. Canvas Pan/Zoom, Fit-to-Screen & Minimap Visibility

### Pan & Zoom Input Matrix

| Input | Action |
|---|---|
| Trackpad two-finger scroll | Pan |
| Trackpad pinch / `Ctrl`+wheel / `Cmd`+wheel | Zoom anchored at pointer |
| Mouse scroll wheel (default) | Zoom anchored at pointer (user-toggleable to Pan) |
| `Shift` + wheel | Horizontal pan |
| Middle-drag, `Space` + left-drag, or Pan tool drag | Pan |
| Empty-canvas left-drag (Select tool, default) | Marquee selection (never pan) |

- **Zoom-to-cursor invariant:** Keep the world coordinate under the pointer fixed to the same screen coordinate before and after zoom.
- **Bounds & easing:** Hard-clamp zoom (`10%–300%`). Apply zero easing lag to continuous wheel/pinch/drag input; ease only discrete commands (`+`/`-`, Fit, Reset `100%`).
- **Event isolation:** Scroll/wheel events inside drawers, inspectors, dropdowns, code editors, or Quick-Add consume locally and never leak to canvas pan/zoom.
- **Pan bounds:** Allow soft overscroll past content edges, but clamp so at least a small fraction (e.g., `10%`) of the viewport remains near content bounds (prevents getting lost in an infinite void).
- **LOD (semantic zoom):** Below `35%` zoom, hide secondary labels/port text and switch node interactions to selection-only while preserving titles, selection outlines, and status badges.

### Fit-to-Screen
- **Safe viewport insets:** Always compute Fit against the unobstructed canvas area (subtracting open sidebars, top bars, and bottom docks), with `48–64` screen-px padding on all sides.
- **Shortcuts:** `Shift+1` fits the entire workflow; `Shift+2` fits current selection (if empty, no-op with brief status notice—do not silently fit all). Ignore canvas shortcuts whenever focus is inside text inputs or editors.
- **Scale caps:**
  - *Empty canvas:* Center at `(0, 0)`, `100%` zoom.
  - *Small graph / single node:* Cap Fit zoom at `100%` (never blow a single node up to `300%`).
  - *Oversized graph:* Clamp at `minZoom` and anchor on the entry/root node cluster rather than empty space between distant subgraphs.
- **Auto-fit policy:** Auto-fit **only** on initial load (when no saved per-user viewport exists) and on full workflow import/generation. Restore saved viewport per user on reload (clamped if off-content). **Never** auto-fit after edits, node adds/deletes, undo/redo, panel toggles, or live run events.

### Minimap Show / Hide Rules
- **Hide automatically when:**
  - `100%` of workflow content fits inside the safe viewport (apply `300 ms` hysteresis / `5–10%` overflow buffer so panning along the boundary never flickers).
  - Canvas is empty or contains `≤ 2` nodes and all are visible.
  - Viewport drops below compact width (e.g., `< 640` px) where the minimap obstructs editing.
- **Show automatically when:** Content overflows the viewport past the hysteresis threshold—**unless** the user explicitly collapsed/disabled it (persist user preference; never force-reopen a collapsed minimap).
- **Interaction:** Anchor clear of docks/floating controls. Click centers viewport at that world point (keeping zoom); drag viewport box pans; wheel over minimap zooms canvas (consumed locally). Render simplified node shapes plus error/running badges so off-screen issues remain visible.

---

## 4. Undo/Redo Granularity, Dry-Run/Test vs. Live Mode & Validation Diagnostics

### Undo/Redo Granularity (Semantic Transactions)
Use a patch/command transaction stack capped at `100–200` entries, with a clean/dirty marker tied to the last saved revision (undoing back to the save revision clears dirty state).

| Record as **1** atomic transaction | **Never** push to undo stack |
|---|---|
| Node or multi-node drag (threshold → `pointerup`; no-op if delta = 0) | Pan, zoom, viewport fit, minimap toggle |
| Connect, replace, split-insert, reconnect, or blank-canvas Quick-Add | Selection, hover, focus, panel open/close |
| Multi-select delete, paste, duplicate, auto-layout, bulk align | Search/filter queries |
| Continuous text edits coalesced per field (`500–800 ms` idle, or flush on blur/`Enter`/field switch) | Live run status, logs, or telemetry |
| Numeric scrub / slider drag (start → release) | Cancelled wire drags or dismissed Quick-Add |
| Config edit **plus** any graph cleanup it triggers (e.g., dropped branch edges) | |

- **Scope isolation:** `Cmd/Ctrl+Z` and `Cmd/Ctrl+Shift+Z` (`Ctrl+Y` on Windows) act on the graph stack **except** when focus is inside a text input or code editor, where native text undo applies. Flush any pending coalesced edit before executing graph undo.
- **Redo & camera:** Any new mutating transaction clears the redo stack. Never warp the camera on undo/redo; if the affected nodes are off-screen, surface a toast with a `"Show"` jump action.

### Dry-Run / Test Mode vs. Live Mode
- **Snapshot isolation:** Starting either mode freezes an immutable snapshot of the graph. Canvas edits modify the **Draft** without affecting an active run. When viewing results from an older snapshot, display a persistent stale-results banner.
- **Explicit separation (no silent fallback):**

| Aspect | Dry-Run / Test Mode | Live Mode |
|---|---|---|
| Side-effecting nodes (HTTP writes, DB mutations, email, payments) | Intercepted and **simulated** by default using mock/pinned output; log exact outbound payload; label node `Simulated`. Real calls require explicit per-node opt-in with danger badge. | Execute live after explicit publish/activation. Confirm destructive manual runs. |
| Validation gate | Allowed with Errors on unaffected branches or incomplete drafts (fail fast on executing broken node). | **Blocked** while any Error diagnostic exists. Warnings require explicit acknowledgement or policy opt-in. |
| Pinned outputs & history | Allowed; visually flagged. History isolated from Live. | Pinned outputs are **never** injected into Live runs. |
| Mode indicator | Persistent text label + icon (never color alone). | Persistent text label + icon (never color alone). |

- **Run editing & cancellation:** Editing a node's config or upstream link marks its cached Test output **Stale** (and transitively marks downstream cached outputs) without deleting them immediately so users can compare. Stopping a run marks unexecuted downstream nodes `Cancelled`/`Skipped`, never `Failed`.

### Validation Diagnostics

| Tier | Examples | Save Draft | Dry-Run / Test | Live Publish / Run |
|---|---|---|---|---|
| **Error** (blocking) | Missing required field, syntax/expression error, incompatible types, DAG cycle, missing trigger, dangling ref, duplicate unique ID | Allowed | Allowed (stops at node) | **Blocked** |
| **Warning** (non-blocking) | Unreachable/orphan node, unused branch, implicit type coercion, deprecated node version, simulated side effect | Allowed | Allowed | Allowed with notice / policy |
| **Info** (advisory) | Pinned test data active, empty description | Allowed | Allowed | Allowed |

- **Timing:** Always permit saving drafts with Errors. Run structural checks synchronously on mutation. Run field/syntax checks debounced (`~300 ms`) and on blur—avoid flashing red errors on a brand-new untouched node (show calm `Incomplete` until blur, run, or publish). Mark slow/offline async checks (auth, remote schemas) as `Validating…` / `Unverified`—never fake-pass or block saves.
- **Aggregation & navigation:** Deduplicate by `(entityId, ruleId, fieldPath)`. Show per-node/edge badge counts plus one consolidated **Problems Panel** grouped by severity. Clicking a diagnostic selects the target, pans minimally if off-screen, opens its Inspector, and moves focus directly to the offending field. Reserve transient toasts for action outcomes (deletions, blocked drops, undo), never for persistent errors.

---

## 5. Keyboard & Screen-Reader Accessibility (No-Mouse-Drag Parity)

Every drag-only flow (add, move, connect, reconnect, split-insert, delete, inspect, run) must have a first-class keyboard and screen-reader equivalent.

### Focus Architecture & Navigation
- **Composite region, not a 500-stop Tab trap:** Expose the canvas wrapper as `role="region"` with an accessible name and concise usage hint (avoid `role="application"`, which breaks screen-reader browse mode). `Tab` moves across major landmarks (`Toolbar → Canvas → Inspector → Problems → Minimap`). Inside the canvas, use a **roving tabindex**.
- **Topological traversal order:** `Arrow` keys traverse nodes in **execution/topological order** (trigger → downstream branches → orphans), not DOM/z-index order. Pair `ArrowLeft`/`ArrowRight` with upstream/downstream and `ArrowUp`/`ArrowDown` with sibling branches.
- **Distinct focus vs. selection:** Maintain a visible focus indicator separate from selection state. `Space` toggles selection on the focused item; `Shift+Space` extends multi-selection.
- **Linear Outline View:** Provide a synchronized tree/list view of steps and connections so screen-reader users can inspect and edit complex DAGs without 2D spatial navigation.

### Non-Drag Operations (Conflict-Free Key Map)
- **Active scope & WCAG 2.1.4:** Single-key canvas shortcuts (`A`, `C`, `M`, `Space`, `Delete`, `+`/`-`) fire **only** when focus is on the canvas (never inside inputs, editors, or dialogs). Expose a `?` shortcut sheet with an option to turn off or remap single-character shortcuts.
- **Move mode (`M`):** Do not overload `Arrow` keys ambiguously or rely on `Alt+ArrowLeft/Right` (collides with browser navigation). Pressing `M` on a selected node enters Move mode: `Arrow` keys nudge by grid step (`Shift+Arrow` for large step), `Enter` commits as **1** undo step, `Esc` cancels and restores start position.
- **Add node (`A` or `Cmd/Ctrl+K`):** Opens Quick-Add; if a node is currently focused/selected and compatible, pre-offers connecting it downstream.
- **Pan & zoom:** `+`/`-` zoom, `0` resets to `100%`, `Shift+1` Fit All, `Shift+2` Fit Selection, plus explicit toolbar buttons and a toggleable Pan mode (`Arrow` keys pan viewport).

### Non-Drag Connection & Rewiring (Dual Paths)
1. **Canvas Pick-and-Connect (`C`):** Focus node → `C` (or `Enter` into port → `C`) → select source/target port. Screen reader announces start port, type, and instructions. Arrow/Tab cycles **only compatible target ports** (with optional toggle to inspect why nodes were excluded). `Enter` commits the edge; `Esc` cancels cleanly.
2. **Inspector / Menu Connection Dialog (`Shift+F10` or Inspector controls):** Provide standard combobox/listbox controls on every node: `"Connect output [X] to…"`, `"Connect input [Y] from…"` (listing compatible existing ports plus `"Create new connected node…"`), and an edge list with `Disconnect`, `Insert step between`, and `Jump to peer` buttons. Works natively with VoiceOver, NVDA, and JAWS virtual cursors.

### Semantics, Live Announcements & Focus Return
- **Accessible names & state:**
  - *Node:* Name, type/role, in/out counts, validation summary, run state (e.g., `"Send Email, action node, 1 input, 2 outputs, 1 error, simulated"`).
  - *Port:* Label, direction, data type, occupancy/cardinality (`"1 of 1 occupied"` / `"accepts multiple"`), connected peer names.
  - *Edge:* `"Connection from [Source: Port] to [Target: Port]"` with actions (`Jump to source`, `Jump to target`, `Insert step between`, `Delete`).
- **Throttled live region:** Use one **polite** `aria-live` region for action outcomes (added, moved delta, connected, disconnected, undo/redo name, compatible target count, fit) and **assertive** only for blocking errors or run failures. Coalesce rapid updates—announce batch run summaries (e.g., `"Run finished: 11 succeeded, 1 failed"`), never per-node streaming spam.
- **Focus restoration:** Opening Quick-Add, Inspector, or dialogs moves focus inside and returns focus to the trigger on close. After deleting a focused node/edge, move focus to its upstream peer (else next node in traversal order, else empty-canvas `"Add node"` control)—never drop focus to `<body>`. All hover-only affordances (port hit controls, edge `+` insert, delete buttons) must appear and remain actionable on focus.
- **Non-color & reduced motion:** Pair every state (valid/invalid, error/warning, Dry-Run/Live, focus/selection) with icon, pattern, or text—never color alone. Under `prefers-reduced-motion`, replace smooth pan/zoom animations, animated edge dashes, and transitions with instant updates.
