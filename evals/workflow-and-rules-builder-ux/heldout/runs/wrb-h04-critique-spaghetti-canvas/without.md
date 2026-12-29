Ranked from **highest to lowest impact**, based on how severely each flaw blocks building, debugging, or shipping an ETL pipeline (especially at 14+ nodes).

---

### 1. Ports: 4×4px grey dots, no type rules, silent wire drops *(Critical — breaks core interaction)*
**What's broken:**
- **Unusable hit target:** 4×4px fails Fitts’s Law and WCAG 2.2 SC 2.5.8 (24×24px minimum target size). At <100% zoom or on a trackpad, dragging accurately onto a 4px dot becomes guesswork.
- **No type affordance:** Identical grey dots hide port direction, cardinality, and data type (`string`/CSV vs `number` vs `dataset`).
- **Silent failure on invalid drop:** Dropping a raw CSV string into a numeric threshold erases the wire with zero feedback. Users assume lag or a missed click, retry repeatedly, or think the connection succeeded.

**Concrete fixes:**
- **Separate visual size from hit area:** Render an 8–10px visual dot (enforcing a minimum screen-space size when zoomed out) inside an invisible **24×24px–32×32px screen-space hit target** with magnetic snapping (~20–28px radius). Expand the dot to 12–14px on hover and show a tooltip with port name + type (`threshold: number`).
- **Encode types with color + shape** (not color alone for accessibility): e.g., table/stream = blue rounded square, string = green diamond, number = purple circle, boolean = amber triangle, optional = hollow outline.
- **Validate during drag:** On drag start, keep compatible targets bright/snappable and dim incompatible ones (`opacity: 0.35`, `cursor: not-allowed`). Hovering an incompatible port displays an inline reason (*"Expected `number`, got `string (CSV)`"*).
- **Never fail silently on drop:** Briefly spring back/shake the invalid wire (200–300ms) and show a clear inline message or popover: *"Type mismatch: `string` → `number` — [Insert Parse/Cast node] | [Cancel]"*. Allow dropping onto a node body to auto-connect its sole compatible port, and dropping onto empty canvas to open a quick-add menu filtered to compatible nodes.

---

### 2. `Activate` validation: 3-second unlinked toast *(Critical — hard dead-end at publish)*
**What's broken:**
- **Zero actionability:** *"Fix errors before activating"* doesn't say how many errors exist, which node(s) failed, which field is invalid, or why.
- **Ephemeral auto-dismiss:** A 3-second toast vanishes if the user looks away and fails WCAG 2.2.1 (Timing Adjustable).
- **Late, whack-a-mole discovery:** Errors aren't visible before clicking `Activate`, and on a 14-node graph users have to inspect every node manually to find the broken one.

**Concrete fixes:**
- **Live continuous validation:** Validate node configs as users edit (debounced). Show a red error badge with count on broken node cards (e.g., `2`) and distinguish **blocking errors** (red) from **warnings** (amber).
- **Keep `Activate` clickable to surface problems** (paired with a live status pill like `3 errors` beside it) instead of silently failing or greying out the button with no explanation.
- **Persistent, navigable Validation Drawer:** Clicking `Activate` with errors (or the error pill) opens a dockable list that stays open until dismissed/resolved. Group every error across all nodes with: **node name**, **field name**, **plain-language reason**, and a **Jump to node** action that pans/zooms to the node, pulses a highlight ring, opens its inspector, and focuses the offending input.

---

### 3. All 10 inputs embedded directly on every node card *(High — kills readability & hijacks controls)*
**What's broken:**
- **Destroys graph legibility:** 10 controls (especially a multi-line SQL textarea) turn each node into a miniature form. At 14 nodes, the pipeline can't fit on screen at a readable scale.
- **Event & shortcut collisions:** Embedded textareas, dropdowns, and scrollbars fight canvas pan/zoom (mousewheel scrolls SQL instead of zooming, or vice versa), dragging a node accidentally focuses text, and `Backspace`/`Delete`/`Ctrl+Z` becomes ambiguous between editing text and editing the graph.
- **Wrong scope & DOM bloat:** `schedule` usually belongs at the pipeline/trigger level rather than duplicated on 14 nodes; `tags`, `owner`, `alerts`, and `notes` are low-frequency metadata that crowd out execution identity. Mounting 140+ live form controls also degrades pan/zoom performance.

**Concrete fixes:**
- **Compact canvas cards (~200–240px wide × 72–110px tall):** Show only what helps read topology and health:
  1. Node icon, type label, and concise user-defined title
  2. Status/validation badge (configured, warning, error count, last run)
  3. 1–2 line summary (e.g., `postgres_prod • batch 1,000` or `Not configured`)
  4. Typed input/output ports + short port labels
- **Move all configuration into a side inspector** (grouped into *Config*, *Reliability*, *Metadata* tabs/accordions). Promote `schedule` to a **Pipeline Trigger / Schedule** setting (with an optional per-node override badge only if per-node scheduling is truly required).
- **Add semantic zoom (LOD):** Below ~45–50% zoom, collapse card interiors to icon + title + status dot + ports so high-level flow stays readable.

