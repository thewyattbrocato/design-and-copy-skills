# Multi-Branch Workflow Canvas — Engineering Interaction Spec

Observable behavior rules only. Numeric thresholds are default engineering parameters unless noted as invariants.

---

## 1. Port Targeting, Live Type Validation & Loose-Wire Drop

### Zoom-Invariant Port Hit Targets
- **Minimum hit footprint:** Every port retains a minimum interactive hit region of `28×28` screen px (`44×44` on coarse/touch pointers) regardless of zoom level, independent of its rendered visual size.
- **Collision clamping:** When zooming out compresses sibling port spacing below the minimum footprint, clip each port's hit region at the midpoint between adjacent port centers so hit areas never overlap; ties resolve to the nearest port center.
- **Drag initiation vs. click:** Pointer movement must exceed `4` screen px from port-down to start a wire drag. A click without exceeding the threshold enters click-to-connect mode (see §5).
- **Magnetic snap:** Entering a compatible port's hit region snaps the live preview wire endpoint directly to the port center; leaving releases the snap.
- **Detaching existing wires:** Dragging from a port that is at max input cardinality (`1`) detaches its existing wire for rewiring; dragging from a multi-output port starts a new outgoing wire without removing existing ones.
- **Viewport edge auto-pan:** While dragging a wire within `40` screen px of any unobstructed viewport edge (including drawer boundaries), pan smoothly toward that edge at speed proportional to penetration depth.

### Real-Time Type Validation While Dragging
- **Immediate evaluation:** On wire-drag start, evaluate every port in the graph against four rules before the user hovers it:
  1. **Polarity:** Output ↔ input only (reject same-direction pairs).
  2. **Type compatibility:** Exact match, coercible conversion (distinct caution state with conversion hint, e.g., `number → string`), or incompatible.
  3. **Topology:** Reject self-loops unless the node explicitly declares support; reject any target that introduces a cycle in acyclic flows.
  4. **Cardinality:** Reject ports at hard max capacity. For single-input ports (`max = 1`) that are already occupied and type-compatible, mark as *replaceable* with tooltip `"Replace existing connection"`.
- **In-flight feedback:**
  - *Compatible:* Visibly emphasized and eligible for magnetic snap.
  - *Incompatible:* Visibly muted; never snaps; hovering shows a concise inline reason tooltip near the port/pointer (e.g., `"Type mismatch: expected JSON, got File"`, `"Would create a cycle"`, `"Output-to-output not allowed"`).
- **Invalid drop:** Dropping on an incompatible port aborts with zero graph mutation, announces the rejection reason, and—if rewiring an existing edge—restores the original wire rather than deleting it.

### Dropping a Loose Wire onto Empty Canvas
- **Quick-Insert Node Picker:** Releasing a wire drag on open canvas (outside any port hit zone) opens a type-filtered node picker anchored to the drop point and clamped inside the unobstructed viewport.
- **Pre-filtering & focus:** The picker defaults to node types with a compatible complementary port (matching input when dragging from an output, matching output when dragging from an input) and auto-focuses the search field. Offer an explicit `"Show all types"` toggle listing incompatible types as disabled with their mismatch reason.
- **Commit:** Choosing a node (`Enter` or click) places it at the drop coordinate, auto-wires the dragged endpoint to its primary compatible port (prompting port selection only if multiple distinct primary candidates exist), selects the new node, and records node creation + edge creation as **one** undo step (§4).
- **Cancel:** Pressing `Esc`, dismissing the picker, or pressing `Esc` mid-drag cancels cleanly with zero graph mutation (restoring the original wire if rewiring). Loose/dangling wires never persist on the canvas.

---

## 2. Mid-Edge Editing, Branch Labeling & One-Click Layout Cleanup

### Mid-Edge Insertion
- **Inline trigger:** Hovering or focusing an edge reveals a `+` insertion control at the routed path midpoint with a minimum `24×24` screen-px hit target (hidden at extreme zoom-out unless the edge is hovered or selected).
- **Bridge filtering:** Clicking `+` opens the Quick-Insert Picker filtered to nodes with *both* a compatible input (for upstream `A`) and a compatible output (for downstream `B`).
- **Atomic split & label transfer:** Selecting node `N` replaces `A → B` with `A → N → B` in **one** undo step:
  - Any branch condition/label on `A → B` transfers to the upstream `A → N` edge so routing semantics stay attached to `A`'s exit.
  - If `N` is a multi-output router, its first/default compatible exit connects to `B`; remaining exits stay unconnected (surfaced by §4 diagnostics).
  - Nudge downstream nodes outward only enough to avoid immediate bounding-box overlap with `N`.
