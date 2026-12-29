**Ranking rationale:** Defects are ordered by severity of task blockage and risk of silent failure—first issues that break core wiring or strand users during activation, then issues that collapse legibility and editing context at 14-node scale, then viewport-recovery traps, and finally spatial-alignment friction.

---

### 1. Critical (P0) — 4×4px untyped ports with silent wire drops
**Spec item:** Ports are 4×4px grey dots with no hover expansion or data-type rules; dragging a raw CSV string output into a numeric threshold input drops the wire silently.

**What's broken:**
- A 4×4px target is nearly unclickable at 100% zoom and vanishes into sub-pixel specks when zoomed out.
- Lack of live type validation lets users attempt invalid ETL connections (e.g., raw CSV string → numeric threshold).
- Silently deleting the dropped wire provides zero feedback—users cannot tell whether the drop missed the target, hit a type mismatch, or triggered a bug.

**Concrete fix:**
- **Flow-aligned, zoom-invariant hit targets:** Keep visible port dots crisp (8–12px), aligned consistently with flow direction (inputs on left, outputs on right—or top/bottom if vertical). Wrap each port in an invisible **screen-space** hit zone of at least ~24×24px for pointers (~40–44px for touch) that scales inversely with zoom so zoomed-out graphs remain clickable. Enlarge/ring the port on hover and focus, and add a subtle magnetic snap radius while dragging toward compatible ports.
- **Explicit labels and non-color type cues:** Label port names/data types (and outgoing branch names on conditional nodes) so type compatibility never relies on dot color alone.
- **Live typed validation during drag:** Visually emphasize compatible targets (outline ring/cursor/shape cue) and dim or mark incompatible ones (e.g., crossed ring or reduced opacity—not green vs. red alone). Enforce cardinality and cycle rules (e.g., disallow wiring into a source/trigger input or unintended self-loops), and flag downstream schema drift if an upstream node's output fields change rather than breaking references silently.
- **Plain-language rejection (never silent):** When a user drops onto an incompatible port, display a persistent brief inline reason near the target (e.g., *Cannot connect CSV string output to numeric threshold input*) and announce it via a polite ARIA live region.
- **Smart-drop, edge insertion, and keyboard wiring:** Dropping an outgoing wire onto empty canvas opens a pre-filtered **Add node** menu at the drop point listing only type-compatible nodes (`Escape` cancels). On edge hover/focus, reveal a midpoint action chip with `+` (insert and rewire cleanly) and delete/unlink. Expose upstream/downstream connection pickers inside the node inspector so wiring never requires mouse drag.

---

### 2. Critical (P0) — Anonymous 3-second toast on `Activate`
**Spec item:** Clicking `Activate` on a 14-node pipeline with an unconfigured node shows a 3-second toast reading `Fix errors before activating`, with no node name or link.

**What's broken:**
- Forces a manual hunt across all 14 nodes to find the incomplete one.
- Disappears after 3 seconds, erasing both the error state and what triggered the block.
- Leaves the user knowing *something* is wrong without knowing *which* node or *which* field to fix.

**Concrete fix:**
- **Keep `Activate` pressable** (disable only while a request is in flight). Clicking it with unresolved issues opens the diagnostics drawer and focuses the first blocking error.
- **Inline node error marking:** Flag unconfigured or invalid nodes directly on the card face with a persistent badge (icon + short text such as `Needs config` or `Missing field`, plus a dashed/thickened border—never color tint alone) and show inline field guidance in the inspector.
- **Persistent error-count trigger:** Anchor a compact bottom console bar or badge showing the exact count (e.g., `1 error` or `1 error · 2 warnings`). When resolved, calm it down to `All checks passed` (or a collapsed neutral bar).
- **Diagnostics drawer with jump-to-node:** List every blocking issue as an actionable row naming the exact node and problem (e.g., *Load step — Missing credentials*). Clicking or pressing `Enter` smoothly pans and centers the canvas on that node inside the unoccluded viewport, selects it, opens its inspector focused on the offending field, and announces the jump via an ARIA live region.

