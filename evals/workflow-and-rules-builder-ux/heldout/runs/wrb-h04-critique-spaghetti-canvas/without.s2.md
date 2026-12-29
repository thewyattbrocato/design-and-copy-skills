Here is the spec review ranked from **highest to lowest impact**—starting with defects that outright block building or activating a pipeline, followed by scalability/navigation failures, then workflow friction and layout polish.

---

### 1. Ports: 4×4px grey dots, no type rules, silent wire drop — **Critical (P0)**
**What's broken**
- **Motor & accessibility failure:** 4×4px is far below WCAG 2.5.8's 24×24px minimum target size; users miss drops and accidentally drag nodes or pan the canvas. Flat grey on `#FFFFFF` also fails WCAG 1.4.11 (3:1 non-text contrast).
- **No type contract or compatibility cues:** Without visible data types, users discover incompatibilities only by trial and error.
- **Silent failure erodes trust:** Dropping a CSV string onto a numeric threshold and watching the wire vanish gives zero feedback—it is indistinguishable from a UI bug or dropped mouse event.

**Concrete fixes**
- **Larger visual + hit area:** Render ports at **10–12px** (3:1+ contrast border) with an invisible **24–32px** hit target. On hover or when dragging within a **16–24px** snap radius, expand visually to **14–16px** and show a tooltip with name, type, and cardinality (e.g., `raw_csv · string · output`).
- **Typed ports using shape + color + label** (never color alone): e.g., square = dataset/table, diamond = number, circle = string, hollow vs. filled = optional vs. required.
- **Drag-time compatibility filtering:** While dragging a wire, highlight/magnet-snap compatible targets and dim incompatible ports with a `not-allowed` cursor and small blocked glyph.
- **Explicit rejection feedback (never silent):** On an invalid drop, flash the target port red and show a persistent inline popover anchored at the drop point (4–5s or until dismissed, announced via `aria-live="polite"`), e.g.:
  > *Cannot connect `raw_csv (string)` → `threshold (number)`.* **[Insert Cast/Parse node]**
- **Keyboard alternative:** Allow click-to-connect and keyboard focus navigation between ports so drag-and-drop isn't the only wiring method.
- **Schema-change edge states:** If an upstream schema changes later, keep the edge and mark it red (invalid) or dashed amber (implicit cast) rather than deleting it.

---

### 2. `Activate` validation: 3-second vague toast — **Critical (P0)**
**What's broken**
- **140-field scavenger hunt:** On a 14-node pipeline with 10 fields per node, `Fix errors before activating` gives no count, no node name, no field name, and no way to jump to the problem.
- **Ephemeral & inaccessible:** A 3-second auto-dismissing toast vanishes before a user can read and scan the graph (violates WCAG 2.2.1 Timing Adjustable) and is easily missed by screen-reader/magnifier users.
- **Late-only discovery:** Users only discover misconfigurations at activation time instead of while editing.

**Concrete fixes**
- **Continuous inline validation + node badges:** Validate on blur/change and on graph edits (e.g., deleted upstream node). Show a persistent badge directly on each invalid node (red outline + issue count in the header) and inline errors on the offending fields.
- **Persistent Validation panel (never an auto-dismissing toast):** Clicking `Activate` while invalid opens a pinned, non-modal checklist showing summary counts (`2 errors, 1 warning` blocking activation) grouped by severity. Each row lists:
  `[Severity icon] · Node Name · Field/Port · Actionable reason`
  (e.g., `Load Orders · Credentials · Required — select a Postgres connection`).
- **Click-to-focus & jump navigation:** Clicking an issue smoothly pans/zooms to the node, selects it, opens its config panel, and **moves focus straight to the broken input**. Add `Prev` / `Next error` steppers (`Shift+F8` / `F8`) and plot error dots on the minimap.
- **Keep `Activate` inspectable:** Avoid silently disabling the button with no explanation; either keep it clickable to open the checklist or pair it with a clickable `2 errors` pill right beside it.

