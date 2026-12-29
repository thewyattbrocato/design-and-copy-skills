### Ranking rationale

Defects are ranked by **task stoppage × silent-failure risk × blast radius** on a 16-node pipeline: silent connection failures and unrecoverable deploy blocks come first, followed by readability/context failures across all 16 nodes, then navigation and spatial-grounding friction.

### How defects compound

- **Blind deploy hunt (`#2` × `#3` × `#5`):** 16 cards × 12 embedded controls put **192 form controls** on the canvas with no Fit-to-Screen or minimap; a 4-second generic banner turns locating 2 unconfigured steps into a manual scroll-and-squint search.
- **Sub-pixel, unexplained wiring failures (`#1` × `#5` × `#6`):** Zooming out to read large cards shrinks `5×5px` ports toward sub-pixel targets, while the blank plane removes optical flow and silent `boolean → array` drops hide whether the user missed the port or hit a type mismatch.
- **Context-blind editing (`#4` × `#1` × `#3`):** Moving from overcrowded cards into a dark-backdrop modal hides the upstream node names, branch labels, and port types needed to configure fields accurately—forcing repeated close-check-reopen loops.

---

### Ranked defects and unified fixes

#### 1. Critical (P0) — `5×5px` untyped connection ports with silent wire rejection
- **Spec item:** `5x5px` dots, no hover expansion, no data-type checks; dragging a `boolean` output onto an `array` input silently drops the wire.
- **Impact:** Breaks the core authoring action (building edges) on every zoom level and erodes trust via **silent failure**—users cannot tell whether they missed the dot, hit an incompatible type, or triggered a bug.
- **Unified fix:**
  - **Flow-aligned, zoom-invariant targets:** Keep inputs on the left and outputs on the right (matching layout direction) with modest visible dots (`8–12px`) and explicit labels beside branching outputs. Wrap each port in an invisible **screen-space** hit zone of **≥24×24px on pointer devices (`40–44px` on touch)** scaled inversely with zoom so zoomed-out graphs never collapse ports into specks. Enlarge/ring ports on hover or focus and apply a gentle magnetic snap radius toward compatible targets.
  - **Live typed validation (non-color cues):** While dragging, emphasize compatible targets (ring + shape/cursor cue), dim or mark incompatible targets (e.g., crossed ring + reduced opacity—never green vs. red alone), and style the active wire by compatibility. Enforce cardinality and cycle rules (e.g., no input into a source/trigger, no unintended self-loops), and flag downstream schema drift whenever an upstream node changes its output fields.
  - **Explicit rejection feedback:** Dropping `boolean → array` never vanishes silently—display a brief inline message stating *why* (e.g., *"Cannot connect boolean output to array input"*) and announce it via a polite ARIA live region.
  - **Smart-drop & edge controls:** Dropping an outgoing wire on empty canvas opens a pre-filtered **Add node** menu at the drop point listing nodes that accept that output type (`Escape` cancels; selection inserts and auto-wires in one undoable step). On edge hover or keyboard focus, reveal a midpoint chip with `+` (insert and rewire) and delete/unlink.
  - **Keyboard & undo parity:** Expose upstream/downstream connection pickers inside the node inspector (valid targets only) so drag is not the sole path, and group each wire add/reconnect/insert into one undo step.

