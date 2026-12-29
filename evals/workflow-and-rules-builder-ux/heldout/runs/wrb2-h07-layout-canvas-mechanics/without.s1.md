# Multi-Branch Workflow Canvas — Interaction Spec

> Scope: observable behavior rules only (no styling/CSS implementation). Numeric thresholds marked *(default)* are tunable single-source-of-truth constants; all behavioral invariants are normative.

---

## 1. Ports, Live Validation & Loose-Wire Drop

### Zoom-invariant port hit targets
- **Constant screen-space area:** Every interactive port maintains a minimum screen-space hit target of `28×28 px` on fine pointers and `44×44 px` on touch/coarse pointers *(default)*, regardless of canvas zoom.
- **Overlap resolution:** When zooming out causes sibling ports' hit targets to overlap, the pointer targets whichever port visual center is closest in screen space (ties broken deterministically by port order: top-to-bottom, then left-to-right).
- **Sub-threshold guard:** When adjacent port centers fall closer than `16 px` apart in screen space *(default)*, suppress direct wire-drag initiation from those ports (keep node selection/panning active and surface a `"Zoom in to connect"` hint) to prevent blind mis-wiring.

### Real-time type validation while dragging
- Begin validation immediately once drag passes the drag threshold (`4 px`, *default*) or immediately upon entering keyboard Connect Mode.
- Evaluate every candidate port against: direction complementarity (`output ↔ input`), data-type compatibility (exact match, allowed subtype/implicit coercion, wildcard), self-connection ban, duplicate-edge ban, arity/cardinality limits, and DAG cycle prevention (if cycles are disallowed).
- **Compatible ports:** Highlight as valid targets and magnetically snap the live wire preview when the pointer enters the port's screen-space hit target. If implicit conversion applies, display a concise non-lossy coercion cue (e.g., `Integer → Number`).
- **Occupied single-cardinality inputs:** Accept drop by **replacing** the existing edge atomically; while hovering, visually mark the outgoing edge as `"Will replace"` before release. Multi-cardinality inputs accept drops up to max arity.
- **Incompatible ports:** Never snap. Keep visibly muted/unavailable and display a specific inline refusal reason on hover/focus:
  - Type mismatch: `"Expected List<String>, got Boolean"`
  - Cycle: `"Would create a cycle"`
  - Self-edge: `"Cannot connect node to itself"`
  - Duplicate: `"Connection already exists"`
  - Arity exceeded: `"Input accepts at most 1 connection"` (when replacement is disallowed)
- **Rewiring an existing edge:** Validate as though the detached original edge were temporarily removed, so reconnecting to the same port or re-routing without false cycle errors works accurately.

### Dropping a loose wire onto empty canvas
- Releasing a wire over empty canvas **never** silently drops the wire or leaves a dangling half-edge.
- Hold the preview wire at the drop point and open a **Quick-Add Node Picker** anchored near that coordinate, clamped inside the unobstructed viewport (never clipped behind open drawers).
- **Auto-filtering:** List only node types exposing at least one compatible complementary port (respecting drag direction). Offer an explicit `"Show incompatible"` toggle that reveals excluded nodes as disabled with mismatch reasons.
- **Focus & commit:** Auto-focus the picker's search field on open. Confirming a node type creates the node positioned so its highest-precedence compatible port aligns to the drop point and connects the wire (replacing any detached prior edge if rewiring) as **one atomic undo step**.
- **Cancel:** Pressing `Esc`, clicking outside, or switching modes discards the preview wire and closes the picker with zero graph mutation or undo entry (an existing rewired edge snaps back to its original port).

---

## 2. Mid-Edge Insertion/Deletion, Branch Labeling & Layout Cleanup

