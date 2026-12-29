### Impact Ranking (Highest → Lowest)

Ranked by **task blockage & silent failure**, **security/context exposure**, **frequency of friction during core editing**, and **compounding blast radius** on a 16+ node graph.

| Rank | Severity | Spec Defect | Primary Impact |
| :--- | :--- | :--- | :--- |
| **1** | **P0 · Critical** | 5×5px untyped connection ports; silent wire vanish on invalid drop | Breaks core authoring on every drag, violates **WCAG 2.2 SC 2.5.8** (24×24px minimum target), and hides type errors behind silent failure—users cannot tell a missed hitbox from a `boolean → array` mismatch. |
| **2** | **P0 · Critical** | `Deploy` flashes a 4s generic `Cannot deploy invalid graph` banner | Hard-blocks production releases with zero attribution, zero navigation, and an auto-dismissing error (fails **WCAG SC 3.3.1** Error Identification). Forces an `O(N)` manual audit across 16 nodes to find 2 broken steps. |
| **3** | **P1 · High** | All 12 controls embedded directly on every node card (incl. `auth token` & SQL) | Collapses DAG legibility at 16 nodes into a wall of forms; exposes `auth token` on the canvas surface (shoulder-surfing/screenshot/export risk if visible or unmasked); mixes node, trigger, secret, and ops scopes; and duplicates the `Configure` surface. |
| **4** | **P1 · High** | Centered `Configure` modal with dark backdrop obscuring the graph | Destroys upstream/downstream topology context precisely when editing SQL, checking schemas, or comparing SLAs/timeouts; turns debugging Defect #2 into repeated modal thrashing; conflicts with Defect #3's inline controls. |
| **5** | **P2 · Medium-High** | Viewport-center, unbounded zoom with no `%` readout or Fit-to-Screen | Fights cursor intent and spatial memory; allows zooming into blank extremes with no recovery control—stranding users completely when combined with Defect #6. |
| **6** | **P2 · Medium** | Infinite blank white plane with no grid, snap, or spatial cues | Weak figure-ground contrast against light cards, no pan/zoom motion reference, and misaligned layouts. Lowest standalone blocker, but directly amplifies #5's disorientation and #3's clutter. |

#### Why the defects compound
- **#3 + #4 (Contradiction):** Embedding all 12 controls *and* providing a `Configure` modal creates two competing editors with state-sync drift risk.
- **#2 + #4 (Release bottleneck):** Finding 2 broken nodes in a 16-node flow requires repeatedly opening/closing a full-screen backdrop modal that hides the graph after a 4-second banner has already disappeared.
- **#5 + #6 (Void trap):** Unbounded zoom with no readout or Fit-to-Screen on a featureless white plane leaves zero visual cue of direction or scale once the graph leaves the viewport.
- **#1 + #2 (Silent authoring debt):** Untyped, silently dropped wires prevent valid connections early while validation only surfaces vaguely at `Deploy`.

---

### Concrete Unified Fixes

Rather than six isolated patches, unify the studio around **four shared systems** that eliminate each defect and the contradictions between them.

#### 1. Single-Surface Node Card + Docked Inspector *(fixes #3 and #4, removes duplication)*
Separate **topology & status** (canvas) from **configuration** (inspector), eliminating the dual-surface conflict:

- **Compact canvas node card** (fixed width ~240–280px, minimal height):
  - Show only: step type icon, editable name, short ID, validation badge (error/warning count), and 1–2 compact status pills/previews (e.g., `secret://warehouse-prod`, truncated table/query target, `dry-run` badge when on, custom SLA pill if overridden).
  - **Zero form inputs and zero raw secrets on the canvas face.**
- **Non-modal right-side docked inspector drawer** (~360–420px, resizable, closes with `Esc`, **no backdrop**):
  - Selecting a node (or clicking `Configure` / pressing `Enter`) opens the inspector *beside* the live graph so users can inspect upstream outputs, click sibling nodes to compare settings, and keep DAG flow visible.
  - Auto-pan slightly if the selected node would be hidden under the drawer.