---

### 3. All 10 inputs embedded on every node card — **High (P1)**
**What's broken**
- **Destroys DAG readability:** 14 nodes × 10 live controls = 140 form fields on the canvas. Cards swell massively, burying execution order, branching, and wire crossings.
- **Severe interaction conflicts:** Scrolling a SQL textarea fights canvas zoom; clicking to drag a node focuses inputs or selects text; `Tab` order jumps unpredictably across unrelated nodes.
- **Zero visual hierarchy:** Low-frequency metadata (`owner`, `tags`, `notes`, `alerts`, `timeout`, `retry count`) competes equally with node identity and health.
- **Performance cliff:** Mounting 140+ live controls (especially rich SQL editors/dropdowns) degrades pan/zoom frame rate and stops scaling well before ~50 nodes.

**Concrete fixes**
- **Compact summary cards (~220–260px wide, ~72–110px tall):** Show only:
  - Header: connector icon, node-category stripe, concise title (double-click to rename), status/error badge.
  - Body: 1–2 line read-only summary of core config (e.g., `postgres_prod · Every 15m` or `Unconfigured — select credentials`).
  - Sides: labeled input/output ports (plus optional row-count/schema preview during runs).
- **Progressive disclosure via Inspector Panel:** Move all 10 inputs into a right-side docked panel grouped into scannable sections:
  - *Config:* credentials, SQL query/preview, batch size
  - *Schedule & Reliability:* schedule, retry count, timeout, alerts
  - *Details:* owner, tags, notes
- **Mount heavy controls lazily:** Render searchable dropdowns and full SQL editors only for the *selected* node. If you ever allow optional quick-edit fields on the canvas, require double-click to enter edit mode and stop pointer/wheel/key propagation inside active inputs.

---

### 4. Zoom: center-anchored, unbounded, no readout, no Fit-to-Screen — **High (P1)**
**What's broken**
- **Target drifts off-screen:** Zooming around canvas center instead of the cursor immediately pushes the node you're trying to inspect out of view.
- **Unrecoverable "lost graph":** With no min/max clamps, a fast trackpad pinch zooms to 0.1% (invisible speck) or 5000% (empty card interior). Without a readout or Fit-to-Screen button, users can't tell where their pipeline went or whether it was wiped.

**Concrete fixes**
- **Cursor-anchored zoom:** Keep the world-space point under the pointer fixed (`newPan = cursor - (cursor - oldPan) * (newZoom / oldZoom)`), using smooth, bounded increments.
- **Hard zoom bounds:** Clamp between **`10%` (`0.1`) and `200%–400%` (`2.0–4.0`)** with gentle stop feedback at limits.
- **Persistent viewport toolbar (bottom corner):**
  - `−` / `+` buttons
  - **Clickable zoom readout** (e.g., `100%`) with presets (`50%`, `100%`, `200%`) and reset (`⌘/Ctrl+0`)
  - **Fit to Screen** (`Shift+1` or `⌘/Ctrl+1`): frames all nodes with **48–64px** padding, capped at `100%` so a 1-node graph isn't zoomed huge
  - **Zoom to Selection** (`Shift+2`) when nodes are selected
  - **Collapsible minimap** showing node bounding boxes, current viewport rectangle, and error dots
- **Predictable gestures + void guardrail:** Follow one standard convention (e.g., scroll/two-finger = pan, `⌘/Ctrl+wheel` or pinch = cursor-anchored zoom, `Space+drag` or middle-drag = pan). Soft-clamp pan bounds or show a **"Recenter on pipeline"** pill whenever zero nodes intersect the viewport.
- **Semantic zoom:** Below ~`40%`, simplify cards to colored blocks + title + status dot so the topology stays legible when zoomed out.

---

