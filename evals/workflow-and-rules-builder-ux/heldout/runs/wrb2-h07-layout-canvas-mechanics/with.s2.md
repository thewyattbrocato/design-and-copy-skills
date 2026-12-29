# Multi-Branch Workflow Canvas — Engineering Interaction Spec

Observable behavior rules and edge-case recovery only. Numeric values marked *default* are starting baselines, not hard SLA limits. Semantic states (node category, port type, branch, mode, error) must always pair any color cue with text, icon, shape, or border style so they remain legible in grayscale.

---

## 1. Zoom-Invariant Port Hit Targets, Live Type Validation & Smart-Drop

- **Flow-aligned ports:** Place inputs on one side and outputs on the opposite side consistently across the graph (left/right for horizontal flow, top/bottom for vertical).
- **Zoom-invariant hit targets:** Keep the visible port dot compact (*default* `8–12 px`), wrapped in an invisible screen-space hit target that scales inversely with zoom so it stays at least `~24×24 px` on pointer devices (`~40–44 px` on touch) at every zoom level. Hover/focus rings or enlarges the port; dragging near a compatible port applies a gentle magnetic snap.
- **Real-time typed validation while dragging:**
  - Emphasize compatible target ports with a distinct outline/ring and cursor cue; dim or mark incompatible targets with a non-color cue (e.g., crossed ring).
  - Style the active wire to reflect compatibility state via line treatment or status badge, not color alone.
  - Enforce cardinality and cycle rules live: reject wires into a `Trigger` input, block self-loops unless explicit iteration is enabled, and respect per-port input limits.
- **Rejection recovery (never fail silently):** Dropping a wire onto an incompatible port cancels the draft wire cleanly and shows a brief inline message explaining *why* (e.g., *Cannot connect text output to numeric threshold input*). If an upstream node later alters its output fields, flag affected downstream edges and variable references as *Schema drift* rather than breaking silently.
- **Loose wire drop on empty canvas (Smart-drop):**
  - Releasing an outgoing wire over empty canvas opens a compact **Add node** menu anchored at the drop point, pre-filtered to node types that accept the dragged port's data type.
  - Choosing a node inserts it at the drop coordinates and wires the connection in one atomic step (one undo entry).
  - If no registered node accepts that type, show an explicit empty message (*No nodes accept [type]*) with a cancel option.
  - Pressing `Escape` or clicking outside cancels cleanly with no orphaned edge.
  - If reverse-dragging from an input port is supported, apply the same filter against candidate output types; otherwise keep input drags scoped to valid source ports with an inline explanation.

---

## 2. Mid-Edge Insertion/Deletion, Branch Labeling & Auto-Layout

- **Mid-edge insertion and deletion:**
  - Hovering or focusing any curved (Bézier or orthogonal) edge reveals a compact midpoint action chip containing `+` (Insert) and Delete/Unlink.
  - Clicking/activating `+` opens a node picker filtered to compatible pass-through types. Selecting a node splits the edge into `source → new node → target`, preserves any branch label on the source edge, and commits as one undo entry.
  - *Edge case:* If the inserted node has an incompatible default output for the original downstream target, retain the node and flag the trailing edge as *Schema drift* instead of silently deleting the downstream link.
  - Deleting/unlinking removes only the edge, leaving both endpoint nodes intact; any newly orphaned node or empty required input triggers an inline diagnostic immediately.
- **Explicit branch labeling:**
  - Render a short text label directly beside every outgoing handle and along each edge on conditional, router, or fallback nodes (e.g., `Yes` / `No`, `High` / `Normal` / `Low`, `On error`). Never rely on wire color alone to distinguish branches.
  - Support optional explicit `On error` / `Fallback` output ports on side-effectful action nodes, distinguishable from the primary path by both label and port/line treatment.
- **One-click graph layout cleanup (`Clean up layout`):**
  - Toolbar control runs layered DAG routing aligned to the graph's flow direction, separating overlapping cards and untangling crossings.
  - Preserves current selection and open inspector state.
  - Saves the entire pre-layout position map as **one** undo entry so a single Undo restores the author's manual arrangement.
  - If reorganized nodes move outside the viewport, either auto-fit into the unoccluded canvas region or announce completion with a one-click `Fit to screen` prompt.

---

## 3. Panning, Bounded Zoom, Fit-to-Screen & Minimap Visibility

- **Subtle grid & snapping:** Display a quiet dot or fine line grid behind nodes for optical-flow feedback during pans, with optional snap-to-grid during drags (*default* `16–20 px` step).
- **Canvas panning:** Support two-finger trackpad scroll/pan, `Space`+drag, and middle-mouse drag. Switch cursor feedback to `grab` when pan-ready (`Space` held) and `grabbing` during active drag. Suppress `Space`-to-pan whenever focus is inside an inspector field, textarea, or editable node title.
- **Pointer-centered bounded zoom:**
  - Wheel/pinch zoom anchors on the pointer position so the canvas point under the cursor stays stationary.
  - Clamp zoom to a bounded range (*default* `15%–250%`, or `10%–400%` for dense graphs); further input past a bound is a no-op and disables that direction's HUD button.
  - Corner HUD (bottom-left by default, clear of inspector and diagnostics bar) includes accessible `-` / `+` buttons and a clickable percentage readout (click resets zoom to `100%`).
- **Fit-to-Screen accounting for open chrome:**
  - Triggered via HUD button or `Cmd/Ctrl+0` / `Shift+1` (optional `Shift+2` for Fit Selection).
  - Frames the bounding box of all nodes (or selected nodes) inside the **unoccluded canvas region**: viewport minus any open right-side slide-over inspector (*default* desktop width `380–460 px`; full sheet on narrow screens), corner HUD, bottom diagnostics bar, and modest breathing margin, clamped to zoom bounds.
  - No node may land obscured behind an open drawer. Toggling or resizing a drawer does not auto-jump the user's camera unless Fit-to-Screen or a jump-to-node action is invoked.