### Mid-edge insertion
- Hovering or focusing an edge exposes an inline `+` insert affordance at the midpoint (suppressed for pointer hover when edge screen-space length is `< 48 px` *(default)*; always available via keyboard/context menu).
- Activating `+` opens the Quick-Add Node Picker filtered to node types with **both** a compatible input (accepting upstream source) and a compatible output (accepted by downstream target).
- Confirming inserts node `B` between `A` and `C`: deletes `A → C`, creates `A → B` and `B → C`, **preserves the original branch label/condition on `A → B`** (leaving `B → C` unlabeled unless `B` is itself branching), and commits as **one undo step**.
- **Drag-to-insert:** Dragging an *unconnected* node (from palette or canvas) over an edge highlights the edge as a valid splice target only when the same dual-port compatibility passes; otherwise shows an inline refusal reason and leaves the edge intact. Already-connected nodes cannot be spliced mid-edge to avoid ambiguous dangling wires.

### Mid-edge deletion
- **Edge only:** Selecting an edge and pressing `Delete`/`Backspace` deletes only that edge. If it was a required branch/default path, emit a non-blocking validation diagnostic rather than blocking deletion.
- **Node deletion (`Delete` / `Backspace`):** Removes the node and all incident edges as one undo step.
- **Node bypass / Delete & Reconnect (`Shift+Delete` or `"Remove & Reconnect"`):** Removes the node and bridges each upstream-to-downstream pair *only* when types are compatible, cardinality permits, and no cycle or duplicate is introduced. If any pair is incompatible or would lose branch metadata on a fan-out, require inline confirmation listing which edges will reconnect and which will be dropped—never silently reconnect mismatched types or erase branch conditions.

### Explicit branch labeling
- Every outgoing edge from a branching node (`If/Else`, `Switch`, `Router`, `Try/Catch`, `Parallel`) displays a persistent **text label** anchored near the source port or upper edge segment (never encoded by color alone).
- **No implicit branches:** Default/fallback/error branches carry explicit labels (`Else`, `Default`, `On Error`)—never blank.
- **Ordered evaluation:** Where branch order determines runtime semantics (`If/Else-If`, `Switch`), expose deterministic evaluation order (e.g., priority index or ordered branch slots).
- **Collision handling:** Sibling labels reposition to avoid overlapping one another or covering node bodies; long labels truncate with full text exposed on hover/focus.
- **Editing rules:** Custom branch labels/conditions are inline-editable (double-click or `F2` when edge is focused). System-fixed branch keys (`True`, `False`, `On Error`) are immutable; optional annotations may supplement them without renaming the canonical key. Duplicate or conflicting branch conditions on the same node trigger a live diagnostic warning.

### One-click graph layout cleanup
- Triggered only by explicit user action (toolbar button / shortcut, e.g., `Shift+L`)—**never** auto-runs during manual drag or single-node insertion.
- Applies a deterministic hierarchical DAG layout aligned to the workspace's primary flow direction:
  - Enforces minimum horizontal and vertical clearances for nodes and branch labels.
  - Packs disconnected subgraphs into non-overlapping lanes outside the main flow.
  - Routes cycle back-edges outside forward ranks without collapsing nodes or looping.
  - Pinned/locked nodes remain fixed while unpinned neighbors route around them (if selection-scoped `"Arrange selection"` is offered, the primary button still remains clearly labeled for whole-graph cleanup).
- If current coordinates already match canonical positions within tolerance, show a subtle `"Layout is already clean"` message and push **no** undo entry.
- Animates briefly when motion is allowed; snaps immediately under `prefers-reduced-motion`. Keeps the selected/focused node anchored inside the unobstructed viewport (or fits the graph if it would otherwise move out of sight).
- Commits all node coordinate and waypoint changes as **one undo step**.

---

## 3. Panning, Bounded Zoom, Drawer-Aware Fit-to-Screen & Minimap

### Safe viewport definition
- The **unobstructed safe viewport** is the canvas viewport minus all currently open docked chrome (node palette, inspector drawer, diagnostics/run-log panel, top toolbar).

