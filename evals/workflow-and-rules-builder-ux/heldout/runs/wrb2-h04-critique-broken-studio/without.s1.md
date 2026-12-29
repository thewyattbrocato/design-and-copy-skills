Ranked by **blast radius across every workflow, silent-failure/security risk, hard task blockage, and accessibility compliance** (WCAG 2.2.1, 2.5.8, 1.4.1). All six defects are addressed by **four interlocking subsystems** rather than isolated patches.

### Ranked Defect Summary

| Rank | Severity | Spec Defect | Primary Failure Mode | Unified Fix Subsystem |
|---:|---|---|---|---|
| **1** | **Critical** | 12 controls embedded on every node face | Credential exposure (`auth token`), accidental live mutations (`dry-run`/SQL), 192 live controls on a 16-node graph, scroll-hijack conflicts | Node Card & Docked Inspector |
| **2** | **Critical** | 5×5px untyped ports with silent wire drop | Graph authoring blocked; ~23× under minimum target area; silent `boolean → array` rejection looks like a UI bug | Typed Port & Edge Engine |
| **3** | **High** | 4-second `Cannot deploy invalid graph` banner | Hard deploy blocker with ephemeral, non-actionable feedback; forces manual hunting across 16+ nodes | Validation & Pre-Flight Engine |
| **4** | **High** | Centered modal with dark backdrop obscuring graph | Severs upstream/downstream lineage context needed while authoring SQL, timeouts, and SLAs; causes open/close thrashing | Node Card & Docked Inspector |
| **5** | **Medium–High** | Viewport-center, unbounded zoom; no `%` or Fit-to-Screen | Target drifts off-screen; users get lost in empty space with no scale indicator or recovery action | Spatial Canvas & Viewport |
| **6** | **Medium** | Blank white plane with no grid or alignment snap | Zero pan/motion anchor (especially near empty space); sprawling, misaligned DAGs and crossed wires | Spatial Canvas & Viewport |

---

### Detailed Audit (Highest → Lowest Impact)

1. **All 12 configuration controls embedded on every node card** *(Rank 1 — Critical)*
   - **Security & safety:** Rendering `auth token` on the canvas exposes credentials in screen shares, screenshots, and shoulder-surfing. Live `dry-run` toggles and SQL inputs on draggable cards invite accidental production edits while panning or selecting.
   - **Scale & comprehension:** A 16-node graph renders **192 concurrent interactive controls**, drowning out DAG topology (branches, fan-in, execution order) and inflating card sizes so graphs cannot fit at readable scale.
   - **Interaction collision & perf:** Scrolling over a `SQL query box` or `tag list` conflicts with canvas pan/zoom; mounting 16 rich editors degrades frame rate. This defect directly compounds #3, #5, and #6.

2. **5×5px connection ports with no hover expansion, type checks, or drop feedback** *(Rank 2 — Critical)*
   - **Target-size failure:** A 5×5px hit target (25 px²) is **~23× smaller in area** than the WCAG 2.5.8 minimum (24×24px = 576 px²), producing frequent miss-clicks—especially when zoomed out.
   - **Silent failure & no affordance:** Users cannot judge compatibility before or during drag. Dropping `boolean → array` silently vanishes with zero explanation, leaving users unable to distinguish a type mismatch from a missed pixel.

3. **4-second `Cannot deploy invalid graph` banner on a 16-node flow** *(Rank 3 — High)*
   - **Hard task blocker:** Deployment fails without naming the 2 broken nodes, counting issues, or identifying which fields are missing—forcing O(N) manual inspection across every card.
   - **Accessibility & persistence failure:** Auto-dismissing in 4 seconds violates WCAG 2.2.1 (Timing Adjustable) and fails slower readers and screen-reader users who miss the alert before they can act.

4. **Centered modal with dark backdrop for `Configure`** *(Rank 4 — High)*
   - **Context severance:** Writing a SQL query, verifying upstream fields, or calibrating `concurrency cap`, `timeout`, `backoff curve`, and `SLA target` requires seeing adjacent nodes and wiring. A dimming backdrop hides the exact reference context needed and forces repeated open → close → pan → open cycles across steps.

5. **Viewport-center, unbounded zoom with no `%` readout or Fit-to-Screen** *(Rank 5 — Medium–High)*
   - **Disorientation & irrecoverable state:** Zooming around viewport center pushes the node or port under the user's cursor out of view. Unbounded zoom lets users fall into microscopic voids or giant white patches with no numeric scale reference and no one-click recovery.

