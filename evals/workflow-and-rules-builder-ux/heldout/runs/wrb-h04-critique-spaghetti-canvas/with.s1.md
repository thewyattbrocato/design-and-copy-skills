**Ranking rationale:** Ordered from defects that break core task completion or cause silent failure (**Critical**) to layout/context defects that destroy graph readability and authoring flow (**High**), navigation recovery (**Medium-High**), and spatial orientation/polish (**Medium**).

---

### 1. Critical — 4×4px untyped ports with silent wire rejection
**What's broken:** Ports are nearly unclickable specks at normal zoom and vanish into sub-pixel targets when zoomed out. Worse, having no data-type rules *and* silently dropping invalid wires (raw CSV string → numeric threshold) causes two failures at once: no live compatibility guidance during drag, and no explanation on drop—leaving users guessing whether the drop failed, hit the wrong pixel, or froze the app.

**Fix:**
- **Consistent flow & padded, zoom-invariant hit targets:** Align inputs on the left and outputs on the right (or top/bottom consistently across the graph). Keep the visible port crisp (`8–12px`), wrapped in an invisible **screen-space** hit zone of at least `~24×24px` on pointer devices (`~40–44px` on touch) that scales inversely with zoom. Add hover/focus enlargement, a ring cue, and a gentle magnetic snap radius toward compatible targets while dragging.
- **Explicit typed ports (grayscale-safe):** Pair semantic port colors with a distinct shape, icon, or text type tag (e.g., CSV/tabular stream, string, number, boolean) so compatibility reads without color alone.
- **Live drag validation & graph rules:** While dragging, visually highlight compatible target ports (outline/ring), dim or mark incompatible ones (e.g., crossed ring, not red vs. green alone), and style the active wire by validity. Enforce cardinality and cycle rules (no connecting into a source/trigger input, no disallowed self-loops, clear fan-in limits) and flag downstream schema drift when an upstream node changes its output fields.
- **Never fail silently:** On an invalid drop, keep a brief inline feedback message explaining *why* (e.g., *"Cannot connect CSV string output to numeric threshold input"*) and announce the rejection via a polite ARIA live region.
- **Smart-drop & edge affordances:** Dropping an outgoing wire onto empty canvas opens a pre-filtered **Add node** menu of nodes accepting that port's type, auto-wiring on selection (`Escape` cancels). On hover/focus over any edge, expose a midpoint `+` (insert node and rewire both ends) and delete/unlink action, using smooth Bézier or orthogonal paths with labeled conditional branches.
- **Keyboard wiring path:** Provide non-drag connection pickers (valid upstream/downstream targets) inside the node inspector so keyboard and assistive-tech users can wire edges.

---

### 2. Critical — `Activate` fails behind a 3-second vague toast
**What's broken:** Popping `"Fix errors before activating"` for 3 seconds on a 14-node pipeline forces users to manually hunt through every card for an unnamed problem and disappears before they can act.

**Fix:**
- **Keep `Activate` pressable** (only lock it while an activation request is in flight).
- **Inline node error states:** Mark broken nodes directly on the card face with a persistent badge (icon + short text, e.g., `Unconfigured` or `Missing credentials`) plus a distinct border style (e.g., dashed/thickened, readable in grayscale) and inline field-level messages inside the inspector.
- **Persistent error-count trigger & diagnostics drawer:** Anchor a compact console bar or badge showing the exact count (e.g., `1 error · 2 warnings`, calming to `All checks passed` when clean). Clicking `Activate` while issues exist opens a persistent diagnostics drawer listing every issue by node name and exact defect (e.g., *Load Warehouse — Missing credentials*).
- **Jump-to-node links:** Clicking or pressing `Enter` on an error row smoothly pans/centers the canvas to that node, selects it, opens the inspector focused on the offending field, and announces the jump via a polite live region. (For side-effectful sink nodes, also consider explicit `On error` / `Fallback` output edges instead of hiding failure handling in global config.)

---

### 3. High — All 10 configuration inputs embedded on every node card
**What's broken:** Putting credentials, SQL textarea, batch size, retry count, timeout, schedule, tags, owner, alerts, and notes on the card face turns a 14-node ETL pipeline into a wall of form controls. The canvas stops working as a map, edge routing gets buried under giant boxes, and users lose visual scanning of pipeline topology and errors.

**Fix:**
- **Compact, glanceable card anatomy:** Restrict each node face to four items:
  1. **Category header:** icon + concise tag text (e.g., `Extract`, `Transform`, `Condition`, `Load`) + editable node title.
  2. **Status cue:** configured vs. needs-input/error vs. paused badge (icon + text + border change).
  3. **Active-setting summary:** 1–2 short lines summarizing what the node does (e.g., *Schedule: hourly · Batch: 5,000 rows* or *Missing SQL query*).
  4. **Labeled ports:** explicit branch names beside outputs on branching/conditional nodes.
- **Clear non-color visual states:** Differentiate `default`, `hover`, `selected` (crisp high-contrast ring), and `error` (dashed/thickened border + warning badge) using weight, style, ring, and text—never tint alone.
- **Move all 10 inputs into the contextual inspector** (see item 4), keeping common settings visible and tucking secondary settings (retries, timeout, alerts, tags, owner, notes) into a collapsible `Advanced` group.
- **Keyboard traversal & screen-reader naming:** Make nodes focusable in logical reading order (`Tab`/`Shift+Tab`, auto-panning off-screen nodes into view), selectable (`Enter`/`Space`), nudgeable with arrow keys (`Shift+Arrow` for grid steps), and descriptively labeled with title, category, status, and connected neighbors.