---

### 4. Mousewheel zooms to center; no bounds, no readout, no Fit-to-Screen *(Medium-High — strands users)*
**What's broken:**
- **Zoom-to-center** shoves the node you're inspecting off-screen on every wheel tick, forcing constant zoom → pan → zoom thrashing.
- **Unbounded zoom** lets users scroll out until the graph is a subpixel speck or zoom in until a single color fills the viewport—effectively losing their pipeline.
- **No readout or reset:** Users can't tell whether text is illegible because of font size or being stuck at `28%`, and have no one-click return to `100%` or the full graph.

**Concrete fixes:**
- **Cursor-anchored zoom:** Recalculate viewport translation (`tx, ty`) on each wheel/pinch step so the world coordinate beneath the cursor stays pinned under the cursor.
- **Clamp zoom bounds:** Enforce a hard floor (`15%–25%`, or dynamic floor fitting the bounding box with margin) and ceiling (`200%–300%`).
- **Add a compact zoom toolbar** (bottom corner): `–` | clickable **zoom % readout** (`100%`, click for presets `50% / 100% / 200%`) | `+` | **Fit-to-Screen** (auto-frames all nodes with 10–15% padding, capped at `100%` so tiny graphs aren't over-magnified). Wire standard shortcuts: `Cmd/Ctrl+0` (100%), `Shift+1` (Fit all), `Shift+2` (Fit selection).
- **Auto-fit on initial load**, disambiguate trackpad pan vs pinch/`Cmd+wheel` zoom (with a mouse-wheel preference toggle), and consider a toggleable **minimap** once a pipeline exceeds ~10–12 nodes.

---

### 5. `Edit Advanced` opens a centered blocking modal with dark backdrop *(Medium — destroys editing context)*
**What's broken:**
- **Hides reference context:** Advanced ETL configuration (SQL, joins, retry/timeout tuning, alert rules) depends on seeing upstream column names/types, downstream consumers, and sibling node naming conventions—all blacked out behind the backdrop.
- **Prevents rapid inspection:** Users can't click node B to check its output while editing node A; they have to close, inspect, memorize/copy, and reopen.
- **Unnecessary discard friction:** Accidental backdrop click or `Esc` risks dropping unsaved SQL edits, while explicit Save/Cancel slows iterative tuning.

**Concrete fixes:**
- **Use a non-blocking, resizable right-hand Inspector drawer** (`360–440px` default, resizable up to ~50% viewport for SQL), with **no backdrop dim**. Clicking another node immediately loads it (auto-save draft with undo/redo or clear dirty-state indicators instead of modal Save/Cancel gates).
- **Switch to `Advanced` in-place via drawer tabs** (`Basic` / `Advanced` / `Schema` / `History`) and highlight the selected node's direct upstream/downstream connections on the canvas (auto-panning the selected node out from under the drawer if covered).
- **For long SQL editing:** Provide an *"Expand editor"* toggle that widens the drawer or docks a bottom split-pane while keeping the graph and upstream schema referenceable—never a dimmed fullscreen modal.

---

### 6. Blank `#FFFFFF` infinite canvas with no grid or alignment snap *(Low-Medium — poor orientation & layout hygiene)*
**What's broken:**
- **No motion or scale cues:** Panning empty white space feels frozen—users can't tell how far they moved or what zoom level they're at.
- **Drifty, messy layouts:** Without grid snap or alignment guides, nodes sit a few pixels off-axis, creating jagged wires that slow scanning on 14+ node DAGs.
- **Weak figure-ground separation:** Pure `#FFFFFF` canvas blends into white node cards unless paired with heavy shadows/borders.

**Concrete fixes:**
- **Tinted surface + adaptive dot grid:** Use `#F7F8FA` (or dark slate in dark mode) so `#FFFFFF` cards stand out with subtle `1px` borders (`#E2E6EC`). Render a low-contrast dot grid (`16px` or `20px` world spacing) that adjusts stride or fades out below ~30% zoom to avoid moiré noise.
- **Snap + smart guides:** Snap drags to an `8px`/`16px` grid (hold `Alt` to temporarily bypass) and display dashed edge/center alignment guides and equal-spacing cues against nearby nodes.
- **One-click Auto-Layout + pan guardrail:** Add a layered `Auto-Layout` button (Dagre/ELK, left-to-right) so users can tidy 14+ nodes instantly, and constrain infinite panning to a generous margin around the graph bounding box (or show an off-canvas indicator pointing back to the pipeline).

---

### Why these compound together
At 14 nodes, these flaws multiply each other: **10 embedded inputs** bloat the graph → **unbounded center-zoom + blank `#FFFFFF` canvas + no Fit-to-Screen** make it easy to lose the graph entirely → **zooming out far enough to see everything shrinks 4×4px ports out of reach** → **the 3-second unlinked toast** forces users to hunt manually across giant cards while **blocking modals** strip away context every time they inspect a node. Fixing **#1–#3 first** removes the core blockers; **#4–#6** make the canvas navigable and pleasant at scale.
