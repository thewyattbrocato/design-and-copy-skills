**Ranking rationale:** Defects are ranked highest-to-lowest by **task-blocking severity**, **silent-failure risk**, and **blast radius across a 16-node workflow**—starting with issues that strand users at publish time or silently discard work, followed by readability/context failures, then navigation and spatial-alignment friction.

### How these defects compound
- **Unfindable deploy errors:** The 4-second generic `Deploy` banner (#1) collides with 12 controls × 16 nodes = **192 inline inputs** (#3) and the lack of `Fit-to-Screen` (#5): users are blocked from publishing, aren't told *which* 2 of 16 nodes failed, can't see the whole graph at once, and can't quickly scan dense cards to spot missing fields.
- **Unclickable disappearing wires:** Unbounded zoom (#5) shrinks already-tiny `5×5px` ports (#2) into sub-pixel specks when viewing a 16-node flow, increasing mis-drops that then vanish silently with no type feedback.
- **Redundant, blind editing:** Putting all 12 controls on every card (#3) bloats the graph past one viewport—made worse by a blank white plane with no grid or snap (#6)—while clicking `Configure` opens a dark-backdrop modal (#4) that hides the very upstream nodes and branch labels needed to configure those fields accurately.

---

### 1. Critical — Transient, unactionable `Deploy` error banner
**Spec item:** Clicking `Deploy` on a 16-node flow containing two unconfigured steps flashes a 4-second banner saying `Cannot deploy invalid graph` without naming or focusing either broken node.  
**Impact:** Hard blocker at the terminal action. Auto-dismissing a generic message forces manual hunting across all 16 nodes with no clue what is missing.

**Unified fix:**
- **Keep `Deploy` pressable** (disable only while a deploy request is in flight). When blocking issues exist, pressing `Deploy` opens the persistent diagnostics drawer and jumps straight to the first failing node instead of flashing a temporary banner.
- **Mark broken nodes inline at the source:** Render a persistent status badge (icon + short text, e.g., `Needs input` / `Missing field`) paired with a non-color border change (dashed or thickened border) on each broken card so both invalid nodes stand out even in grayscale.
- **Add a persistent error-count trigger:** Anchor a compact status badge or collapsible bottom console bar showing exact live counts (e.g., `2 errors`; calm neutral `All checks passed` at zero).
- **Wire a diagnostics drawer with jump-to-node links:** List every issue as a clickable/focusable row naming the exact node and missing field (e.g., `<Node Name> — Missing SQL query`, `<Node Name> — Missing auth token`). Clicking or pressing `Enter` smoothly pans and centers the canvas on that node inside the unoccluded viewport, applies the selected ring, opens the inspector focused directly on the offending field, and announces the jump via a polite ARIA live region.
- **Clear only on resolution:** Keep blocking validation messages persistent until the underlying field passes validation; never auto-dismiss errors on a timer.

---

### 2. Critical — `5×5px` unpadded, untyped ports with silent wire rejection
**Spec item:** Connection ports are `5×5px` dots with no hover expansion and no data-type checks; users can drag a `boolean` output onto an `array` input and the wire silently vanishes on drop.  
**Impact:** Silent data/wiring failure erodes trust immediately, `5×5px` targets miss pointer-ergonomics minimums and break when zoomed out, and drag-only untyped wires block keyboard and touch users.

**Unified fix:**
- **Align directional ports consistently:** Place inputs on the left and outputs on the right (or top/bottom if vertical) across every node, with text labels directly beside named or branching outputs (e.g., `On error`, `True`/`False`).
- **Pad zoom-invariant hit targets:** Grow the visible handle slightly to a crisp **8–12px** dot, wrapped in an invisible **screen-space** hit zone of at least **24×24px** for pointers (**40–44px** on touch) scaled inversely with zoom so zoomed-out graphs never shrink ports into unclickable specks. Add a hover/focus ring expansion and gentle magnetic snap radius toward compatible ports.
- **Validate port types live (without color alone):** Encode data types using shape, icon, or short type tag alongside color. While dragging:
  - Emphasize compatible target ports with a high-contrast outline ring and active wire style.
  - Dim or mark incompatible ports (e.g., crossed/dashed ring + reduced opacity) so a `boolean` → `array` mismatch is obvious before release and readable in grayscale.
  - Enforce cardinality and graph rules live (no wiring into a Trigger's input, no self-loops unless explicit iteration is supported, clear input limits), and flag downstream schema drift if an upstream node's outputs change later.
- **Never fail silently:** On invalid drop (such as `boolean` → `array`), show a brief inline rejection message explaining *why* (e.g., *Cannot connect boolean output to array input*) at the target and announce the rejection via a polite ARIA live region.
- **Add smart-drop on empty canvas:** Dropping an outgoing wire on blank canvas opens a pre-filtered `Add node` menu at the drop point showing only nodes accepting that port's data type; choosing one inserts and auto-wires in one step (`Escape` cancels cleanly).
- **Provide edge actions and non-drag wiring:** Reveal midpoint edge chips (`+` insert node, delete/unlink) on hover or keyboard focus over Bézier or orthogonal edges. Inside the slide-over inspector, expose keyboard-operable pickers to add/remove compatible upstream and downstream connections so dragging is never the only route.

---

### 3. High — All 12 configuration controls embedded on every node card face
**Spec item:** Every node card embeds auth token, SQL query box, concurrency cap, backoff curve, timeout, cron schedule, owners, Slack channel, tag list, dry-run toggle, version note, and SLA target directly on the canvas face.  
**Impact:** A 16-node flow renders **192 always-on form controls**, obliterating graph readability, inflating card footprints so the workflow cannot fit on screen, duplicating the `Configure` surface, and exposing sensitive values (`auth token`) directly on overview/screen-share views.

**Unified fix:**
- **Collapse cards to compact, glanceable summaries:** Remove all 12 controls from the card face and render only:
  1. **Category header:** icon + concise category text (e.g., `Trigger`, `Transform`, `Action`) + editable node title.
  2. **Status cue:** configured / `Needs input` / paused badge using icon + text + border style (no color-only dots).
  3. **Active-setting summary:** 1–2 short lines summarizing what matters at map level (never raw `auth token` values or multi-line SQL boxes).
  4. **Labeled ports:** named outgoing branch or optional `On error` / fallback handles.
- **Define four unmistakable node states:** Distinguish `default`, `hover`, `selected` (crisp high-contrast ring), and `error` (dashed/thickened border + badge) using border weight/style, ring, and text cue—never tint alone.
- **Group and scope the 12 controls inside the inspector:**
  - Show only controls relevant to that node's role (e.g., don't force `cron schedule` onto non-scheduled transform nodes).
  - Mask `auth token` behind a secret/credential reference control; group execution policies (`concurrency cap`, `backoff curve`, `timeout`, `SLA target`) separately from metadata/alerts (`owners`, `Slack channel`, `tag list`, `version note`).
  - Move `dry-run` out of per-card duplication unless an individual step explicitly requires an override (prefer a flow-level Test/Dry-run toggle so users don't leave a single step accidentally dry-running).
  - Guard `Delete`/`Backspace` canvas shortcuts so typing inside any inspector field never deletes the selected node.

---

### 4. High — Centered modal with dark backdrop obscuring the entire graph
**Spec item:** Clicking `Configure` opens a centered modal with a dark backdrop that obscures the entire workflow graph.  
**Impact:** Blocks upstream node names, branch labels, and port context exactly when authors need them to write SQL queries, verify upstream fields, and fix validation errors. Forces constant open-close-check loops.

**Unified fix:**
- **Replace the modal with a contextual right-side slide-over inspector:** Use a persistent non-blocking panel on the right (desktop starting width **380–460px**; responsive full sheet only on narrow viewports or when explicitly expanding the `SQL query box` into a wide code view). Remove the dark backdrop entirely so the graph remains visible and interactive on the left.
- **Swap context cleanly on selection:** Clicking any node updates the inspector in place without closing/reopening chrome. Provide a close button and `Escape` behavior that returns focus cleanly to the selected node, and push logical edits into undo/redo (`Cmd/Ctrl+Z`, `Cmd/Ctrl+Shift+Z`).
- **Expose clickable upstream variable chips:** Inside the inspector (especially beside the `SQL query box` and input fields), list upstream output tokens grouped by source node with data-type tags (and labeled sample values when available) so authors select real field names instead of guessing from memory.
- **Account for inspector width in viewport math:** Ensure framing, auto-pan on selection, and `Fit to screen` calculate against the **unoccluded** canvas width so nodes never hide behind the panel.

---

### 5. Medium-High — Viewport-center unbounded zoom with no `%` readout or `Fit-to-Screen`
**Spec item:** Scroll wheel zooms around viewport center with unbounded zoom levels, no current percentage readout, and no Fit-to-Screen action.  
**Impact:** Nodes under the cursor drift away during zooming, unbounded scaling lets users get stranded at microscopic dust or blank pixels, and there is no scale indicator or one-click recovery to frame all 16 nodes.

**Unified fix:**
- **Switch to pointer-centered, bounded zoom:** Zoom toward the cursor focal point so the hovered node stays anchored. Clamp zoom bounds (e.g., **15%–250%** or **10%–400%**, tuned for a 16-node flow).
- **Add a persistent bottom-left view-controls HUD** (clear of the right inspector and bottom diagnostics bar):
  - Accessible zoom-out (`-`) and zoom-in (`+`) buttons.
  - Current zoom percentage readout (`100%`; clicking resets zoom to `100%`).
  - `Fit to screen` button (`Cmd/Ctrl+0` or `Shift+1`; optional `Shift+2` for fit selection) framing the graph inside the **unoccluded canvas region**—subtracting the open inspector, corner HUD, and bottom diagnostics bar, plus breathing margin.
  - Optional keyboard-shortcuts trigger and read-only lock toggle.
- **Add an auto-hiding interactive minimap:** For a 16-node graph spanning beyond one viewport (roughly >7–10 branching nodes), show a compact minimap in a free corner supporting click-to-recenter and viewport-box dragging. Mirror semantic borders (`error`, `selected`) rather than tiny color dots alone, hide/collapse automatically when the entire flow fits in view, and mark decorative minimap SVG layers `aria-hidden="true"` with an external toggle control.
- **Standardize pan gestures and cursor cues:** Support trackpad two-finger scroll/pan, `Space`+drag, and middle-mouse drag with `grab`/`grabbing` cursor feedback.

---

### 6. Medium — Infinite blank white plane with no background grid or alignment snap
**Spec item:** Infinite blank white plane with no background grid and no alignment snap.  
**Impact:** Lowest severity because workflows remain minimally operable, yet panning over unmarked white space destroys optical-flow cues, encourages tangled overlapping cards, and forces pixel-fidgeting during layout.

**Unified fix:**
- **Add a subtle grounding grid:** Render a quiet dot matrix or fine light grid behind the nodes (scaling smoothly with zoom) so panning produces immediate optical-flow feedback and spacing reads cleanly.
- **Enable optional grid snapping and keyboard nudging:** Snap node drags to a consistent step (e.g., **16px** or **20px**) by default with a toggle/modifier for free movement. Allow `Tab`/`Shift+Tab` traversal in reading order (auto-panning off-screen focused nodes into view with visible focus rings) and Arrow-key nudging (`Shift+Arrow` for larger steps).
- **Offer one-click auto-layout (`Clean up layout`):** Add a toolbar action using layered DAG routing matching port direction (left-to-right or top-down) to rescue tangled 16-node graphs immediately.
- **Group undo/redo into logical edits:** Record an entire drag, multi-node move, arrow-key nudge sequence, or auto-layout run as **one** undoable history entry (`Cmd/Ctrl+Z`, `Cmd/Ctrl+Shift+Z`)—never one entry per `mousemove` pixel—and announce layout/undo actions via a polite ARIA live region.

---

### What already works and should stay
- **Pressable `Deploy` action:** Keeping `Deploy` clickable when the graph is invalid (rather than silently disabling it) is the right foundation—redirect that click into persistent diagnostics instead of a 4-second banner.
- **Dedicated `Configure` entry point:** Separating deep configuration from passive canvas viewing is the right instinct—reroute it from the dark-backdrop modal to the non-blocking right-side inspector.
- **Explicit port-based 2D canvas model:** Appropriate for a 16-node data-ingestion graph assuming branching, fan-out/fan-in, or error-catch paths; keep the canvas surface and fix its grounding, cards, ports, and diagnostics.
- **Dry-run capability:** Worth keeping as a first-class workflow safeguard—just decouple it from every individual node card face.