- **Re-scope all 12 controls** instead of rendering all 12 on every node:

| Control | Canonical Home | Why |
| :--- | :--- | :--- |
| `auth token` | Inspector → **Credentials** (secret-manager ref picker only, e.g., Vault/KMS ID; masked, write-only) | Keeps credentials out of canvas snapshots, screen shares, and graph JSON exports. |
| `SQL query box` | Inspector → **Execution** (with expandable code-editor panel for long queries) | Preserves card height and gives real syntax/error editing space. |
| `concurrency cap`, `backoff curve`, `timeout` | Inspector → **Execution → Advanced** (collapsed with sensible defaults; only shown if applicable to step type) | Reduces noise across standard nodes. |
| `dry-run toggle` | Top toolbar run mode (or Execution tab; reflected as a badge on the card when active) | Usually a run/test mode, not permanent node clutter. |
| `cron schedule` | **Workflow Settings / dedicated Trigger node** | Prevents 16 steps from holding conflicting schedules. |
| `owners`, `Slack channel`, `tag list`, `SLA target` | **Pipeline defaults** with optional per-node override in Inspector → **Ops** | Eliminates repetitive config across 16 steps; warns (doesn't hard-block) if optional metadata is blank. |
| `version note` | **Deploy confirmation / Version history** (or Ops tab) | Belongs to a published snapshot, not the node face. |

---

#### 2. Typed Port Registry + Accessible Connection Engine *(fixes #1, feeds #2)*
- **Target size & expansion:** Keep a compact resting glyph (~8–10px dot inside a 12px ring), but expand the **interactive hit area to ≥24×24px** (WCAG SC 2.5.8; ~28–32px magnetic snap zone during wire drag). On hover/focus or drag-start, visibly expand the port ring and show the port name + type label (e.g., `has_rows : bool`).
- **Non-color type encoding (WCAG SC 1.4.1):** Pair type color with distinct port **shape/icon** (e.g., diamond = `bool`, square = `array<T>`, circle = `scalar`, stacked/bar = `table/stream`) so compatibility is legible without relying on color alone.
- **Live drag-time validation (zero silent drops):**
  - Validate against a single port-type schema registry (`boolean`, `number`, `string`, `json`, `array<T>`, `table/stream`, with explicit coercion rules if any).
  - On drag start, **highlight compatible targets** and **dim incompatible targets** (`cursor: not-allowed`).
  - Hovering an incompatible target (e.g., `boolean → array<row>`) displays an anchored tooltip naming both types and the reason—plus an optional quick fix (e.g., `Insert Transform/Wrap node`) where a valid adapter exists (WCAG SC 3.3.3).
  - On invalid drop, animate a brief snap-back **and** announce the failure via an `aria-live` status message (`Connection rejected: boolean output cannot connect to array input`). Dropping on empty canvas opens a type-filtered "Add compatible node" quick-picker instead of vanishing.
- **Keyboard authoring (WCAG SC 2.1.1):** Allow tabbing to ports, pressing `Enter`/`Space` to start a link, cycling only compatible targets, and pressing `Enter`/`Esc` to commit or cancel.

---

#### 3. Shared Live Validation Engine + Persistent Diagnostics *(fixes #2, integrates #1, #4, #5)*
Run **one validator** in three places: continuously on edit (debounced ~200–300ms), synchronously on `Deploy` click, and server-side on deploy submission.

- **Separate severities:** Hard **Errors** block deploy (missing required credential ref, empty SQL, port type mismatch, cycle, dangling required input). **Warnings** do not deadlock deploys (e.g., missing Slack channel or version note).
- **Replace the 4-second banner with 4 synchronized, persistent surfaces** on the 16-node / 2-broken-node flow:
  1. **On-node canvas badge:** Red border + error count badge directly on both broken nodes (still visible when zoomed out).
  2. **Persistent `Problems` drawer (bottom/side, never auto-dismisses):** Lists `Deploy blocked — 2 nodes with errors`, naming each **node title + ID**, **exact field/port**, **fix instruction**, and a **`Focus`** action.
  3. **Auto-focus & stepper on `Deploy` click:** Keep a persistent summary status (`2 errors block deploy` with `Prev / Next` issue controls and `F8` shortcut), open the `Problems` drawer, **auto-pan/zoom (`Fit Selection`) to the first broken node**, and open the docked inspector directly focused on the offending field. Clicking `Next` jumps straight to the second broken node.
  4. **Inline field errors:** Display the exact message beneath the invalid control inside the inspector.

---

#### 4. Shared Viewport Camera + Grounded Canvas *(fixes #5 and #6, powers #2's focus jump)*
- **Cursor-anchored zoom:** Pin the world point under the pointer during wheel/pinch zoom:
  ```text
  worldX  = (cursorX - panX) / zoom
  newZoom = clamp(zoom * factor, 0.15, 2.5)   // 15%–250% bounds
  newPanX = cursorX - worldX * newZoom
  // same for Y
  ```
  Distinguish trackpad pan vs. `Ctrl/Cmd + Wheel` zoom (with mouse-wheel zoom configurable).
- **Camera HUD + recovery controls:**
  - Compact zoom pill: `−` | editable **`%` readout** with presets (`25%`, `50%`, `100%`, `Fit to Screen`, `Fit Selection`) | `+`.
  - Shortcuts: `Shift+1` / `Cmd/Ctrl+0` (**Fit to Screen**, reserving padding for the open inspector width), `Shift+2` (Fit Selection), `Cmd/Ctrl+1` (100%).
  - **Void guard:** If zero nodes intersect the viewport, display a centered floating **`Back to workflow`** button.
  - **Collapsible minimap (bottom-right):** Shows overall graph bounds, current viewport rectangle, **and red markers for invalid nodes** from the validation engine—clicking jumps directly to them.
- **Semantic Level-of-Detail (LOD):** Below ~45% zoom, hide minor pills/secondary text and keep node title, icon, crisp edges, and error borders legible so zoomed-out views stay readable.
- **Grounded plane, adaptive grid, and alignment:**
  - Replace pure white with a low-contrast tinted canvas (e.g., `#F7F8FA` light / equivalent dark surface) so white `#FFFFFF` node cards with 1px border + soft shadow pop cleanly.
  - Render a subtle **scale-adaptive dot grid** (e.g., 16px world spacing that steps/fades across zoom thresholds) for immediate pan/zoom feedback without moiré.
  - Enable toggleable **snap-to-grid** (with `Alt`/`Option` hold to bypass temporarily), **dynamic center/edge alignment guides** when dragging near sibling nodes, and a one-click **`Auto-layout`** (left-to-right DAG layout) for cleaning up 16+ node graphs.

---

### Acceptance Checks to Gate the Redesign
- Dragging any node port works reliably at 50%, 100%, and 150% zoom with ≥24×24px hit targets; `boolean → array` never disappears silently and explains the mismatch visually and to screen readers.
- Zero raw credentials or editable form inputs appear on the canvas surface; opening `Configure` keeps ≥65% of the graph interactive and visible.
- Zooming from `15%` to `250%` over a node keeps that exact point pinned under the cursor; `Fit to Screen` frames all 16 nodes cleanly even with the inspector drawer open.
- Clicking `Deploy` on a 16-node graph with 2 unconfigured steps persists until fixed, names both nodes and exact fields, jumps directly to step #1's invalid field, and advances to step #2 in one click/keystroke.

If you'd like, I can turn this into a concrete component/state-schema spec (e.g., port type registry, validation error JSON contract, and React/canvas layout specs) for your frontend team.