### 5. `Edit Advanced`: centered blocking modal with dark backdrop — **Medium (P2)**
**What's broken**
- **Erases relational context:** Configuring SQL joins, field mappings, timeouts, or upstream credentials requires referencing upstream/downstream nodes and column names. Blacking out the graph forces repeated close → peek → reopen loops.
- **Prevents side-by-side comparison:** Users can't click another node to check credentials, tags, or owners without closing the modal.
- **Accidental edit loss:** Backdrop clicks or `Esc` presses risk discarding unsaved work unless guarded.

**Concrete fixes**
- **Non-blocking right drawer (~400–480px wide, resizable up to ~50% viewport):** No dark backdrop; keep the graph visible, pannable, and clickable. Highlight the active node and gently auto-pan if the drawer covers it.
- **Safe node switching:** Clicking another node updates the drawer directly (auto-save drafts per node with explicit Undo/Revert, or prompt before discarding dirty changes). Do not close on stray canvas clicks unless the user explicitly dismisses it.
- **Split-pane option for code-heavy editors:** Let the SQL editor expand into a resizable bottom or side split pane that keeps the upstream schema browser visible and includes a graph-peek toggle—reserve blocking modals strictly for irreversible/destructive confirmations (e.g., deleting a live pipeline).

---

### 6. Blank `#FFFFFF` canvas: no background grid or alignment snap — **Medium-Low (P2)**
**What's broken**
- **No optical flow cues:** Panning across pure `#FFFFFF` gives zero movement feedback when nodes are temporarily off-screen—users can't tell if panning worked or how far they traveled.
- **Tedious, messy layouts:** Without grid/snap/alignment guides, manual placement yields crooked diagonal wires and uneven spacing.
- **Low figure-ground separation:** White cards on pure `#FFFFFF` require heavier borders/shadows and create glare.

**Concrete fixes**
- **Subtle tinted surface + adaptive dot grid:** Use a soft off-white background (e.g., `#F7F8FA` / `#F8FAFC`; matching token in dark mode) so `#FFFFFF` cards separate cleanly. Render a **16px or 20px** dot grid that subtly shifts cadence across zoom levels so it never produces moiré clutter when zoomed out.
- **Snap-to-grid + smart alignment guides:** Default snap-to-grid (matching the 16–20px grid, or 8px sub-grid) with a toggle and a drag-modifier bypass (`Alt`/`⌘`). Show dynamic alignment/equal-spacing snap lines relative to neighboring nodes.
- **One-click Auto-Layout:** Add topological auto-arrange (left-to-right or top-to-bottom DAG layout, e.g., Dagre/ELK) wired into `Undo` (`⌘/Ctrl+Z`).
- **Empty-state anchor:** On a brand-new pipeline, show a centered quick-start prompt (*Add source node* / templates) instead of an ambiguous blank sheet.

---

### How these defects compound each other
- **Blank canvas (#6) + unbounded center zoom (#4):** One accidental wheel flick drops users into an unrecoverable white void with no visual motion cue, readout, or Fit-to-Screen.
- **10 embedded inputs (#3) + wheel zoom (#4):** Scrolling inside a SQL textarea fights zooming the graph.
- **14 nodes × 10 fields (#3) + 3s vague toast (#2):** Turns a single missing field into a 140-input scavenger hunt before an auto-dismissing error vanishes.
- **Tiny 4×4px ports (#1) + bloated cards (#3):** Forces users to hunt tiny grey dots along oversized, sprawled cards.

### Suggested fix order
1. **Unblock core actions first:** Compact node card + right Inspector drawer (#3, #5 together—they share one component), typed/accessible ports with explicit drop errors (#1), and inline validation + persistent `Activate` checklist (#2).
2. **Make navigation safe:** Cursor-anchored clamped zoom, readout, Fit-to-Screen, minimap, and void-recenter guardrail (#4).
3. **Polish layout ergonomics:** Tinted canvas, adaptive dot grid, snap/alignment guides, and one-click auto-layout (#6).
