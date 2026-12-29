# Interaction Spec: Node-Based Workflow Builder

Behavioral rules and edge-case recovery only. Visual defaults noted as starting values (e.g., hit targets, zoom bounds, minimap thresholds) should be tuned against real graph density and design tokens. Every semantic state (category, compatibility, branch, mode, error) must pair any color cue with text, icon, shape, or border style.

---

## 1. Port Hit Targets, Drag-to-Connect Validation & Blank-Canvas Drop

### Port placement & hit targets
- **Consistent flow direction:** Place input ports on the flow-entry side and output ports on the flow-exit side uniformly across the graph (e.g., left-to-right or top-to-bottom). Label every branching output (`True`/`False`, switch cases, `On error`) directly beside its port.
- **Zoom-invariant hit zones:** Keep the visible port dot modest (~8–12px), wrapped in an invisible **screen-space** interactive target of at least ~24×24px on pointer devices (~40–44px on touch). Scale the invisible target inversely with canvas zoom so zoomed-out graphs never shrink ports into unclickable specks.
- **Hover, focus & magnetic snap:** Visually enlarge or ring a port on hover/focus. During an active wire drag, apply a gentle magnetic snap radius only toward **compatible** target ports; never snap onto incompatible ports.

### Live drag-to-connect validation
- **Mid-drag port states:** Immediately upon starting a drag from a port, emphasize compatible candidate targets (distinct outline/ring + cursor/shape cue) and dim or mark incompatible ports (e.g., crossed ring + reduced opacity). Reflect compatibility status directly on the active wire style—never via red/green alone.
- **Structural & type rules:**
  - Block connections into a `Trigger` input.
  - Block self-loops and cycles unless the node/port explicitly represents an iteration or loop construct.
  - Enforce input cardinality limits (single-wire vs fan-in merge) and output data-type compatibility. If connecting to an occupied single-input port is allowed, preview replacement explicitly; otherwise mark it incompatible.
- **No silent rejections:** Dropping on an incompatible port aborts the wire, restores prior connections, shows a brief persistent-enough inline message stating the exact reason (e.g., *Cannot connect text output to numeric threshold input*), and announces the rejection to screen readers.
- **Upstream schema drift:** When an upstream node changes or removes output fields, preserve existing edges and flag affected downstream references inline as schema-drift warnings/errors rather than silently unlinking or erasing expressions.

### Dropping a wire on blank canvas (smart-drop)
- **Outgoing wire → empty canvas:** Open a compact, pre-filtered **Add node** menu anchored at the drop coordinates (clamped so it never clips off-screen or behind open panels). List only node types that accept the source port's data type, with a search input auto-focused.
- **Commit vs cancel:**
  - Choosing a node inserts it at the drop position (snapped if grid snap is active), auto-wires the edge, selects the new node, and records the whole sequence as **one** undoable step.
  - Pressing `Escape` or clicking outside closes the menu and discards the pending wire cleanly with zero side effects.
- **Incoming wire dragged backwards → empty canvas:** Either mirror the smart-drop menu filtered to compatible *output* types (excluding Triggers where inappropriate), or disallow reverse-dragging with an explicit hint—pick one policy consistently across all nodes.

---

## 2. Edge Insertion, Deletion & Graph Cleanup

### Edge affordances & midpoint insertion
- **Routing & labels:** Draw smooth, legible curves (Bézier or orthogonal) with clearance around cards and explicit labels on conditional outputs.
- **Midpoint action chip:** Hovering or focusing an edge reveals a compact midpoint chip with `+` (insert step) and `Delete`/`Unlink` controls. Keep the chip visually calm at rest so dense graphs stay readable.
- **Insert workflow (`+`):**
  1. Opens a node picker anchored at the midpoint, pre-filtered to node types compatible with both upstream output and downstream input.
  2. Selecting a node splits the original edge, inserts the node, rewires `source → new → target` (preserving any branch label on `source → new`), and resolves immediate node overlap if needed.
  3. Commits as **one** undoable step; canceling (`Escape` / outside click) leaves the original edge untouched.

### Deletion, reconnection & cleanup
- **Edge deletion:** Available from the midpoint chip, the inspector's link list, or `Delete`/`Backspace` when an edge is selected/focused. Always guard `Delete`/`Backspace` so pressing them inside an inspector input, dropdown, or inline title editor never deletes canvas items.
- **Node deletion:** Removes the deleted node and its incident edges cleanly (no dangling wires). **Do not** silently cascade-delete downstream nodes; instead flag any downstream node references that lost an upstream variable so the author can rewire or remove them deliberately.
- **Reconnecting an existing edge:** Dragging a connected endpoint detaches visually and re-runs live validation.
  - Pressing `Escape` cancels and restores the original connection.
  - Dropping on a valid new port rewires as one undo entry.
  - Dropping an existing edge endpoint on blank canvas deletes/unlinks that edge (with Undo available), distinct from dragging a *new* wire from a port (which opens smart-drop).
