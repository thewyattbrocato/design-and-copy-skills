Ranked from highest to lowest impact, ordered by whether the flaw **blocks core usage**, **breaks graph comprehension**, or **degrades navigation and ergonomics**.

---

### 1. Critical (P0) — 4×4px untyped ports with silent wire drop
> *Spec: Ports are 4×4px grey dots with no hover expansion and no data-type rules; dragging CSV string output into a numeric threshold input disappears silently on drop.*

- **What's broken:**
  - **Physically unusable target:** A 4×4px dot is 1/36th the area of WCAG 2.2 SC 2.5.8's minimum **24×24px** target size. Users miss drops repeatedly and mis-click nearby edges.
  - **Zero affordance:** Grey, unlabelled dots don't distinguish inputs vs. outputs, required vs. optional ports, connected vs. open ports, or expected data types.
  - **Silent failure mimics data loss:** Letting users complete an invalid drag only to vanish the wire on drop gives zero diagnostic feedback—it reads as a broken UI, not a type mismatch.
- **Concrete fixes:**
  - Keep the visible port at ~10–12px (expanding to 14–16px on hover/active drag), wrapped in an invisible **24–32px hit area**.
  - Encode **data types** with color **plus** shape or glyph (never color alone, per WCAG 1.4.1)—e.g., `dataset/table`, `string`, `number`, `boolean`, `json`—and show type labels on hover or when zoomed in.
  - **Validate live while dragging:** Highlight compatible target ports (magnetic snap within ~20–24px) and dim/disable incompatible ones with a `not-allowed` cursor and floating tooltip (*"Expected `number`, got `string (CSV)`"*).
  - If dropped on an incompatible port, **do not silently vanish**: either snap back with a brief shake + anchored inline explanation, or offer a quick-fix action (e.g., *"Insert Cast / CSV Parser node"*).

---

### 2. Critical (P0) — `Activate` fails with an ephemeral, non-actionable toast
> *Spec: Clicking `Activate` on a 14-node pipeline with an unconfigured node pops a 3-second toast reading `Fix errors before activating`.*

- **What's broken:**
  - **Hard workflow dead end:** Users know *something* failed, not *which node*, *which field*, or *why*. Once the 3-second toast disappears, even the reminder is gone.
  - **Late, single-pass feedback:** Errors only surface when trying to activate instead of continuously as users build, and the message hides whether there is 1 error or 9.
- **Concrete fixes:**
  - Run **continuous validation** on change (schema + required fields + connectivity + DAG cycles) and render persistent error badges (`!`) and counts directly on offending nodes, with inline field errors inside the inspector.
  - Reserve auto-dismissing toasts strictly for **non-blocking confirmations** (e.g., *"Draft saved"*, *"Pipeline activated"*).
  - On `Activate` with errors: block activation and open a **persistent Validation Issues drawer/panel** listing *all* errors (and warnings separately) with node name, field name, and rule message.
  - Make every row clickable to **pan & center the node, select it, open its inspector, and focus the exact invalid input**. Add a `Go to first error` shortcut and disable or visually indicate blocked status on the `Activate` CTA with an error count (e.g., `Activate (2 errors)`), while still allowing click-to-reveal-issues.

---

### 3. High (P1) — All 10 config inputs embedded on every node card
> *Spec: Credentials, SQL textarea, batch size, retry count, timeout, schedule, tags, owner, alerts, and notes live directly on the canvas face.*

- **What's broken:**
  - **Destroys DAG legibility:** A single card balloons to ~500–800px tall. A 14-node pipeline can't fit on one screen at readable scale, turning a visual flow builder into a giant wall of forms.
  - **Input/canvas event conflicts:** Scrolling inside a SQL textarea fights canvas zoom/pan; clicking to drag a node accidentally focuses dropdowns or inputs.
  - **Performance & clutter:** Mounting 140+ live form controls (and 14 code editors) slows pan/zoom, increases accidental edits, and gives `notes` the same visual weight as `credentials` and `SQL`.
- **Concrete fixes:**
  - Render **compact summary cards** (~240–280px wide, ~80–120px tall): status indicator, icon + node type, editable title, 1–2 line key summary (e.g., source table / SQL snippet / schedule badge), port handles, and error badge.
  - Move all 10 inputs out of the canvas face into a **progressive-disclosure inspector** grouped by frequency:
    - *Core* (expanded): credentials, SQL/query, key config
    - *Execution* (collapsed): batch size, retries, timeout, schedule
    - *Governance & Meta* (collapsed): owner, tags, alerts, notes
  - Offer an expandable/docked SQL editor (code editor with syntax highlighting & schema autocomplete) only on demand.
  - Show a compact credential alias or lock icon on the card, never live dropdown controls.

---

### 4. High (P1) — Blocking centered modal hides the graph on `Edit Advanced`
> *Spec: Clicking `Edit Advanced` pops a centered blocking modal with a dark backdrop covering the whole canvas.*

- **What's broken:**
  - **Blind configuration:** Advanced ETL edits (SQL joins, field mappings, retry tuning, schema casts) require seeing **upstream outputs, downstream expectations, sibling node names, and error badges** simultaneously.
  - **High switching cost:** Users constantly close the modal to check a neighboring node, reopen it, close it again, and lose their place—while the dark backdrop breaks spatial memory.
