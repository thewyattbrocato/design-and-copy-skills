### Impact Ranking Overview

Ranked by **severity × frequency × recoverability**, with security exposure and cross-defect coupling factored in:

| Rank | Defect | Severity | Primary Failure Mode |
| --- | --- | --- | --- |
| **1** | 5×5px untyped ports; silent wire drops | **Critical** | Breaks the primary authoring verb continuously; fails target-size accessibility; zero distinction between missed drop and `boolean → array` mismatch. |
| **2** | 4s opaque `Deploy` error banner | **Critical** | Hard-blocks publishing with zero node identification or focus; auto-dismisses before users can act (compounds severely past 16 nodes). |
| **3** | 12 controls embedded on every node card | **High** | Collapses DAG legibility, exposes `auth token` on screen-shares/canvas renders, collides with pan/zoom input, and duplicates the `Configure` modal. |
| **4** | Centered `Configure` modal with dark backdrop | **High** | Destroys upstream/downstream graph context while editing and forces close–reopen loops across nodes; redundant with #3. |
| **5** | Viewport-center unbounded zoom, no % or Fit | **Medium** | Slides targets out from under the cursor, traps users in extreme empty zoom states, and omits camera primitives needed by #2 and #4. |
| **6** | Infinite blank white plane, no grid/snap | **Low–Medium** | Removes optical-flow feedback during pan, weakens card figure-ground contrast, allows panning into void, and leaves DAGs misaligned. |

---

### Unified Target Architecture

Instead of six patched point-fixes, unify them around **four shared subsystems** so every rule, panel, and camera action derives from one source of truth:

```text
Typed Schema Registry ──► Port Renderer & Live Drag Validator (#1)
                      └──► Continuous Validation Engine ──► Node Badges + Problems Drawer + Deploy Gate (#2)
                                                                       │
Camera Controller (#5, #6) ◄── focusNodes(ids, safeInsets) ────────────┘
  └─► Safe insets exclude open panels (#4) and keep content inside soft grid bounds (#6)

Docked Right Inspector (#3, #4) ◄── replaces BOTH embedded 12-control cards AND dark-backdrop modal
```

---

### Detailed Audit & Concrete Fixes (Highest → Lowest Impact)