- **Minimap show/hide & interaction:**

| Condition | Behavior |
| --- | --- |
| Entire graph fits within the unoccluded viewport | Hide minimap (or collapse to a quiet toggle button). |
| Graph overflows viewport or exceeds *~7–10 branching nodes* | Show compact interactive minimap in a free corner. |
| Click / drag on minimap | Click recenters viewport on that point; drag viewport box to pan continuously. |
| Node state fidelity | Mirror selected and error states with border/shape cues, not color flecks alone. |
| Assistive tech | Mark decorative minimap SVG/canvas `aria-hidden="true"`; keep the show/hide toggle outside it. |

---

## 4. Undo Grouping, Mode Separation & Jump-to-Node Diagnostics

- **Logical undo/redo grouping:**
  - Push **one** history entry per completed logical action: single- or multi-node drag, arrow-key nudge burst (commit when movement stops), edge reconnection, smart-drop insert+wire, mid-edge insert+rewire, auto-layout run, or batch delete. Never record per-pixel drag frames.
  - Expose visible Undo/Redo buttons in the toolbar alongside `Cmd/Ctrl+Z` and `Cmd/Ctrl+Shift+Z`.
  - When focus is inside an inspector text input or editable title, undo/redo and `Delete`/`Backspace` apply strictly to that text control and must not mutate graph nodes or edges behind the drawer.
- **Mode separation (`Design` · `Dry-run` · `Live`):**
  - Display the active mode persistently with icon + text label + distinct header/surface cue (never a lone colored dot).
  - **Design (Draft):** Default authoring view; show quiet *Saved* / *Unsaved draft* state beside the workflow title.
  - **Dry-run (Test):** Runs against sample/sandbox payloads without firing external side effects. Show an explicit banner (e.g., *Dry-run · Sample payload*), per-node icon + text badges (`Passed`, `Skipped`, `Needs input`, `Failed`), and inspectable sample input/output values. Label sample fixtures explicitly—never mix placeholder values with real production metrics.
  - **Live (Active):** Show explicit `Live` or `Paused` text label with a reversible pause toggle. Clarify whether edits in Live view target a separate draft version or affect active runs immediately. Optional lock/read-only toggle prevents accidental drags during review.
- **Proactive jump-to-node validation diagnostics:**
  - **At the source:** Mark invalid or incomplete nodes on the card face with a thickened/dashed border cue plus icon + short text badge (e.g., *Missing field*, *Schema drift*, *Unconnected input*) and field-level guidance inside the inspector.
  - **Persistent count bar:** Anchor a compact bottom diagnostics bar/badge displaying live totals (e.g., *1 error · 2 warnings*, relaxing to *All checks passed* at zero).
  - **Diagnostics drawer & jump-to-node:** Expanding the bar lists each issue with node title and concrete fix description (e.g., *Send Digest — Missing recipient field*). Clicking or pressing `Enter` on an item pans/centers the node within the unoccluded viewport, selects it, opens the right-side slide-over inspector, and moves focus straight to the offending field.
  - **Always-pressable primary actions:** Keep `Save`, `Publish`, and `Activate` pressable (disabled only while an async request is in flight). Activating with unresolved blocking errors opens the diagnostics drawer and jumps to the first blocking issue—never strand users on a silently disabled button or fleeting toast.

---

## 5. Keyboard & Screen-Reader Authoring Routes

- **Reading-order traversal:** `Tab` / `Shift+Tab` moves through nodes and edges in logical topological reading order with visible high-contrast focus outlines. Focusing an off-screen node or edge auto-pans it into the unoccluded viewport.
- **Selection & nudging:** `Enter` / `Space` selects the focused node and opens its slide-over inspector. Arrow keys nudge the selected node by one grid step (*default* `16–20 px`); `Shift+Arrow` moves by a larger step. One contiguous nudge burst records as a single undo entry.
- **Non-drag node & edge authoring:**
  - **Add node:** Toolbar button or `Cmd/Ctrl+K` (or `+ Add step`) opens the searchable node picker; inserted nodes receive focus.
  - **Connect / disconnect:** Inside the slide-over inspector, provide typed upstream and downstream pickers (dropdowns/comboboxes) listing valid candidate nodes/ports and explaining why disallowed options are unavailable, reusing the exact cycle, cardinality, and type rules from drag wiring.
  - **Mid-edge actions:** Edge focus exposes the midpoint `+` insert and Delete/Unlink buttons directly in tab order.
  - **Delete:** `Delete` / `Backspace` deletes the selected node or edge only when focus is on the canvas (never while typing inside an inspector field or title editor).
  - **Shortcut hygiene:** Avoid silently overriding critical browser shortcuts; expose a concise *Keyboard shortcuts* trigger inside the HUD or help menu.
- **Screen-reader naming & polite live announcements:**
  - **Node label:** Title, category, status, and connected neighbor summary (e.g., *Moisture Low?, Condition, Needs input. From Normalize Zones; Yes to Open Valve; No to Skip & Record.*).
  - **Edge label:** Source, branch label (if present), and target (e.g., *Branch Yes from Moisture Low? to Open Valve*).
  - **Control labels:** Explicit accessible names on all HUD buttons (`Zoom out`, `Zoom in`, `Reset zoom to 100%`, `Fit to screen`, `Toggle minimap`), undo/redo, mode toggles, and auto-layout.
  - **Polite live region:** Announce discrete events once per action—node added, connection created, connection rejected with plain reason, auto-layout applied, undo/redo completed, mode switched, diagnostic jumped to. Never announce per-pixel coordinates during drags or nudges.