#### 2. Critical (P0) — Ephemeral, non-actionable `Deploy` error banner
- **Spec item:** Clicking `Deploy` on a 16-node flow with two unconfigured steps flashes a 4-second `Cannot deploy invalid graph` banner without naming or focusing either node.
- **Impact:** Leaves users stranded at the finish line—after 4 seconds even the message disappears, forcing manual inspection of all 16 nodes to discover what failed.
- **Unified fix:**
  - **Keep `Deploy` pressable:** Never silently disable `Deploy` when issues remain (only lock during an in-flight request). Clicking `Deploy` on an invalid graph opens the diagnostics drawer and focuses the first blocking issue.
  - **Inline marking at the source:** Flag both unconfigured cards directly on the canvas with a persistent badge (icon + short text such as `Unconfigured` / `Missing field`) plus a distinct border style (dashed/thickened—readable in grayscale) and field-level messages in the inspector.
  - **Persistent error-count trigger:** Anchor a compact diagnostics badge or collapsed bottom bar showing the exact count (e.g., `2 errors`, calming to `All checks passed` or neutral when zero). Never auto-dismiss blocking errors on a timer.
  - **Diagnostics drawer with jump-to-node links:** List every blocking issue (missing fields, type/schema drift) as an actionable row naming the exact node and problem (e.g., *`<Node title> — Missing SQL query`*). Clicking or pressing `Enter` smoothly pans and centers that node inside the **unoccluded** canvas area, selects it, opens the slide-over inspector focused on the offending field, and announces the jump via a polite live region.

#### 3. High (P1) — All 12 configuration controls embedded on every node card
- **Spec item:** Every card renders `auth token`, `SQL query box`, `concurrency cap`, `backoff curve`, `timeout`, `cron schedule`, `owners`, `Slack channel`, `tag list`, `dry-run toggle`, `version note`, and `SLA target` directly on the face.
- **Impact:** Turns a 16-node topology into a **192-control wall**, destroying glanceability, ballooning canvas footprint, complicating wiring, and exposing sensitive `auth token` fields openly across the canvas surface.
- **Unified fix:**
  - **Compact, glanceable node cards:** Show only 4 items on the card face:
    1. **Category header:** icon + short category tag + editable node title (not color alone).
    2. **Status cue:** badge pairing icon + text + border style (`Configured`, `Unconfigured`, `Paused`, `Error`).
    3. **Active-setting summary:** 1–2 short lines summarizing key active config (e.g., schedule + target—never raw tokens or full SQL boxes).
    4. **Labeled ports:** directional handles with explicit branch labels on routing/conditional nodes.
  - **Four distinct visual states:** Differentiate `default`, `hover`, `selected` (crisp high-contrast ring), and `error` (dashed/thickened border + badge) using weight/style/text rather than tint alone.
  - **Relocate all 12 controls into grouped inspector sections** (matching the slide-over in `#4`):
    - *Connection & query:* `auth token` (masked/secret-ref input), `SQL query box` (with optional wide-panel expansion when long queries genuinely need room).
    - *Execution & reliability:* `cron schedule`, `concurrency cap`, `backoff curve`, `timeout`, `SLA target`.
    - *Metadata & alerts:* `owners`, `Slack channel`, `tag list`, `version note`.
    - *Execution mode note:* keep `dry-run toggle` off the card face; inside the inspector clarify whether it scopes only that step, or elevate dry-run vs. live execution to a clear workflow-level control if it is meant to protect the whole pipeline from side effects.

#### 4. High (P1) — Centered blocking modal with dark backdrop for `Configure`
- **Spec item:** Clicking `Configure` opens a centered modal with a dark backdrop that obscures the entire workflow graph.
- **Impact:** Severs spatial context during the exact moment authors need to inspect upstream node names, branch labels, port types, and error badges—blocking both reference checking and rapid step-to-step editing.
- **Unified fix:**
  - **Contextual right-side slide-over inspector:** Open a persistent right-side panel (desktop starting width `~380–460px`; full sheet only on narrow mobile viewports or optional wide expansion for large SQL queries) with **no dark backdrop** so the graph stays live and visible on the left.
  - **Seamless node switching:** Selecting another node or clicking a diagnostics row swaps the inspector contents in place (preserving/guarding unsaved edits cleanly) without forcing a close-then-reopen cycle.
  - **Upstream variable chips:** Group clickable output tokens by source node inside the inspector, tagged with expected data type and sample value (when available), so authors stop guessing field names.
  - **Keyboard safety:** Guard `Delete`/`Backspace` canvas shortcuts while focus is inside inspector inputs so editing SQL or notes never deletes the selected node; move focus logically on open and return cleanly on `Escape`/close.