### Canvas panning
- **Inputs:** Middle-mouse drag, `Space` + primary drag (suppressed while typing in text inputs/inline editors), primary drag on empty canvas background (with `Shift` + drag reserved for box-selection), two-finger trackpad scroll / wheel, single-finger background drag on touch, and Arrow keys when canvas background holds focus (`Shift` + Arrow for larger steps).
- **Edge exit:** Active pans continue smoothly if the pointer leaves the canvas bounds until pointer-up, window blur, or `Esc`.
- **Soft bounds:** Prevent losing the entire graph in void space—clamp panning so at least `80 px` *(default)* of the graph bounding box (or the origin start zone for an empty canvas) stays within the unobstructed safe viewport.
- **Inertia:** Any optional momentum stops immediately on pointer-down, wheel, or key press, and is disabled under `prefers-reduced-motion`.

### Pointer-centered bounded zoom
- **Hard limits:** `10%` minimum to `400%` maximum *(default)*. Controls disable cleanly at bounds without rubber-banding.
- **Pointer-centered invariant:** Wheel zoom (`Ctrl/Cmd` + scroll), trackpad pinch, and touch two-finger pinch keep the world coordinate directly under the cursor (or pinch midpoint) pinned to the exact same screen coordinate before and after the step.
- **Viewport-centered fallback:** Toolbar `+`/`-` buttons and keyboard shortcuts (`Ctrl/Cmd + =` / `-`) zoom around the center of the **unobstructed safe viewport**.
- **Stops & readout:** Wheel/pinch scales continuously clamped to bounds; buttons/shortcuts step through predictable presets (`10, 25, 50, 75, 100, 125, 150, 200, 300, 400%`). Display a persistent zoom readout clickable to reset to `100%` (`Ctrl/Cmd + 0`).

### Fit-to-Screen accounting for open drawers
- Triggered explicitly (`Shift+1` or toolbar action). Computes bounding box of all nodes **plus** visible branch labels and back-edge routing extents, adds uniform padding (`48 px`, *default*), and fits/centers strictly inside the **unobstructed safe viewport**.
- Uses target settled drawer dimensions rather than mid-animation frames if a drawer is opening/closing.
- **Zoom cap/floor:** Never auto-zooms above `100%` *(default)* on tiny 1–2 node graphs, and never below `10%`. If the graph still overflows at `10%`, align the entry/start node into the top-left of the safe viewport.
- **Empty graph:** Resets to `100%` centered on the start origin inside the safe viewport.
- **No hijack on drawer toggle:** Opening, closing, or resizing a drawer does **not** forcibly re-fit the entire graph; at most, perform a minimal nudge if a currently selected node would become occluded.

### Minimap visibility rules
- **Auto-show** when either (a) any part of the graph bounding box lies outside the unobstructed safe viewport, or (b) node count is `≥ 12` *(default)*.
- **Auto-hide** when the entire graph fits cleanly inside the unobstructed safe viewport **and** node count is `< 12`.
- **Force-hide** when viewport dimensions drop below `640×400 px` *(default)* or when a blocking modal covers the canvas.
- **User override:** An explicit show/hide toggle overrides auto behavior for the current session (still yielding to force-hide on extreme narrow viewports).
- **Behavior:** Positioned in a free corner strictly inside the unobstructed safe viewport (shifts clear when drawers open). Click or drag in the minimap pans the main viewport without writing undo history. In Dry-run/Live modes, mirror node execution status indicators inside the minimap so off-screen failures are locatable at a glance.

---

## 4. Logical Undo Grouping, Mode Separation & Validation Diagnostics