- **Concrete fixes:**
  - Replace the centered modal with a **non-blocking, resizable right-hand inspector drawer** (~360–440px wide, no backdrop dimming) that keeps the canvas interactive.
  - Support **switching selection directly on the canvas** while the drawer stays open (updating live, autosaving or warning cleanly if dirty), plus a pin/compare mode if users inspect two nodes side by side.
  - Reserve bottom-docked or split-pane expansion solely for large SQL/code editing so at least the DAG context stays visible and pannable above it.
  - Use blocking modals only for irreversible confirmations (e.g., deleting a live pipeline or breaking a production schedule).

---

### 5. Medium (P2) — Disorienting, unbounded mousewheel zoom with no controls
> *Spec: Mousewheel always zooms toward canvas center; no zoom bounds, no readout, no Fit-to-Screen.*

- **What's broken:**
  - **Lost target:** Zooming around canvas center pushes the node under the cursor off-screen, forcing constant pan-zoom-pan corrections.
  - **Unrecoverable zoom states:** Without min/max bounds, users accidentally zoom to `0.01%` or `50,000%` and lose sight of the pipeline entirely—with no readout to diagnose it and no `Fit to Screen` to recover.
  - **Trackpad ergonomics:** Treating every wheel event as zoom breaks standard two-finger pan vs. pinch-to-zoom expectations.
- **Concrete fixes:**
  - **Cursor-anchored zoom:** Keep the world coordinate beneath the pointer fixed during zoom:
    ```text
    worldX = (cursorX - tx) / scale
    tx'    = cursorX - worldX * newScale
    ```
  - **Clamp zoom bounds** (e.g., `15%`–`300%`, or `10%`–`400%`) and apply semantic zoom / LOD below ~40% (hide secondary text, simplify ports) so zoomed-out graphs stay legible.
  - Distinguish input devices: pinch / `Ctrl+wheel` / `Cmd+wheel` zooms; standard wheel/trackpad swipe pans (or expose a pan-vs-zoom wheel toggle in preferences).
  - Add a persistent bottom-left/right **viewport control bar**: `−`, clickable zoom readout (`100%` resets or opens presets), `+`, **`Fit to Screen`** (`F` or `Shift+1`, with 10–15% padding and max auto-zoom capped at `100%`), plus a toggleable minimap for graphs over ~10 nodes.

---

### 6. Medium-Low (P3) — Blank `#FFFFFF` infinite canvas with no grid or snap
> *Spec: Infinite `#FFFFFF` canvas, no background grid, no alignment snap.*

- **What's broken:**
  - **No motion or scale cue:** Panning or zooming across pure `#FFFFFF` gives no parallax or distance reference, making the canvas feel frozen or drifting.
  - **Low figure-ground contrast:** White cards on a `#FFFFFF` canvas blur together without heavy borders or shadows.
  - **Messy DAG layout:** Manual freehand placement yields jagged wires, misaligned columns, and harder peer reviews.
- **Concrete fixes:**
  - Use a subtle off-white canvas surface (e.g., `#F8FAFC` / `#F5F6F8`) so `#FFFFFF` node cards pop cleanly with a light `1px` border and subtle elevation shadow (with matching dark-mode tokens).
  - Add a **subtle dot grid** (e.g., `16px` or `20px` spacing in `#CBD5E1` / `#E2E8F0`) that pans/scales with the viewport and fades out smoothly at low zoom to prevent moiré artifacts.
  - Enable **snap-to-grid** by default (toggleable; hold `Alt`/`Option` to bypass during a drag) plus **dynamic alignment guides** (edge/center snap lines) while moving nodes.
  - Add a one-click **`Auto-layout`** button (layered DAG layout, e.g., ELK/Dagre) to cleanly organize imported or sprawling pipelines.

---

### Compounding Failure Modes
These bugs amplify each other in practice:
- **Unrecoverable blank-screen trap:** Blank `#FFFFFF` canvas (#6) + unbounded center-zoom (#5) + no `Fit to Screen` lets one stray scroll strand users on an empty white screen with zero cues to get back.
- **Scroll-wheel hijacking:** Embedded SQL textareas (#3) + unguarded mousewheel zoom (#5) means scrolling over a node zooms the whole canvas (or vice versa) depending on cursor drift.
- **Error blind spot:** Blocking modal (#4) + non-linking 3s activation toast (#2) + silent type drops (#1) gives users no persistent, contextual surface to debug why a pipeline won't connect or activate.

### Key Gaps Missing From the Spec
Before handing this to engineering, also define:
1. **Undo / redo & autosave** (with draft vs. active version separation so editing doesn't break a running schedule).
2. **DAG guardrails** (cycle detection, orphaned-node warnings, multi-select/box-select, copy/paste, and delete confirmation for nodes with active downstream dependents).
3. **Keyboard & screen-reader accessibility** (tabbing between nodes/ports, keyboard-driven connecting, arrow-key nudging, ARIA announcements for port compatibility and validation errors).
4. **Live edge inspection & dry-run preview** (row counts/sample schema on edges so users can validate data shapes without deploying).
5. **Scale target** (confirm target ceiling beyond 14 nodes—e.g., 100+ nodes requires viewport virtualization, collapsible subgraphs/groups, and search/jump-to-node via `Cmd/Ctrl+K`).
