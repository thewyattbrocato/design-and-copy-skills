**Severity rationale:** Ranked by damage to core pipeline construction, silent failure risk, and error recovery on a 14-node graph—defects that block wiring or strand activation rank above those that break orientation and polish.

**How these defects compound:** Rendering all 10 inputs on every card balloons a 14-node pipeline across far more screen space, forcing heavy zoom-out. Because zooming is unbounded, center-locked, and has no grid, readout, or Fit-to-Screen, users easily lose the graph in blank `#FFFFFF` space—and zooming out shrinks the already tiny `4×4px` grey ports into sub-pixel specks. Meanwhile, the blocking `Edit Advanced` modal hides upstream schemas and invites mistakes that end in a 3-second toast refusing to name the broken node.

---

### 1. Critical — `4×4px`, untyped ports with silent wire drops
* **What's broken:** Tiny unpadded dots are hard to hit at `100%` zoom and unusable when zoomed out. With no hover feedback, no type enforcement, and no rejection message, dragging a raw CSV string into a numeric threshold input simply disappears, leaving users unsure whether they missed the pixel or broke a rule.
* **Concrete fix:**
  * Align ports consistently with pipeline flow (inputs on the left, outputs on the right for a left-to-right ETL graph).
  * Render modest visible dots (~8–12px) wrapped in invisible **screen-space** hit targets of at least ~24×24px on pointer devices (~40–44px on touch) that scale inversely with zoom so zoomed-out graphs never shrink targets. Add hover/focus enlargement and a subtle magnetic snap radius while dragging.
  * Validate compatibility live during drag: emphasize valid target ports with a high-contrast ring/cursor cue and dim or mark incompatible ports with a crossed icon/reduced opacity (never color alone). Style the active wire to match validity, enforce cardinality/cycle rules (e.g., no self-loops unless explicit iteration is supported), and flag downstream schema drift when an upstream node changes its output fields.
  * Never drop silently: display a persistent inline rejection message explaining why (e.g., *"Cannot connect CSV string output to numeric threshold input"*) and announce it via a polite ARIA live region.
  * Add two forgiveness paths: dropping an outgoing wire on empty canvas opens a pre-filtered **Add node** menu of type-compatible nodes (`Escape` cancels), and every node's inspector offers a non-drag keyboard picker to wire/unwire upstream and downstream links.