### Logical undo grouping
- Maintain a bounded document undo/redo stack (`100` entries, *default*) strictly for **Design mode** graph mutations.
- **One undo entry per logical gesture:**
  - Multi-node drag (recorded on pointer-up only if net displacement `> 0`; zero intermediate frames).
  - Loose-wire drop + Quick-Add node creation + wire connection (+ replaced prior edge, if any).
  - Mid-edge node insertion (`delete A→C`, `create B`, `create A→B`, `create B→C`).
  - Mid-edge bypass/delete & reconnect.
  - One-click layout cleanup (all moved nodes and waypoints).
  - Occupied single-input replacement.
  - Multi-node delete, duplicate, paste, or group move.
  - Consecutive edits in one node config/label field (coalesced with `500–800 ms` idle boundary *(default)*, flushed on blur, `Enter`, or field change).
- **Never recorded in undo history:** Pan, zoom, Fit-to-Screen, minimap navigation, selection, hover, drawer toggles, cancelled gestures (`Esc`), mode switches, dry-run traces, live telemetry, or validation refreshes.
- **Restoration behavior:** Undo/redo displays a descriptive toast/label (e.g., `"Undid: Insert Filter node"`), restores focus/selection to the affected node or edge (nudging it into view if off-screen), and clears the redo stack only when a new Design mutation commits.

### Design vs Dry-run vs Live mode separation
- Single top-level mode switcher with a persistent, unambiguous mode banner (text label + icon, never color alone). Switching modes preserves pan/zoom framing and cleanly aborts any uncommitted drag/connect gesture.

| Capability | Design | Dry-run | Live |
| :--- | :--- | :--- | :--- |
| Graph snapshot | Mutable working draft | Read-only snapshot of draft | Strictly read-only **published** snapshot |
| Structural edits & undo | Enabled | Disabled (tooltip explains why) | Disabled (prompts to switch to Design) |
| Side effects | None | Sandboxed/mocked; writes flagged `"Simulated"` | Real production traffic/state |
| Overlays | Authoring badges & diagnostics | Simulated execution trace, mock I/O inspector, breakpoints/step | Real-time status, run selector, error/retry counts, logs |

- **Draft/published clarity:** In Live mode, if the working draft has unpublished changes, show a persistent banner (`"Viewing published v12 — draft has unpublished changes"`). Publishing occurs through an explicit gated action in Design mode (blocked when Error diagnostics exist), never via mode switch.
- **Fixture isolation & stale traces:** Dry-run mock payloads never overwrite real node configs. Returning to Design after a Dry-run marks the visible trace `"Outdated after edits"` on the first mutation (with one-click dismiss).

### Proactive jump-to-node validation diagnostics
- Run client-side validation continuously in Design mode (immediate on structural wire/delete events; `150–300 ms` debounce *(default)* on property edits) without blocking authoring.
- **Severity tiers:**
  - **Error** *(blocks Publish; warns before Dry-run)*: missing required input/config, missing required fallback branch, disallowed cycle, duplicate branch key/priority, type mismatch after schema update.
  - **Warning** *(non-blocking)*: unreachable/dead node, unused branch, duplicate custom label, deprecated node version.
  - **Info** *(advisory)*: optional configuration or optimization hints.
- **Proactive visibility:** Surface live counts (`"2 errors · 1 warning"`) in a persistent HUD badge opening the collapsible Diagnostics Drawer, paired with matching inline severity cues (icon + text/badge, not color alone) directly on affected nodes and edges.
- **Jump-to-node contract** (clicking a diagnostic row or pressing `F8` / `Shift+F8` to cycle next/prev):
  1. Ensure the owning mode/draft is active (prompt before switching if currently in Live).
  2. Pan and adjust zoom (bounded between readable floor and `100%` max) so the target node or edge sits centered in the **unobstructed safe viewport** (including accounting for the open Diagnostics Drawer).
  3. Select the node/edge, open the Inspector Drawer directly to the offending tab/field (or inline edge label), move keyboard focus to that field, and emit a brief highlight pulse (static focus ring under `prefers-reduced-motion`).
  4. Automatically clear the diagnostic and decrement the badge the moment the underlying issue is resolved—no manual re-validate click required.

---

## 5. Keyboard & Screen-Reader Authoring Routes (Zero-Drag Parity)