6. **Infinite blank white plane with no background grid and no snap** *(Rank 6 — Medium)*
   - **Lost spatial anchoring:** On a pure `#FFFFFF` surface, panning produces zero visual parallax or motion feedback (indistinguishable from a frozen app in sparse regions), and white node cards lack figure-ground separation. Lack of snapping creates messy layouts, crossed edges, and slower visual scanning.

---

### Concrete Unified Fixes

Rather than six independent patches, consolidate around **one shared graph model** (types + validation + geometry) driving **four coupled subsystems**.

#### A. Progressive-Disclosure Node Card & Non-Modal Inspector *(Fixes #1 and #4)*
- **Compact, read-only node cards** (fixed footprint, e.g., `264px` wide):
  - Header: connector icon, node name, persistent status pill (`Valid`, `2 errors`, `Warning`).
  - Summary strip (read-only badges only—zero live form inputs on the canvas): masked credential state (`Auth: Configured` / `Missing`), schedule summary (`0 */6 * * *`), concise query preview, and high-risk mode chips (amber `DRY-RUN`, `SLA: 15m`).
- **Non-modal, docked right Inspector drawer** (`380–440px` resizable, expandable to `~680px` for SQL editing, **no dimming backdrop**):
  - Graph stays visible, interactive, and pannable beside the drawer. Selecting another node switches the Inspector in place (auto-saving draft changes)—eliminating close/reopen thrashing.
  - Add an **Upstream Schema** preview tab sourced directly from connected input ports (auto-complete column names in the SQL editor).

**Exact placement for all 12 controls:**

| Control | Canvas Face (read-only cue) | Inspector Tab | Safeguard / UX Detail |
|---|---|---|---|
| `auth token` | `Auth: Configured / Missing` badge | **Core** | Secret/vault picker or write-only masked input; never shown plaintext on canvas |
| `SQL query box` | 1-line truncated preview (optional) | **Core** | Full editor with upstream schema autocomplete; expandable drawer width; never captures canvas scroll |
| `cron schedule` | Compact label (`Every 6h`) | **Core** | Builder + human-readable preview + next 3 run timestamps |
| `concurrency cap` | — | **Execution** | Numeric input with unit & inline range validation |
| `timeout` | — | **Execution** | Duration input (`s`/`m`/`h`) with upstream/downstream comparison hint |
| `backoff curve` | — | **Execution** | Preset/formula selector + tiny retry-delay curve preview |
| `SLA target` | Chip when set (`SLA: 15m`) | **Execution** | Duration input flagged if `< timeout × retries` |
| `dry-run toggle` | Prominent amber `DRY-RUN` pill when on | **Execution** | Confirm when switching `Dry-run → Live` on a deployed flow |
| `owners` | — | **Governance** | Multi-select user/team chips |
| `Slack channel` | — | **Governance** | Channel picker + test-notification action |
| `tag list` | Up to 2 chips + `+N` overflow | **Governance** | Editable token input |
| `version note` | — | **Governance** | Per-node draft note / carried into deploy summary |

---

#### B. Typed Port & Direct-Manipulation Engine *(Fixes #2; feeds schema into A & C)*
- **Accessible hit targets:** Render crisp `10–12px` resting visual glyphs inside a **minimum `24×24 CSS px` invisible hit target**, clamped in **screen space** (not world space) so targets never shrink below 24px when zoomed out. Expand visually to `16px` on proximity/hover with a tooltip showing `port_name : data_type`. Below `~40%` zoom, disable direct edge dragging with a hint to zoom in or select-to-connect.
- **Dual-encoded type system** (color + shape/glyph so meaning never relies on color alone, WCAG 1.4.1): e.g., `table` (square), `array` (diamond), `boolean` (circle), `object` (hexagon), `scalar` (hollow circle), `trigger` (triangle).
- **Guided drag & explicit rejection (no silent drops):**
  - On drag start, **highlight and magnetically snap** to compatible input ports; **dim incompatible and cycle-forming ports** (`35%` opacity, dashed ring, `not-allowed` cursor).
  - If dropped on an incompatible port (e.g., `boolean → array`), animate the wire snapping back, flash the target port border in semantic error red, and display a **persistent-until-dismissed inline popover** right next to the port:
    > `Cannot connect boolean → array (expected array<row>).` + optional quick-action **`Insert Transform node`** / `Dismiss`.
- **Keyboard parity:** Support click-to-connect (activate source port → navigate compatible inputs → `Enter`) with `aria-live="polite"` status announcements.

---