- **Drag-onto-edge:** Dragging a palette node or unlinked canvas node over an existing edge highlights the edge as a drop target only when bridge-compatible; dropping performs the identical atomic split. Incompatible drags show an inline reason tooltip and leave the edge intact.

### Deletion Semantics
- **Delete edge (`Delete` / `Backspace`):** Removes only the edge. Endpoint nodes remain; an exit port belonging to a branch rule stays intact as an unconnected slot (never silently deletes branch logic configured on the node).
- **Delete node (`Delete` / `Backspace`):** Removes the node and all incident edges. Never cascade-deletes downstream subgraphs.
- **Splice-delete (`Shift + Delete` or `"Delete & reconnect"`):** Removes a single-in / single-out node `N` and reconnects `A → B` (preserving `A`'s branch label) *only* if `A → B` is type-compatible and cycle-free; otherwise deletes `N` and reports why reconnection was skipped.

### Explicit Branch Labeling
- **Always-visible branch identity:** Every outgoing edge from a branching node (If/Else, Switch, Router, Parallel, Error/Fallback) displays a persistent, human-readable label pill (e.g., `True`, `Amount > $500`, `Fallback / Else`, `On Error`). Raw internal IDs and bare unlabeled branch lines are disallowed.
- **Non-color distinction:** Default/fallback and error branches must differ by explicit label wording and line style or iconography, never color alone.
- **Placement & truncation:** Anchor pills near the edge midpoint (biased toward the source port when zoomed out or tightly packed) above edge strokes so lines do not cut through text. Truncate long expressions to a single line with ellipsis; show the full expression on hover or focus.
- **Single source of truth:** Double-clicking a label (or pressing `Enter` on a focused label) edits it inline or jumps directly to that branch rule in the Inspector. Label and rule update atomically.
- **Path emphasis:** Hovering or selecting a branch highlights its source port, edge, label, and target port while subtly muting unrelated edges.
- **Linear edges:** Single-output non-branching edges remain unlabeled unless the user adds an optional annotation.

### One-Click Graph Layout Cleanup
- **Explicit trigger only:** Invoked via toolbar button or shortcut—never runs automatically after manual drags or edits, preserving user spatial memory.
- **Deterministic hierarchical layout:** Arranges nodes along the primary flow direction, preserves sibling branch order matching the parent node's port order (e.g., `True` above `False`, `Default / Fallback` last), places disconnected subgraphs in a separate tidy row/region, and routes edges to avoid crossing node bodies or stacking branch pills.
- **Scope:** Tidies the full canvas deterministically (always labeled clearly). Does not alter connections, port assignments, or branch conditions.
- **No-op & transition:** If all nodes already sit within alignment tolerance, report `"Already tidy"` without pushing an undo entry. Otherwise animate briefly (instant snap under `prefers-reduced-motion`), fit to the unobstructed safe rect if any node would exit view, push all position deltas as **one** undo step, and show a toast with an inline `"Undo"` action.

---

## 3. Navigation, Viewport Fit & Minimap Visibility

### Canvas Panning
- **Pointer bindings:**
  - *Select mode (default):* Primary drag on empty canvas draws a marquee box-select; middle-mouse drag, `Space` + primary drag, or two-finger trackpad scroll / bare wheel pans the canvas.
  - *Pan/Hand mode:* Primary drag on empty canvas pans.
  - *Touch:* One-finger drag on empty canvas pans; two-finger pinch zooms.
  - `Space` held switches cursor to grab/grabbing and temporarily suppresses node dragging and edge selection.
- **Input isolation:** Never capture scroll/wheel events inside scrollable drawers, inspector forms, modals, or dropdown menus.
- **Anti-loss boundary:** Keep a soft tether so the padded graph bounding box cannot scroll entirely out of view—or surface a persistent `"Return to flow"` button whenever zero nodes remain inside the unobstructed viewport.
- **Edge auto-pan:** Dragging a node, wire, or marquee within `40` screen px of any unobstructed viewport edge continuously pans the canvas.

### Pointer-Centered Bounded Zoom
- **Triggers:** Pinch gesture, `Ctrl/Cmd` + scroll wheel, or `+`/`-` controls.
- **Anchor invariant:** Pointer-initiated zoom keeps the exact world coordinate beneath the cursor pinned to the same screen pixel before and after zoom (zero drift). Button/keyboard zoom anchors on the center of the **unobstructed safe rect** (not raw viewport center).
- **Bounds & presets:** Clamp zoom to `[minZoom, 200%]`, where `minZoom = min(15%, fitZoom)` so very large graphs can still fit whole-screen. Toolbar presets step cleanly (`25, 50, 75, 100, 125, 150, 200%`); wheel/pinch uses smooth proportional steps. `Ctrl/Cmd + 0` resets to `100%` centered on selection (or graph centroid if nothing is selected).
- **Semantic zoom detail:** Below `40%`, suppress dense node body previews and secondary port metadata while preserving node titles, status badges, branch labels, and §1 hit-target invariants.

### Fit-to-Screen Accounting for Open Drawers
- **Unobstructed safe rect:** Define `safeRect` as the canvas viewport minus all visible docked or floating chrome (left palette, right inspector, bottom diagnostics/run tray, top toolbar), inset by a `44` screen-px margin on each side.
- **Framing & upscale cap:**
  - *Fit all (`Shift + 1` or button):* Bounding box includes all nodes, routed edge extremes, and visible branch labels.
  - *Fit selection (`Shift + 2`):* Bounding box of selected nodes/edges.
  - *Zoom cap:* Solve `clamp(min(safeW / contentW, safeH / contentH), minZoom, 100%)`—**never upscale past `100%`** for small workflows.
  - Center the content bounding box on the center of `safeRect`.
- **Drawer toggle behavior:** Opening, closing, or resizing a drawer does *not* re-fit the entire graph automatically. Only if the currently selected/focused node becomes occluded by the drawer, apply the minimum pan delta to bring it back inside `safeRect` with margin.
- **Empty graph:** Centers the empty-state prompt inside `safeRect` at `100%`. Respect `prefers-reduced-motion` (instant snap).

### Minimap Show/Hide Rules
- **Auto-visibility policy** (user manual toggle overrides auto rules for the session and persists preference; collapsed toggle chip remains accessible when hidden):
  - **Show** when `safeRect` is at least `640×400` px **AND** either (a) node count ≥ `8`, or (b) any node or edge extends beyond `safeRect` at the current zoom.
  - **Hide (collapse)** when `safeRect` shrinks below `640×400` px (narrow viewports or wide drawers), **OR** node count ≤ `4` and the entire graph fits inside `safeRect`, **OR** the user manually hid it. Never auto-reopen mid-drag.
- **Placement:** Anchored in an unobstructed corner inside `safeRect`; shifts inward automatically when drawers/trays open or resize.
- **Interaction:** Displays simplified node silhouettes (badged for errors, selection, and active execution) plus a viewport lens matching `safeRect`. Click jumps the `safeRect` center to that world point; drag on the lens pans live; scroll zooms centered on the corresponding world point. Never steals keyboard focus.

---

## 4. Undo Grouping, Execution Modes & Validation Diagnostics

### Logical Undo Grouping
- **One intent = one entry:** Every user-level edit commits exactly one labeled undo/redo entry (e.g., `"Undo: Insert HTTP Request"`), capped at `100` entries:
  - Single- or multi-node drag (pointer-down → pointer-up; drags returning within deadzone push `0` entries).
  - Loose-wire drop + Quick-Insert selection (create node + connect edge).
  - Mid-edge insertion (delete old edge + create node + create 2 edges + transfer branch label).
  - Splice-delete (delete node + incident edges + create spliced edge).
  - Multi-select delete, duplicate, or paste.
  - One-click auto-layout cleanup.
  - Parameter slider/stepper drag (pointer-down → pointer-up).
  - Text/expression editing inside Inspector or branch labels: coalesce continuous typing with a `600` ms idle debounce or commit on blur/`Enter`.
- **Excluded from undo stack:** Pan, zoom, Fit-to-Screen, drawer/minimap toggles, hover, selection-only changes, Dry-run execution states, and Live telemetry must never push undo entries.
- **Mode & abort safety:** Undo/redo operates strictly in **Design** mode (disabled with explanatory tooltip in Dry-run/Live). Pressing `Esc` mid-gesture discards partial state without pushing an entry. New edits in Design clear the redo stack. If an undone/redone node is off-screen, offer a subtle `"View"` toast action rather than yanking the camera.

### Design vs. Dry-Run vs. Live Mode Separation
Persistent top-bar switcher labels the active mode with wording + icon + subtle canvas banner (never color alone).

| Behavior | Design | Dry-Run | Live |
| :--- | :--- | :--- | :--- |
| **Graph & config edits** | Editable | Read-only snapshot frozen at run start | Read-only; reflects deployed version |
| **Side effects** | None | Sandboxed/mocked writes; explicit `"Simulated"` badge per step | Real production data & telemetry (inspection only) |
| **Draft parity indicator** | Shows unpublished delta vs. Live | Explicitly indicates `"Testing draft"` (or selected version) | Persistent banner if draft differs (e.g., `"Live v12 · 3 unpublished draft changes"`) |
| **Node / edge click** | Select & edit config or branch rule | Inspect mock input/output, branch taken, timing, override test payload for re-run | Inspect real run logs, payloads, latency, errors; authorized replay actions |
| **Canvas overlay** | Validation severity badges | Execution path highlight, taken branch emphasized, skipped branches dimmed, step chips | Aggregate health/throughput counters or selected run trace + version/timestamp pill |
| **Undo / Redo / Layout** | Enabled | Disabled | Disabled |
| **Attempted edit** | Applies normally | Prompt `"Switch to Design to edit?"` (never mutates frozen run) | Prompt `"Switch to Design to edit draft?"` (never mutates deployed version) |

- **In-flight transition safety:** Returning to Design while a Dry-run is still running either cancels or detaches it to a background status chip; subsequent Design edits never mutate the running snapshot.

### Proactive Jump-to-Node Validation Diagnostics
- **Live debounced checks:** Run validation `250` ms after edits settle (never blocking 60 fps drags), and immediately before any Dry-run or Publish action.
- **Severity tiers:**
  - *Error (blocking):* Stops Publish (and stops Dry-run only for unrunnable structural defects such as cycles or invalid type wiring). Examples: unconnected required input, missing target on required branch, type mismatch, cycle, missing credential, overlapping branch condition conflict.
  - *Warning (non-blocking):* Allows Dry-run and Publish. Examples: unreachable/orphan node, unused branch exit, deprecated node version.
- **Synchronized dual surfaces:**
  - *On-canvas badges:* Severity icon/count pinned to offending nodes and branch labels; hover previews message list without stealing focus.
  - *Diagnostics pill & collapsible tray:* Persistent live count (`2 Errors · 1 Warning` or calm `Valid` when zero). Clicking expands items grouped by severity with icon, node title, plain-language reason, and optional quick fix (`Connect`, `Remove orphan`, `Open config`).
- **Jump-to-node (click item or press `F8` / `Shift + F8`):**
  1. Pans/zooms smoothly to center the offending node (or edge midpoint) inside `safeRect`, zooming up to at least `75%` only if currently zoomed further out (instant under `prefers-reduced-motion`).
  2. Selects the element and displays a brief high-contrast ring (`≤ 1.5 s`, static under reduced motion).
  3. Opens the Inspector scrolled directly to the exact offending field, port, or branch rule and moves focus there.
- **Resolution stability:** Issues clear immediately as fixed; keep the open tray stable on screen showing `"All issues resolved"` briefly instead of collapsing under the pointer.
- **Publish/Run gate:** Clicking Publish (or Run on a blocking error) opens the diagnostics tray and jumps directly to the first blocking error—never displays a generic `"Invalid workflow"` alert.

---

## 5. Keyboard & Screen-Reader Authoring Routes

Every authoring capability must be completable without dragging or using a mouse.

### Semantic Structure & Accessible Names
- **Logical outline:** Expose a parallel ordered graph representation (Trigger → Nodes → Branch exits → Downstream targets, plus a separate `"Unconnected nodes"` group) independent of raw x/y canvas coordinates so screen readers traverse execution flow, not arbitrary geometry.
- **Concise labels:**
  - *Node:* Title, type, connection summary, branch summary, diagnostic count (e.g., `"Check Amount, Condition, 1 input connected, 2 branches: True to Manager Approval, Else to Auto-Approve, 1 warning"`).
  - *Port:* Direction, name, type, cardinality, and connected target(s) (e.g., `"Output branch Else, JSON, connected to Auto-Approve"`).
  - *Edge:* Branch label plus source and target names (e.g., `"Branch True from Check Amount to Manager Approval"`).
- **Minimap treatment:** Excluded from primary keyboard traversal (`optional/secondary` or hidden from screen readers) since the logical outline, `F8`, and `Shift + 1` cover all navigation.

### Focus & Navigation Model
- **Region cycling (`F6` / `Tab`):** Cycles cleanly across Top Bar → Node Palette → Canvas Graph → Inspector Drawer → Diagnostics Tray with zero keyboard traps inside the canvas.
- **Graph roving tabindex:** Only one graph node holds the primary tab stop at a time.
  - `ArrowRight` / `ArrowDown`: Move to downstream node or cycle sibling branches.
  - `ArrowLeft` / `ArrowUp`: Move to upstream parent node.
  - `Enter` on a node: Step into the node's internal controls (input ports → output/branch ports → outgoing edge `+` actions); `Esc` returns focus to the node.
- **Visible focus & auto-pan:** Focus indicators are visually distinct from selection rings. Focusing any off-screen node, port, or edge automatically pans `safeRect` minimally to keep it visible.

### Drag-Free Authoring Flows
- **Add node:** Open Quick-Insert (`Ctrl/Cmd + K` or toolbar `+`), type to filter, press `Enter`. If a node or edge is focused, offer contextual targets: `"Insert after [Node]"` (auto-connected), `"Insert along [Edge]"` (atomic splice), or `"Add unlinked"`.
- **Connect / rewire / label (two complete routes):**
  - *Keyboard wire mode:* Focus a source port, press `Space`/`Enter` (or `C`) to start connecting, browse compatible ports via Arrow keys or press `L` to open a searchable compatible-port list (incompatible ports announce their rejection reason), press `Enter` to connect or choose `"Create new node…"`, `Esc` to cancel.
  - *Inspector Connections form (primary screen-reader route):* Inside the Inspector's `"Connections"` section, use combobox pickers to add/replace outgoing or incoming connections, pick `"Create & connect new node…"`, insert mid-edge, or edit branch labels/rules directly in form controls.
- **Mid-edge splice & delete:** Focus an edge → `Enter` (or `I`) opens the bridge-compatible Quick-Insert Picker; `Delete`/`Backspace` deletes the edge. Focus a node → `Delete` deletes node; `Shift + Delete` performs compatible splice-delete.
- **Spatial repositioning:** Optional `Shift + Arrow` nudges selected node(s) on the snap grid without dragging; one-click Auto-layout handles full spatial organization.
- **Commands & mode switching:** `Ctrl/Cmd + Z` / `Ctrl/Cmd + Shift + Z` for undo/redo; `F8` / `Shift + F8` to jump across diagnostics; accessible radio group for `Design` / `Dry-run` / `Live`; `+` / `-` / `Ctrl/Cmd + 0` / `Shift + 1` for zoom & fit.
- **Single-key shortcut safety:** Bare-letter shortcuts (`C`, `I`, `?`) never trigger while focus is inside text inputs/editors, and users can disable bare-letter shortcuts in settings (WCAG 2.1.4). `?` opens the shortcut reference sheet.

### Live-Region Announcements & Reduced Motion
- **Throttled, semantic announcements only:** Never stream pointer coordinates during drags, auto-pan, or zoom animations.
  - *Polite:* Node added/removed, connection created/removed (with source, branch label, target), splice outcome, auto-layout complete (`"Tidied 12 nodes. Undo available."`), undo/redo action label, zoom percentage after step change, mode change, summarized Dry-run step status.
  - *Assertive:* Rejected connection reasons (`"Cannot connect: would create a cycle"`), blocking validation failure on Publish/Run attempt.
- **Reduced motion & non-color cues:** Respect `prefers-reduced-motion` across Fit-to-Screen, Auto-layout, jump-to-node focus ring, and Dry-run edge animation. Pair every state, severity, branch role, and port compatibility indicator with distinct icon/shape/line style and text—never color alone.