### Core parity guarantee
- Every authoring and inspection action—add, select, navigate, move, connect, rewire, insert mid-edge, bypass/delete, edit branch labels, zoom/pan, layout cleanup, jump to diagnostic, and mode switch—works without mouse drag or hover.

### Landmarks & roving focus model
- Expose distinct landmarks (`Toolbar`, `Mode Switcher`, `Node Palette`, `Canvas Workspace`, `Inspector Drawer`, `Diagnostics Panel`) navigable via `Tab` or `F6` pane cycling.
- The canvas exposes a **single `Tab` stop** (roving tabindex internally) so keyboard users never tab through dozens of nodes just to reach the Inspector.
- **Drill-down hierarchy:**
  - Canvas background → `Enter` focuses the selected (or entry) node.
  - Node focus → `Enter` opens and focuses the Inspector Drawer for that node; `I` / `O` (or port-cycle shortcut) moves focus to input/output ports; `M` toggles keyboard **Move Mode** where `Arrow` keys reposition the node by grid step (`Shift+Arrow` for larger steps; `Enter`/`Esc` exits and commits one undo step).
  - Edge focus → `Enter` / `F2` edits the branch label; `I` opens mid-edge node insertion.
  - `Esc` always steps cleanly back up one level (inline editor → active gesture → port → node → canvas background).
- **Traversal:** `Arrow Left/Right` (or flow-axis arrows) follow connected upstream/downstream edges; `Alt+Arrow Up/Down` cycles sibling branches at the same depth; `Space` toggles multi-selection; `/` or `Ctrl/Cmd+K` opens Quick-Add / Command Palette (inserting near the selected node or safe-viewport center); `?` displays the shortcut map.

### Zero-drag connection & rewiring routes
- **Route A — Connect Mode (in-canvas):**
  1. Focus a port and press `C` (or `Enter`) to start connecting. Announce: `"Connecting from [Node], [Port] ([Type]). Choose a compatible target or press A to add a new node."`
  2. Present a searchable **Compatible Targets Picker** listing valid ports as `[Node Name] — [Port Name] ([Type], [Direction])`, plus a toggle to reveal incompatible targets with disabled refusal reasons.
  3. Confirming wires the connection (or replaces an occupied single-cardinality input) as one undo step and announces confirmation. Pressing `A` opens the filtered Quick-Add Node Picker (matching loose-wire drop). `Esc` cancels cleanly and restores focus to the starting port.
- **Route B — Inspector Connections Form (non-spatial):**
  - Every node's Inspector Drawer provides a **Connections** section with standard combobox/select controls to connect, disconnect, rewire, trigger `"Insert node between…"`, and edit branch labels/priorities—requiring zero spatial canvas navigation.

### Screen-reader semantics & live announcements
- Expose a synchronized **topological outline list** (ordered from triggers/entry nodes through labeled branches) alongside the canvas so screen-reader browse mode can traverse the workflow linearly without custom shortcuts.
- Assign explicit programmatic names reflecting type, branch label, execution status, and diagnostic count (e.g., `"If node: Amount > 100, Branch True to Send Email, 1 error"`).
- Drive a debounced, polite **live region** for discrete transitions only (suppressing continuous drag coordinates or live metric noise):
  - Mode switches (`"Switched to Dry-run mode. Graph is read-only."`)
  - Connect start, complete, cancel, or validation refusal reason
  - Node creation, mid-edge insertion, deletion, bypass, or keyboard move (relational description, e.g., `"Moved after Validate Input"`, not raw pixel deltas)
  - Layout cleanup completion (`"Layout cleaned up: 14 nodes arranged."`)
  - Undo/redo action labels
  - New error summaries and Dry-run/Live state transitions (started, failed on `[Node]`, completed)
- All focus rings are visible without hover, and all animated transitions (pan, zoom, Fit-to-Screen, layout cleanup, jump pulse, drawer slides) respect `prefers-reduced-motion`.