### 2. Critical — All 10 configuration inputs embedded on every node card
* **What's broken:** Cramming `credentials dropdown`, `SQL textarea`, `batch size`, `retry count`, `timeout`, `schedule`, `tags`, `owner`, `alerts`, and `notes` directly onto each card turns a 14-node pipeline into an unreadable wall of forms, destroying topology scanning and magnifying zoom/pan pain.
* **Concrete fix:**
  * Strip form inputs off the canvas face. Limit each card to four glanceable elements:
    1. **Category header:** icon + short role text tag (e.g., `Extract`, `Transform`, `Load`) + editable node title.
    2. **Status badge:** configured vs. needs-config/error vs. paused (icon + text + border change, readable in grayscale).
    3. **Active-setting summary:** 1–2 concise lines describing what the node does (e.g., source/table name or threshold summary).
    4. **Labeled ports:** explicit names beside branching outputs.
  * Define four distinct node states (`default`, `hover`, `selected`, `error`) using border weight/style, ring, and text cues—never tint alone.
  * Move all 10 inputs into the contextual inspector (see #4), grouped by frequency (e.g., primary connection/query settings up front, retries/timeouts/schedule/alerts/metadata grouped underneath).

### 3. High — Ephemeral 3-second toast on `Activate` with no target or link
* **What's broken:** Showing `Fix errors before activating` for 3 seconds on a 14-node pipeline forces users to manually hunt through every node (worse when each is a giant form card) to guess which one is unconfigured and what field is missing.
* **Concrete fix:** Replace the toast with three coordinated diagnostics layers:
  * **Inline node & field marking:** flag unconfigured/invalid nodes directly on the canvas with a persistent badge (icon + short text like `Needs config` / `Missing SQL`) and a distinct dashed/thickened border, plus inline guidance on the missing field inside the inspector.
  * **Persistent error-count trigger:** anchor a compact diagnostics badge or collapsed bottom bar showing the exact count (e.g., `1 error`, calming to `All checks passed` at zero).
  * **Diagnostics drawer with jump-to-node links:** list every blocking issue with node name and missing field (e.g., `<Node name> — Missing required field`). Clicking or pressing `Enter` on a row smoothly pans and centers the canvas to that node inside the unoccluded viewport, selects it, opens its inspector focused on the offending field, and announces the jump via a polite live region.
  * Route `Activate` clicks with unresolved issues straight to opening the drawer and focusing the first blocking error.

### 4. High — Centered blocking `Edit Advanced` modal hides the graph
* **What's broken:** Darkening and covering the canvas while editing cuts off upstream node names, branch structure, and column names right when users are writing SQL or tuning advanced ETL settings, causing avoidable reference mistakes and schema mismatches.
* **Concrete fix:**
  * Replace the blocking modal with a persistent **right-side slide-over inspector** (starting desktop width around 380–460px; full-width sheet only on narrow mobile viewports) that keeps upstream nodes and ports visible while editing.
  * Inside the inspector, surface clickable **upstream variable/schema chips** grouped by source node, each showing its data type tag and a sample value when available so authors do not have to memorize field names.
  * Guard global canvas shortcuts while focus is inside inspector fields (e.g., `Delete`/`Backspace` inside the SQL textarea must not delete the node).
  * If a long SQL query genuinely needs more width, offer an optional user-triggered expand/pop-out toggle on the editor rather than defaulting `Edit Advanced` to a backdrop modal.

### 5. High — Center-locked, unbounded mousewheel zoom with no HUD or Fit-to-Screen
* **What's broken:** Zooming toward the canvas center flings the node under the pointer off-screen. With no min/max zoom bounds, no percentage readout, and no Fit-to-Screen control, users can shrink the pipeline into dust or zoom into blank white space with no quick way back.
* **Concrete fix:**
  * Switch mousewheel/pinch zoom to be **pointer-centered**, keeping the canvas point under the cursor anchored.
  * Enforce sensible zoom bounds (starting range around `15%–250%` or `10%–400%` depending on graph density).
  * Add a compact, persistent corner HUD (typically bottom-left, clear of the right inspector and bottom diagnostics drawer) with accessible zoom out (`-`) and zoom in (`+`) buttons, a clickable zoom percentage readout (clicking resets to `100%`), and a **Fit to screen** button (`Cmd/Ctrl+0` or `Shift+1`). Compute fit bounds against the **unoccluded canvas region**—subtracting any open inspector, HUD, and diagnostics bar plus margin—so no node lands behind chrome.
  * Add an **auto-hiding interactive minimap** once the 14-node graph spans past one viewport (click to recenter, drag the viewport frame to pan, mirror error/selected borders rather than color flecks only, hide/collapse automatically when the full graph fits, and mark decorative SVG layers `aria-hidden="true"`).
  * Support predictable panning gestures (`Space`+drag, two-finger trackpad scroll, middle-mouse drag) with `grab`/`grabbing` cursor cues.

### 6. Medium — Infinite blank `#FFFFFF` canvas with no grid or alignment snap
* **What's broken:** A flat white plane gives zero optical-flow feedback while panning and makes it hard to tell whether the viewport moved or how fast. Without alignment snap, 14 nodes drift into crooked clusters with crossed wires.
* **Concrete fix:**
  * Render a subtle dot matrix or fine light grid behind the nodes (and consider a slightly off-white canvas ground beneath `#FFFFFF` cards for crisp figure-ground contrast) so panning gives instant spatial feedback.
  * Add optional grid snapping while dragging (e.g., `16px` or `20px` starting step) and arrow-key nudging (`Shift+Arrow` for larger steps), recording each completed drag or nudge burst as **one** undoable history entry.
  * Pair this with a one-click **Auto-layout / Clean up layout** toolbar action (layered DAG routing, undoable in one step) to rescue tangled 14-node graphs instantly.

---

### What already works and should stay
* **Keeping `Activate` clickable** when a node is unconfigured is the right choice—keep it pressable (only disable while a request is in flight) and redirect clicks to the diagnostics drawer instead of a toast.
* **An infinite 2D canvas** is reasonable for multi-stage, branching 14-node ETL pipelines; only the missing grounding, navigation chrome, and card density are broken.
* **Separating basic and advanced settings** behind a progressive trigger (`Edit Advanced`) is worth preserving—just render it as sections/expansion inside the slide-over inspector rather than a blocking modal.