---

### 4. High — Blocking `Edit Advanced` modal hides the whole graph
**What's broken:** A centered modal with a dark backdrop strips away upstream node names, branch labels, downstream connections, and error context right when authors need them most (e.g., writing SQL or tuning thresholds/retries).

**Fix:**
- **Contextual right-side slide-over inspector:** Open node configuration (and `Edit Advanced`, as a collapsible section, tab, or sub-view inside the same panel) in a persistent right-side drawer (`~380–460px` starting desktop width) so the graph remains visible and interactive on the left. Reserve a full-screen view strictly for narrow mobile screens—or as an explicit user-triggered expand button when editing large SQL queries, not as the default blocking modal.
- **Upstream variable chips with context:** Surface clickable output tokens grouped by upstream source node, displaying each field's data type tag and a sample value when available so authors don't guess column names while editing SQL or thresholds.
- **Shortcut safety:** Suppress canvas `Delete`/`Backspace` node deletion whenever focus is inside an inspector text input (such as the SQL textarea or notes field).

---

### 5. Medium-High — Center-anchored, unbounded zoom with no readout or Fit-to-Screen
**What's broken:** Zooming toward canvas center shoves the node under the pointer off screen on every scroll tick. With no bounds, users can shrink a 14-node graph to dust or zoom into blank white space; without a zoom readout or Fit-to-Screen, recovery is manual guesswork.

**Fix:**
- **Pointer-centered, bounded zoom:** Anchor zoom to the cursor focal point and clamp to a sensible starting range (e.g., `15%–250%` or `10%–400%` depending on typical graph density).
- **Persistent corner view-controls HUD** (e.g., bottom-left, clear of the right inspector and bottom diagnostics bar):
  - Zoom out (`-`) and zoom in (`+`) buttons with accessible names.
  - Current zoom percentage readout (clicking resets to `100%`).
  - `Fit to screen` button (`Cmd/Ctrl+0` or `Shift+1`; optional `Shift+2` for fit-selection) that frames the graph within the **unoccluded canvas region**—subtracting any open inspector, HUD, and diagnostics bar plus margin—so nodes don't hide behind chrome.
  - Concise keyboard-shortcuts help trigger (avoiding silent overrides of critical browser shortcuts).
- **Auto-hiding interactive minimap:** Automatically show a corner minimap once the graph spans past the viewport (common threshold: `~7–10+` nodes with branching, which a 14-node ETL pipeline easily crosses) and hide or collapse it when everything fits. Support click-to-recenter and viewport-rectangle dragging, mirror selected/error borders (not color flecks alone), and mark decorative SVG layers `aria-hidden="true"`.

---

### 6. Medium — Blank `#FFFFFF` canvas with no grid or alignment snap
**What's broken:** A flat white void removes optical-flow cues during panning (users can't immediately tell whether they're dragging the canvas or nothing is happening) and turns organizing 14 nodes into tedious pixel-fidgeting.

**Fix:**
- **Subtle grid + optional snap:** Render a quiet dot matrix or fine light grid behind nodes with optional drag snapping (starting step `16px` or `20px`).
- **Clear pan gestures & cursors:** Support trackpad two-finger scroll/pan, `Space`+drag, and middle-mouse drag with `grab`/`grabbing` cursor feedback.
- **One-click auto-layout:** Provide a `Clean up layout` / `Auto-layout` action backed by layered DAG routing (left-to-right or top-down) to untangle sprawling 14-node graphs instantly.
- **Grouped undo/redo:** Batch each full drag, multi-node move, edge reconnection, or auto-layout run into **one** undo history entry (toolbar controls + `Cmd/Ctrl+Z`, `Cmd/Ctrl+Shift+Z`) rather than pushing an entry per mousemove pixel.

---

### How these defects compound
- **10-field cards × unbounded zoom × 4×4px ports:** Oversized cards force users to zoom far out just to view the 14-node pipeline, shrinking the unpadded 4×4px ports into unreachable specks; zooming back in flings the hovered port off screen because zoom anchors to canvas center.
- **10-field cards × blank canvas × 3-second toast:** When `Activate` throws `"Fix errors before activating"`, the user must scan 14 giant cards across a featureless void with no Fit-to-Screen, no minimap, no inline error badge, and no jump-to-node link.
- **Blocking modal × untyped ports:** Hiding the graph behind `Edit Advanced` severs visibility into upstream node labels and output types right where authors write SQL or numeric thresholds—compounding the lack of live port typing and schema checks.

---

### What already works (keep this)
- **2D node canvas** fits a 14-node ETL pipeline that branches, fans out, or merges.
- **Pressable `Activate` button:** Keeping it clickable instead of silently disabling it is the right call—just route invalid clicks straight to the diagnostics drawer.
- **Basic vs. advanced progressive disclosure (`Edit Advanced`):** Good instinct to separate secondary config; relocate it inside the slide-over inspector rather than a blocking modal.
- **Direct drag-to-connect and mousewheel zoom gestures:** Keep both core interactions and fix their targeting, validation, focal point, bounds, and HUD controls.