---

### 3. High (P1) — All 10 configuration inputs embedded on every node card
**Spec item:** Every card renders credentials dropdown, SQL textarea, batch size, retry count, timeout, schedule, tags, owner, alerts, and notes directly on the canvas face.

**What's broken:**
- A 14-node pipeline puts 140 live form controls onto the canvas at once, destroying topology scanning and forcing constant pan/zoom to trace data flow.
- Dense inline controls trigger accidental edits and risk deleting a node if `Delete`/`Backspace` fires without strict focus guarding.
- Breaks keyboard reading order across the graph by trapping `Tab` traversal inside dozens of form fields before reaching the next node.

**Concrete fix:**
- **Compact, glanceable node cards:** Restrict the card face to four elements:
  1. Category header (icon + short text label such as `Extract`, `Transform`, `Load`, `Condition` + editable node title)
  2. Status badge (`Configured` / `Needs config` / `Error`, using icon + text + border change)
  3. 1–2 short summary lines of active settings (e.g., target table or batch size)
  4. Labeled input/output ports
- **Clear non-color visual states:** Distinguish `default`, `hover`, `selected` (crisp high-contrast ring), and `error` (dashed/thickened border + badge) using border weight/style, shadow, and text—never tint alone.
- **Move all 10 inputs into the contextual inspector** (see item 4), grouped logically (e.g., connection & SQL primary, execution/retry/timeout secondary, schedule/tags/owner/alerts/notes collapsible). Keep `Delete`/`Backspace` scoped so pressing them inside any inspector text field never removes the node.
- **Keyboard node traversal:** Make cards and edges focusable in logical order via `Tab`/`Shift+Tab` with visible focus outlines, auto-panning off-screen nodes into view.

---

### 4. High (P1) — Centered blocking modal for `Edit Advanced`
**Spec item:** Clicking `Edit Advanced` opens a centered modal with a dark backdrop that hides the entire graph.

**What's broken:**
- Hides upstream node names, port/branch labels, data types, and error badges at the exact moment authors need them to configure SQL, thresholds, credentials, or retries.
- Forces repetitive open → close → check graph → reopen loops, breaking spatial context between a node and its settings.

**Concrete fix:**
- **Contextual right-side slide-over inspector:** Selecting a node opens or swaps a persistent right-side panel (~380–460px starting width on desktop; responsive full sheet on narrow viewports) while leaving the graph visible and interactive on the left. Reserve an expandable/full-width editor only when a long SQL query genuinely needs extra horizontal room.
- **Eliminate the separate modal step:** Put all node configuration inside this single inspector (using collapsible sections for lower-frequency fields like tags, owner, alerts, and notes rather than popping a second dialog).
- **Upstream variable chips with context:** Surface clickable upstream output tokens grouped by source node, showing each field's data-type tag and a sample value when available so authors do not have to memorize column names while writing SQL.
- **Keyboard wiring in the inspector:** Include valid upstream/downstream connection pickers alongside the fields, and auto-pan the selected node into the unoccluded area left of the inspector if the drawer overlaps it.

---

### 5. Medium-High (P2) — Center-locked, unbounded zoom with no readout or Fit-to-Screen
**Spec item:** Mousewheel always zooms toward the canvas center, with no zoom bounds, no zoom percentage readout, and no Fit-to-Screen button.

**What's broken:**
- Zooming toward the canvas center pushes the node under the cursor off-screen on every scroll tick.
- Unbounded zoom lets a fast scroll turn the 14-node graph into invisible dust or a single blank `#FFFFFF` pixel with no readout or recovery button to get back.