#### 1. Connection Ports & Silent Type-Mismatch Drops — **Critical**
- **Why it's #1:** Occurs on every wiring action. A `5×5px` dot fails WCAG 2.2 SC 2.5.8 (`24×24px` minimum), scales to sub-pixel targets when zoomed out, and dropping `boolean → array` silently erases the wire—leaving users unable to tell a miss from a schema error or learn valid data contracts.
- **Unified fix (Typed Schema Registry + Port Interaction):**
  - **Screen-space hit targets:** Render resting ports at `8–10px`, expand visually to `14–16px` on hover/drag-proximity, and attach a magnetic invisible hit zone **clamped to ≥ `24×24px` (`28–32px` recommended) in screen pixels** regardless of zoom level.
  - **Redundant type encoding:** Assign each data type (`dataset/table`, `array`, `record`, `scalar`, `boolean`, `trigger`) a distinct **shape + color + hover label** (colorblind-safe).
  - **Three-state drag feedback (zero silent drops):**
    - On drag start: mute incompatible ports, highlight and magnetically snap compatible targets with a live type chip.
    - On hovering an incompatible port: show a `not-allowed` ring + inline cursor tooltip naming the exact mismatch (`Cannot connect Boolean → Array`), plus a quick-insert adapter suggestion when a coercion node exists.
    - On invalid release: play a brief reject/spring-back animation and emit a non-blocking feedback notice + `aria-live` announcement stating why the wire was rejected. On empty-canvas release, optionally open a filtered quick-add node menu accepting that output type.
  - **Keyboard wiring:** Allow focusing a port (`Tab`/arrows), starting a connection (`Enter`/`C`), jumping across compatible ports, committing (`Enter`), and canceling (`Esc`).
  - **Stale schema changes:** When an upstream edit breaks an existing wire, keep the edge rendered as a dashed error connector routed into the **Validation Engine (#2)** rather than deleting it silently.

#### 2. Opaque 4-Second `Deploy` Failure Banner — **Critical**
- **Why it's #2:** Hard-blocks deployment with zero diagnostic location, forces manual scanning of 16+ nodes, and auto-dismisses after 4 seconds (violating WCAG 2.2.1 for actionable errors).
- **Unified fix (Continuous Validation Engine + Persistent Problems Drawer):**
  - **Structured diagnostics:** Continuously validate required fields, missing secret refs, port type mismatches (from **#1**), disconnected required inputs, DAG cycles, invalid cron/SQL, and conflicting timeout/SLA budgets into `{ severity, nodeId, fieldKey, message, fixHint }`.
  - **Persistent UI (never auto-dismiss errors):**
    - Add a high-contrast error border + numbered corner badge directly on broken nodes (screen-space clamped so it stays visible when zoomed out).
    - Place a live status pill beside `Deploy` (e.g., `2 errors · 1 warning`).
    - Replace the 4-second banner with a **persistent, collapsible Problems Drawer** docked at the bottom listing `Node name · Issue · Missing/invalid field`, with `Prev / Next` error buttons (`F8` / `Shift+F8`).
  - **One-click focus + deploy behavior:** Clicking `Deploy` on an invalid graph immediately opens the Problems Drawer (header: `Deployment blocked: 2 nodes need attention` + `aria-live="assertive"`), calls `focusNodes([firstBrokenId])` (**#5**), opens the docked **Inspector** (**#4**), and scrolls/focuses the exact invalid field. Clicking any row repeats that jump. Reserve transient toasts strictly for non-blocking confirmations (e.g., `Deployed v14`).

#### 3. All 12 Controls Embedded on Every Node Card — **High**
- **Why it's #3:** Ballooned cards destroy DAG topology readability, create canvas input conflicts (scrolling inside SQL zooms the graph; clicking to drag focuses inputs), duplicate the `Configure` modal (two competing surfaces), and **expose raw `auth token` values on screen-shares, screenshots, and canvas state**.
- **Unified fix (Compact Summary Cards + Contextual Field Allocation):**
  - Standardize node cards to a compact summary (~`240px` wide, ports aligned to the `16px` grid): node type icon, editable name, subtle status/error badge (**#2**), compact runtime chips only when set (e.g., schedule summary, `DRY RUN` pill, SLA warning), and typed ports (**#1**).
  - **Never render plaintext `auth token` values on the canvas.** Replace with a masked vault/connection reference selector inside the Inspector so secret material never sits in graph JSON or renders on canvas.
  - **Move all 12 controls into one node-type-aware Inspector (#4) with progressive disclosure:**

| Control | Inspector Section | Visibility Rule | On-Card Summary |
| --- | --- | --- | --- |
| `auth token` | Core / Connection | Secret/vault ref picker only (masked) | Connection name chip (never token) |
| `SQL query box` | Core / Logic | Only on SQL-capable nodes; expandable non-blocking bottom code editor | Truncated 1-line table/query tag |
| `concurrency cap` | Execution | Collapsed by default on non-parallel nodes | None (tooltip on hover) |
| `backoff curve` | Execution | Preset selector + mini curve preview | None |
| `timeout` | Execution | Defaulted; show override dot if customized | None |
| `cron schedule` | Schedule | Only on trigger/scheduled nodes; human-readable preview + next 3 runs | Compact chip (e.g., `02:00 UTC`) |
| `dry-run toggle` | Inspector Header / Execution | Promoted toggle for safe testing | Explicit `DRY RUN` pill when enabled |
| `owners` | Governance | Searchable picker | Optional initials avatar stack on hover |
| `Slack channel` | Governance / Alerting | Searchable channel picker + test ping | None |
| `SLA target` | Governance / Monitoring | Duration picker with upstream budget check | Warning badge only when at risk |
| `tag list` | Governance / Metadata | Multi-select chips | Max 1–2 muted tags or tooltip |
| `version note` | Governance / Metadata | Also editable at deploy time | None |

#### 4. Dark-Backdrop Centered `Configure` Modal — **High**
- **Why it's #4:** Hides upstream schemas, downstream consumers, naming patterns, and retry/SLA chains during editing, forcing close–check–reopen loops across nodes—while competing directly with the controls already dumped on the card (**#3**).
- **Unified fix (Non-Modal Docked Right-Side Inspector):**
  - Remove the modal and backdrop completely. Use a single **resizable right-side Inspector (`360–420px`)** with **zero canvas dimming**, so users stay oriented and can single-click between nodes to compare/edit without closing and reopening.
  - Clicking a node updates the Inspector (if open); double-clicking, pressing `Enter`, or clicking the card's `Configure` icon opens/focuses it.
  - For long SQL queries, provide an **"Expand editor"** resizable bottom code drawer so the DAG remains visible above it instead of being covered by a modal.
  - Coordinate with the Camera Controller (**#5**): if the Inspector would cover the selected node, smoothly pan that node into the visible left viewport inset.

#### 5. Viewport-Center Unbounded Zoom & Missing Recovery — **Medium**
- **Why it's #5:** Zooming around viewport center pushes the target node away from the cursor, unbounded scale strands users in empty white space, and there is no readout or reset—nor any reusable focus primitive for **#2** and **#4**.
- **Unified fix (Bounded Camera Controller + Persistent Controls Bar):**
  - **Cursor-anchored zoom:** Preserve the world coordinate under the pointer during wheel/pinch zoom; anchor keyboard zoom (`Cmd/Ctrl + =` / `-`) to viewport center (or selected node).
  - **Bounded range:** Clamp manual zoom to **`10%–200%`**. Cap `Fit to Screen` at `100%` max so small 2–3 node flows don't blow up past readable scale.
  - **Wheel/pan separation:** Plain wheel/two-finger scroll pans; pinch or `Cmd/Ctrl + Wheel` zooms (and `Space + Drag` / middle-click always pans). Never hijack wheel events when the cursor is over a scrollable Inspector or code drawer.
  - **Viewport toolbar:** Persistent bottom-corner controls showing `-`, clickable **zoom % readout** (presets `25% / 50% / 100% / 150% / 200%`, `Reset 100%` via `Cmd/Ctrl+0`), `+`, **`Fit to Screen`** (`Shift+1`), **`Fit Selection`** (`Shift+2`), and an optional **collapsible mini-map** for larger graphs.
  - **Shared `focusNodes(ids, { padding: 64, respectPanels: true })` primitive:** Subtract open Inspector width (right) and Problems Drawer height (bottom) so **#2** jumps, **#4** occlusion avoidance, and `Fit to Screen` share identical math.

#### 6. Blank Infinite White Plane with No Grid or Snap — **Low–Medium**
- **Why it's #6:** Doesn't hard-block building or deploying, so it ranks lowest—but panning gives zero optical-flow cue, white cards blend into `#FFFFFF`, users can pan infinitely into empty space, and unaligned DAGs slow visual scanning.
- **Unified fix (World-Space Grid, Snap & Soft Bounds):**
  - **Figure-ground contrast:** Shift the canvas background to a subtle neutral (e.g., `#F7F8FA` light token, paired dark-mode token) so white node cards separate cleanly without heavy shadows.
  - **Zoom-aware world-space grid:** Render a subtle `16px` minor dot grid with `64px` major accents that pans and scales with the canvas (fade minor dots smoothly below ~`45%` zoom to avoid moiré).
  - **Snap & alignment guides:** Snap node drag positions to `16px` increments (matching card port spacing for ruler-straight horizontal edges), show dynamic edge/center alignment hairlines relative to neighboring nodes, and provide a `Snap` toggle plus `Shift`-drag temporary bypass. Add a one-click **`Tidy Layout`** (left-to-right auto-layout on the same grid) as a clean companion action.
  - **Soft content bounds:** Constrain panning to the graph bounding box plus a generous overscroll margin (e.g., ~1 viewport width/height) so users cannot drift into infinite blank void.

---

### Verification / Acceptance Criteria

- **Ports (#1):** At `25%`, `100%`, and `200%` zoom, every port hit target measures ≥ `24×24px` in screen pixels; dragging `boolean → array` shows an inline mismatch tooltip, never silently vanishes, and announces the reason to screen readers.
- **Deploy (#2):** Deploying a 16-node flow with 2 unconfigured steps keeps a persistent Problems Drawer open listing both nodes and exact missing fields, focuses node #1 with its offending field active inside the Inspector, and `F8` jumps straight to node #2.
- **Config & Security (#3, #4):** No card embeds > 1 summary strip or any raw secret token; clicking `Configure` opens the docked Inspector with **zero** canvas backdrop dim, and switching between nodes updates the Inspector in place without closing it.
- **Camera & Canvas (#5, #6):** Cursor stays pinned over the same canvas coordinate during wheel zoom; zoom clamps cleanly to `10%–200%`; `Fit to Screen` frames all nodes with `64px` clearance excluding open Inspector/Problems panels; panning shows grid motion, snaps to `16px` with neighbor guides, and cannot scroll infinitely away from the graph.