#### C. Single-Source Validation & Pre-Flight Deployment Engine *(Fixes #3; drives A, B, & D)*
- **One reactive validator** powers port checks, card status pills, Inspector inline field errors, minimap markers, and the `Deploy` gate—no divergent rules.
- **Ambient pre-flight visibility:**
  - Toolbar displays a live status pill next to `Deploy` (e.g., `2 blocking errors · 1 warning` vs. `Ready to deploy`).
  - Broken nodes display a persistent red border/badge on the canvas and red dots on the minimap.
- **Persistent, navigable failure state:**
  - Keep `Deploy` clickable when invalid (`aria-disabled="true"` diagnostic pattern, not silently dead).
  - Clicking `Deploy` on an invalid graph replaces the 4-second toast with a **persistent, collapsible Pre-Flight Problems panel** (docked bottom strip, never covering the graph center; stays open until resolved or dismissed):
    - Lists exact node name, step index, and every blocking field (e.g., `extract_orders — Missing Auth token; empty SQL query`).
  - Clicking any problem row (or pressing `F8` / `Next error`) triggers a coordinated action across all subsystems:
    1. **Viewport (D)** pans & zooms to center the broken node inside the *safe frame* (subtracting open Inspector and Problems panel sizes).
    2. **Canvas (A)** selects and rings the node.
    3. **Inspector (A)** opens directly to the matching tab (`Core` / `Execution` / `Governance`).
    4. **Field** receives keyboard focus with the inline error visible.
  - Errors clear live as fields are fixed (`2 → 1 → 0`), immediately revealing **`Deploy now`**.

---

#### D. Bounded Spatial Canvas & Safe-Frame Viewport *(Fixes #5 and #6; underpins A, B, & C)*
- **Surface, grid, and depth separation:**
  - Switch canvas background from `#FFFFFF` to a low-contrast neutral (e.g., `#F8FAFC`) so elevated white node cards separate cleanly via border + subtle shadow.
  - Render a **world-space dot/line grid** (e.g., `16px` minor, `96px` major) with **LOD fading** (hide minor grid below `50%` zoom to prevent moiré; keep subtle major lines down to `25%`) plus a faint origin crosshair and a **corner minimap** showing the viewport rectangle and validation error dots.
- **Alignment & layout assistance:**
  - Snap dragged nodes to `16px` world units with live smart guides (edges, centers, equal spacing). Allow `Alt`/`Option` to temporarily bypass snap.
  - Provide a one-click **`Auto-layout`** (left-to-right topological DAG rank layout) for cleaning up 16+ node graphs.
- **Cursor-anchored, bounded zoom & recovery bar:**
  - Anchor zoom strictly to the **pointer position** (world point under cursor stays fixed).
  - Separate input gestures cleanly: trackpad scroll pans by default; `Cmd/Ctrl + wheel` or pinch zooms (with a mouse-wheel preference toggle).
  - Clamp zoom to **`15%–250%`** with soft resistance at limits so users never enter an empty void.
  - Persistent compact viewport bar: `−` / clickable **`100%` readout** (presets: `50%`, `75%`, `100%`, `150%`, `Zoom to Selection`, `Fit to Screen`) / `+` / **`Fit to Screen`** (`Shift+1`) / **`Snap`** toggle / **`Auto-layout`**.
- **Safe-frame framing:** Every `Fit to Screen` and `Focus Node` calculation subtracts the active width/height of the docked Inspector drawer and Problems panel so nodes are never hidden underneath chrome.

---

### How It Unifies: The 16-Node `Deploy` Failure Walkthrough

1. On a tidy, snapped, grid-backed graph, two unconfigured nodes already show red badges on the canvas and red dots on the minimap; the toolbar reads `2 errors`.
2. Clicking **`Deploy`** opens the persistent Problems panel naming both nodes and their missing fields—no vanishing 4-second toast.
3. Clicking the first row pans/zooms smoothly to that node inside the safe frame, opens the **non-modal** right Inspector on **Core** (keeping neighboring nodes visible), and focuses the missing `auth token` input.
4. Fixing both nodes clears the count to `0` live; **`Deploy now`** activates right in place.

### Quick Verification Checklist
- [ ] Zero plaintext secrets or live form inputs rendered on the canvas surface at any zoom level.
- [ ] Every port hit target measures `≥ 24×24 CSS px` in screen space even at `50%` zoom, and dropping `boolean → array` produces explicit non-transient feedback.
- [ ] `Fit to Screen` and `Focus Error Node` keep target nodes fully clear of the open Inspector drawer and Problems panel.
- [ ] Zoom stops cleanly at `15%` and `250%`, anchors on cursor position, and always displays the current percentage.
- [ ] Deploy errors persist until dismissed or resolved, never auto-hiding after 4 seconds.