**Concrete fix:**
- **Pointer-centered, bounded zoom:** Anchor wheel zoom at the cursor focal point so the hovered node stays pinned under the pointer. Clamp zoom to sensible bounds (e.g., 15%–250% or 10%–400% depending on graph density).
- **Persistent corner view-controls HUD:** Place a compact bar (typically bottom-left, clear of the right inspector and bottom diagnostics console) with:
  - Accessible Zoom out (`-`) and Zoom in (`+`) buttons
  - Current zoom readout (clicking resets to `100%`)
  - `Fit to screen` button (shortcut `Cmd/Ctrl+0` or `Shift+1`; optional `Shift+2` for fit-selection) that frames the graph inside the **unoccluded canvas region**—subtracting any open inspector, HUD, and bottom diagnostics bar, plus modest breathing margin
  - Concise keyboard-shortcuts popover trigger
- **Auto-hiding interactive minimap:** Because a 14-node pipeline typically exceeds the ~7–10 node branching threshold and spans past one viewport, show a compact minimap in a free corner (click to recenter, drag viewport rectangle to pan, mirror error/selected border states rather than tiny color specks, mark decorative SVG `aria-hidden="true"`). Collapse or hide it automatically whenever the entire graph fits on screen.
- **Explicit pan cues:** Support two-finger trackpad scroll/pan, `Space`+drag, and middle-mouse drag with `grab`/`grabbing` cursor feedback.

---

### 6. Medium (P2) — Blank `#FFFFFF` canvas with no grid or alignment snap
**Spec item:** Infinite blank `#FFFFFF` canvas with no background grid or alignment snap.

**What's broken:**
- Panning across pure `#FFFFFF` gives zero optical-flow feedback—users lose track of direction, distance, and whether the canvas moved.
- Without snapping, organizing 14 nodes requires tedious pixel-by-pixel alignment and quickly drifts into cluttered layouts.

**Concrete fix:**
- **Subtle grounding grid:** Render a low-contrast dot matrix or fine light line grid behind nodes so panning gives immediate visual feedback without competing with edges or labels.
- **Optional grid snap + keyboard nudging:** Snap drags to a consistent step (e.g., 16px or 20px), allow arrow-key nudging of selected nodes (`Shift+Arrow` for larger steps), and group each entire drag, multi-node move, or nudge sequence into **one** logical undo/redo entry (never per mousemove pixel), keeping undo/redo controls and `Cmd/Ctrl+Z` / `Cmd/Ctrl+Shift+Z` accessible.
- **One-click auto-layout:** Add a `Clean up layout` / `Auto-layout` action backed by layered DAG routing so a tangled 14-node pipeline snaps into readable tiers immediately, saving pre-layout positions as a single undoable step.

---

### How these defects compound
- **Card bloat (3) × zoom failure (5) × blank canvas (6) × tiny ports (1):** Ten inline inputs force users to zoom far out just to view all 14 nodes; zooming out shrinks 4×4px ports to unclickable specks, and center-locked unbounded scrolling on pure `#FFFFFF` sends the graph off-screen with no grid, minimap, or Fit-to-Screen escape hatch.
- **Card bloat (3) × anonymous toast (2):** Finding one unconfigured node across 140 embedded form controls after a 3-second toast vanishes turns a one-click fix into a full manual audit.
- **Blocking modal (4) × untyped wiring (1):** Hiding the graph behind a dark backdrop strips out the exact upstream node and port context needed to fix the configuration or diagnose why a wire drop failed.

---

### What already works (keep)
- **Pressable `Activate` button:** Do not switch to a silently disabled button—keep it clickable so pressing it exposes exactly what blocks activation via the diagnostics drawer.
- **Pre-activation validation gate:** Blocking activation when a node is unconfigured is the right safeguard; only the feedback mechanism needs replacement.
- **Core interaction model:** Keeping a 2D node canvas with drag-to-connect wiring and mousewheel zoom fits a 14-node branching ETL pipeline (once made compact, typed, bounded, and keyboard-accessible), and separating lower-frequency settings from the card face is the right instinct—just routed to a slide-over inspector instead of a blocking modal.