- **One-click auto-layout (`Clean up layout`):** Applies layered DAG layout aligned to the graph's flow direction to remove overlaps and reduce crossings. Always capture pre-layout coordinates into **one** undo entry so a single Undo restores the user's manual arrangement. Support optional grid snapping (starting step ~16–20px) during manual drags.

---

## 3. Canvas Pan/Zoom Navigation, Fit-to-Screen & Minimap

### Grounding & pan/zoom mechanics
- **Spatial grounding:** Render a subtle dot or fine line grid moving in lockstep with pan/zoom so panning provides immediate optical-flow feedback.
- **Pan controls & cursor cues:** Support two-finger trackpad scroll/pan, `Space`+drag, and middle-mouse drag. Switch the cursor between `grab` and `grabbing` during canvas pans so users can tell panning the plane apart from dragging a node. Do not hijack scroll events when the pointer is over an open inspector, dropdown, or diagnostics drawer.
- **Pointer-centered, bounded zoom:** Zoom toward the cursor position so the content under the pointer stays anchored. Clamp zoom within safe bounds (starting default: `15%–250%` or `10%–400%` depending on typical graph density).

### View-controls HUD & Fit-to-Screen
- **Persistent corner HUD:** Anchor controls in a free corner (typically bottom-left, clear of the right-side inspector and bottom diagnostics bar):
  - Zoom out (`−`) and zoom in (`+`) buttons with accessible names
  - Current zoom readout (e.g., `100%`; activating resets zoom to `100%`)
  - `Fit to screen` button (`Cmd/Ctrl+0` or `Shift+1`; optional `Shift+2` for fit selection)
  - Optional read-only lock toggle when inspecting live runs
- **Unoccluded Fit-to-Screen calculation:** Frame the graph's bounding box (or selected nodes for fit-selection) inside the **unoccluded viewport rectangle**—explicitly subtracting any open right-side inspector, bottom diagnostics bar, and corner HUD bounds, plus breathing margin—so no node lands tucked behind chrome. Cap zoom-in on very small graphs (e.g., at `100%`) so a single node does not blow up across the whole screen.

### Minimap show/hide & interaction rules
- **Visibility threshold:** Auto-show the minimap when the graph overflows the unoccluded viewport **or** exceeds roughly 7–10 nodes with branching. Auto-hide it whenever the entire graph fits comfortably inside the viewport. Provide a manual collapse/expand toggle whenever auto-shown.
- **Direct manipulation:** Clicking a point on the minimap recenters the viewport there; dragging the viewport rectangle pans continuously.
- **Semantic markers:** Mirror key node states (selected, error) via border weight/style or markers—not tiny color dots alone.
- **Assistive tech isolation:** Mark decorative minimap SVG/canvas geometry `aria-hidden="true"`, keeping only the external collapse/expand toggle button focusable.

---

## 4. Undo/Redo Granularity, Dry-Run vs Live Mode & Validation Diagnostics

### Undo/redo granularity
- **One entry per logical edit:** Group these into single undoable/redoable history entries:
  - Entire single- or multi-node drag (pointer-down to pointer-up—never per mousemove pixel)
  - Arrow-key nudge burst (coalesced until movement pauses or focus leaves)
  - Smart-drop add + auto-wire, midpoint insert, edge reconnect, or edge/node delete
  - Auto-layout run (restoring full pre-layout node coordinates)
  - Inspector field commit (on blur/commit or debounced pause, not disruptive per-keystroke fragments)
- **Controls & scope:** Expose toolbar Undo/Redo buttons alongside `Cmd/Ctrl+Z` and `Cmd/Ctrl+Shift+Z` (`Ctrl+Y` on Windows), disabled only when the stack is empty. Exclude ephemeral view state (pan, zoom, hover, minimap toggle, inspector open/close) from undo history.

### Mode separation (Design vs Test/Dry-run vs Live)
Always show the active mode via explicit text label, icon, and distinct chrome cue—never a glowing dot or color tint alone.

| Mode | Side effects | Required cues & behavior |
| --- | --- | --- |
| **Design (Draft)** | None | Default editing mode. Display quiet saved vs unsaved draft status beside the workflow title. |
| **Test (Dry-run)** | **None** (sample/sandbox payload only) | Label strip explicitly (e.g., `Dry-run · Sample payload`). Run against the current draft state. Display per-node result (`Passed`, `Skipped`, `Needs input`, `Failed`) with icon + text + border change and expose sample input/output values for variable checks. Never mix placeholder samples with live execution counts. |
| **Live (Active)** | Real executions | Show an explicit `Live` / `Paused` toggle with text labels; pausing is reversible. When editing a live workflow, state clearly whether edits save into a draft version or alter active executions immediately. |