#### 5. Medium-High (P2) — Viewport-centered unbounded wheel zoom with no readout or Fit-to-Screen
- **Spec item:** Scroll wheel zooms around viewport center with unbounded zoom levels, no percentage readout, and no Fit-to-Screen action.
- **Impact:** Nodes drift away from the pointer on every wheel notch, users can zoom into blank dust or a single magnified corner with no percentage cue, and there is no one-click recovery to frame all 16 nodes.
- **Unified fix:**
  - **Pointer-centered, bounded zoom:** Anchor scroll-wheel/pinch zoom at the cursor focal point so the hovered node stays put. Bound zoom to a starting range such as **`15%–250%`** (or `10%–400%` depending on graph density). Support trackpad two-finger scroll/pan, `Space`+drag, and middle-mouse drag with `grab`/`grabbing` cursor feedback.
  - **Persistent bottom-left view-controls HUD** (clear of the right inspector and bottom diagnostics bar):
    - Accessible Zoom out (`-`) and Zoom in (`+`) buttons.
    - Current zoom percentage readout (`100%`; clicking resets to `100%`).
    - `Fit to screen` (`Cmd/Ctrl+0` or `Shift+1`, with `Shift+2` optional for fit-selection) that frames the graph inside the **unoccluded canvas region**—subtracting the open inspector, HUD, and diagnostics bar plus modest breathing margin.
  - **Auto-hiding interactive minimap:** Because a 16-node flow exceeds a typical viewport, show a collapsible corner minimap with click-to-recenter, drag-viewport-rect panning, and matching error/selected border cues (not tiny color flecks). Hide/collapse it when the entire graph fits on screen and mark decorative minimap SVG layers `aria-hidden="true"`.
  - **One-click `Auto-layout`:** Add a toolbar cleanup action using layered DAG layout (left-to-right or top-down) saved as a single undo step so tangled layouts recover immediately.

#### 6. Medium (P2/P3) — Infinite blank white plane with no grid and no alignment snap
- **Spec item:** Blank white plane with no background grid and no alignment snap.
- **Impact:** Removes optical-flow feedback during pans/zooms (easy to lose track of movement in blank space) and forces pixel-fidgeting to align 16 nodes. Lowest-ranked because it does not directly corrupt edges, hide errors, or block configuration—though it compounds navigation and wiring friction.
- **Unified fix:**
  - **Subtle coordinate-space grid:** Render a quiet dot matrix or fine light line grid anchored to canvas space so panning and zooming give immediate optical-flow feedback without competing against card text.
  - **Optional grid snap:** Enable snap-to-grid during drags (starting step `16px` or `20px`) with a toggle for free placement.
  - **Keyboard traversal & grouped undo:** Make nodes and edges focusable in logical order (`Tab` / `Shift+Tab`) with visible focus outlines and auto-pan for off-screen nodes. Support arrow-key nudging (`Shift+Arrow` for larger steps) and group each drag, multi-move, or nudge burst into **one** logical undo entry (`Cmd/Ctrl+Z` / `Cmd/Ctrl+Shift+Z`, with visible toolbar buttons).

---

### What already works (keep)

- **2D node-canvas studio model:** Well matched to a 16-node data-ingestion flow (multi-source wiring and branching pipelines).
- **Pressable `Deploy` with a pre-deploy validation gate:** Keeping `Deploy` clickable and blocking invalid graphs protects production pipelines—only the error delivery needs redesigning.
- **Full 12-setting configuration schema:** Capturing credentials, SQL, reliability tuning, scheduling, ownership/alerts, dry-run, version note, and SLA covers real operational needs; relocate them rather than cutting them.
- **Scroll-wheel zooming and direct drag-to-connect ports:** Both are natural canvas idioms worth retaining once anchored, bounded, padded, and type-checked.