- **Contextual configuration:** Open node settings in a persistent right-side slide-over inspector (~380–460px desktop; full sheet on narrow viewports) so upstream node labels, branch names, and dry-run badges stay visible. Avoid centered blocking modals.

### Proactive validation & diagnostics
- **Inline source marking:** Flag incomplete or invalid nodes directly on the card face with a persistent badge (icon + short text, e.g., `Missing field`, `Schema mismatch`) plus distinct border style, paired with field-level guidance inside the inspector.
- **Persistent count bar:** Anchor a compact error-count trigger / bottom console bar showing exact counts (e.g., `2 errors · 1 warning`). Calm it to a collapsed neutral state (`All checks passed`) when zero issues remain.
- **Diagnostics drawer & jump-to-item:** List each issue as an actionable row naming the exact node/edge and defect (e.g., *Open Valve — Missing zone ID*). Clicking or pressing `Enter` on a row smoothly pans and centers the target in the **unoccluded** viewport, selects it, opens the inspector, and moves focus directly to the offending field.
- **Never silently disable primary actions:** Keep `Save`, `Publish`, and `Activate` pressable whenever no request is in flight. If blocking issues exist on press, open the diagnostics drawer and jump focus straight to the first blocking issue.
- **Failure branches:** For side-effectful action nodes in multi-branch flows, support an explicit optional `On error` / `Fallback` output edge rather than hiding retry/failure policy strictly inside global settings.

---

## 5. Keyboard & Screen-Reader Accessibility (No-Drag Parity)

### Traversal, focus & nudging
- **Logical focus order:** Make nodes and edges focusable in logical reading/execution order (`Tab` / `Shift+Tab`) with high-contrast visible focus outlines.
- **Auto-pan on focus:** Whenever focus moves to an off-screen or chrome-occluded node, edge, or midpoint control, automatically pan the viewport so the focused element sits comfortably inside the unoccluded canvas.
- **Selection & nudging:** Pressing `Enter` or `Space` on a focused node selects it and opens its slide-over inspector. Arrow keys nudge a selected node by a fine step; `Shift+Arrow` nudges by one grid step; commit one grouped undo entry once movement stops.

### Complete non-drag authoring & wiring parity
Every mouse-drag interaction requires a direct keyboard equivalent:
- **Add nodes:** Toolbar `+ Add step` button and command shortcut (`Cmd/Ctrl+K`).
- **Connect, reconnect & disconnect:** Inside the slide-over inspector, provide upstream/downstream connection pickers listing only valid candidate nodes/ports (matching the same validation rules as drag-to-connect, with clear inline reasons when a candidate is unavailable) plus explicit unlink buttons.
- **Insert & delete edges:** Midpoint `+` and `Delete`/`Unlink` buttons reachable via edge focus; `Delete`/`Backspace` deletes the selected node/edge outside text-editing contexts.
- **Canvas & workflow actions:** Keyboard access to Zoom in/out/reset, `Fit to screen`, `Undo`/`Redo`, `Auto-layout`, mode switch, and diagnostics drawer row jumps.

### Screen-reader naming, live announcements & shortcut discipline
- **Descriptive labels:**
  - **Nodes:** Include title, category tag, status (configured vs error/warning summary), and concise connected-neighbor context.
  - **Edges:** Include `source node (branch/port label) to target node (port label)`.
  - **Controls:** Give explicit accessible names to every icon button (HUD zoom/fit, midpoint `+`/delete, port handles, minimap toggle). Keep decorative grid and minimap layers `aria-hidden="true"`.
- **Polite live-region announcements:** Announce discrete state changes—node added, wire connected, connection rejected *with reason*, edge inserted/deleted, auto-layout applied, undo/redo executed, dry-run completion/status, and diagnostic jump target—without spamming per-pixel coordinates during drags or arrow-key nudges.
- **Shortcut discipline:** Avoid silently overriding critical browser shortcuts. Provide a concise keyboard-shortcuts dialog trigger from the HUD or toolbar.

---

### Quick verification check before ship
- Can a user author, connect, branch, validate, dry-run, and undo a multi-branch workflow **without touching a mouse**?
- Does clicking `Activate` with an unresolved error immediately pan to and focus the broken field?
- In grayscale, can a reviewer still distinguish node categories, selected vs error borders, compatible vs incompatible ports, branch labels, and `Design`/`Test`/`Live` modes?
