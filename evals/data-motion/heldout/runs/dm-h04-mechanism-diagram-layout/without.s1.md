# Hookloom Webhook Delivery Pipeline — Animated Explainer Specification

This specification defines a single deterministic choreography powering both **(A) an interactive documentation widget** and **(B) a 15.5-second standalone video clip** for Hookloom’s 4-stage webhook delivery pipeline.

---

## 1. Spatial Layout & Emphasis Model

### Fixed-Canvas Topology
Keep a fixed viewport (`16:9` aspect ratio; e.g., `960×540` logical SVG viewBox, responsive down to vertical stack on narrow viewports) with **zero camera pan/zoom**. Spatial stability lets developers build a lasting mental map of the architecture.

- **Main horizontal spine (left → right):**
  1. **Ingest & Sign** (Stage 1)
  2. **Primary Dispatch Attempt** (Stage 2) → connects right to an external **Customer Endpoint** node (with a muted upper branch for `200 OK · Delivered` so readers see where healthy deliveries exit)
  3. **Dead-Letter Archive** (Stage 4, positioned on the far right below/after the retry exhaustion gate)
- **Lower retry loop (below Stage 2):**
  - **Exponential Backoff Retry Queue** (Stage 3), connected by a **failure return path** from Customer Endpoint (`503`) into Stage 3, and a **re-dispatch path** looping back up to Stage 2 / Customer Endpoint.
- **Anchored caption & telemetry strip (bottom bar):**
  - Fixed-height single-line narration bar showing the active beat label, status code, and concise explanation—preventing layout shift and keeping diagram nodes uncluttered.

### Three-Tier Context Preservation (Never Hide the Map)
To spotlight each active step and failure branch without losing architectural context, every element occupies one of three visual tiers:

| Tier | Opacity | Stroke / Surface | Role |
| :--- | :--- | :--- | :--- |
| **Active** | `100%` | `2px` semantic accent border, subtle tinted fill (`8%` accent), crisp badge | The current stage, active connector rail, and moving event packet |
| **Visited (History)** | `70%` | `1.5px` neutral border, persistent compact outcome chip (e.g., `Signed ✓`, `503 ✗`, `R1 ✗`, `R2 ✗`) | Prior stages remain readable as a breadcrumb trail showing *how* the event reached the current state |
| **Inactive / Unvisited** | `30%` | `1px` muted dashed or hair-line stroke, neutral fill | Upcoming stages and the `200 OK` happy-path exit remain visible enough to preserve full system context |

**Semantic color + shape encoding (never color-only):**
- **Ingest / Dispatch (In-Flight):** Indigo + solid directional arrow + circular packet token
- **Backoff / Retry (Waiting):** Amber + dashed loop arc + clock/progress ring icon
- **Failure / Exhausted (Terminal):** Crimson + `×` error badge + `503` status pill
- **Healthy Exit (Context only):** Emerald (muted at `30%`) + `200 OK` tag

---

## 2. Progressive Choreography (Frame 1 → End)

Total standalone clip duration: **15.5 seconds** (6 discrete logical beats). In the interactive widget, these 6 beats are also the exact snap points for stepping.

| Beat | Timecode | Duration / Hold | Visual Choreography | Caption Bar Copy |
| :--- | :--- | :--- | :--- | :--- |
| **0. Scaffolding** | `0.0s – 0.8s` | `0.5s` settle + `0.3s` hold | **Frame 1 is never blank.** All 4 stage containers, the Customer Endpoint, and connector rails render immediately at `30%` opacity (in the clip, subtle `0.5s` opacity settle from `20% → 30%` with crisp left-to-right rail draw; in the widget, rendered immediately at rest). The `200 OK` exit is faintly visible for context. | *Hookloom 4-stage webhook delivery pipeline.* |
| **1. Ingest & Sign** | `0.8s – 3.0s` | `0.4s` focus + `0.7s` action + `1.1s` hold | Stage 1 lifts to **Active (`100%`)**. An event packet (`evt_94a`) enters from the left. A compact `HMAC-SHA256` lock badge snaps onto the packet (`0.3s`), and Stage 1 stamps `Signed ✓`. Packet pauses briefly at Stage 1's exit gate. | **1. Ingest & Sign** — Event received, persisted, and signed with `X-Hookloom-Signature`. |
| **2. Primary Dispatch & Failure** | `3.0s – 5.8s` | `0.7s` travel + `0.5s` fail + `1.6s` hold | Stage 1 drops to **Visited (`70%`)**. Packet travels along the primary rail into **Stage 2** (`100%`) and fires `POST /webhook` to Customer Endpoint. The `200 OK` branch stays muted (`30%`). Customer Endpoint flashes a crisp crimson `503 Service Unavailable` response chip (`0.25s`) that bounces back along the lower failure path toward Stage 3. | **2. Primary Dispatch** — First `POST` attempt returns `503`. Failure routes the event to the retry queue. |
| **3a. Retry Queue — Retry #1 (+1 min)** | `5.8s – 9.0s` | `0.5s` enter + `1.0s` backoff + `0.7s` retry + `1.0s` hold | Stage 2 drops to **Visited (`70%`)** with a `503 ✗` breadcrumb. **Stage 3 (Exponential Backoff Retry Queue)** lights up in Amber (`100%`). A backoff timer ring displays **`Retry #1 · 1 min`** and sweeps `0→360°` over `1.0s` (time-compressed wait). At completion, the packet updates its tag to `Retry 1` and travels up the loopback arc to Customer Endpoint → receives a second `503 ✗` chip and returns to Stage 3. | **3. Exponential Backoff (Retry #1)** — Queued for **1 min**, then re-dispatched. Endpoint returns `503` again. |
| **3b. Retry Queue — Retry #2 (+5 min)** | `9.0s – 12.2s` | `0.3s` enter + `1.2s` backoff + `0.7s` retry + `1.0s` hold | Stage 3 remains **Active (`100%`)**; the Retry #1 slot logs `1m ✗` in the queue's mini schedule list while the second slot highlights **`Retry #2 · 5 min`**. The timer ring sweeps slightly slower (`1.2s`) to reinforce exponential spacing. Packet updates to `Retry 2`, loops back to Customer Endpoint → receives final `503 ✗` (`Max retries reached`). | **3. Exponential Backoff (Retry #2)** — Backoff increases to **5 min**. Final retry fails with `503`. |
| **4. Dead-Letter Archive** | `12.2s – 15.5s` | `0.7s` route + `0.3s` archive + `2.3s` end hold | Stage 3 drops to **Visited (`70%`)** showing `1m ✗ · 5m ✗`. The packet shifts to Crimson and travels along the terminal rail into **Stage 4 (Dead-Letter Archive)** (`100%`). An archive card locks in displaying `evt_94a · 3/3 failed · Replay available`. At `13.2s`, all visited stages gently lift to `85%` so the full failure-to-archive path reads cleanly during the **`2.3s` final hold**. | **4. Dead-Letter Archive** — Exhausted event is archived with full error trace for inspection or manual replay. |

---

## 3. Pacing, Easing & Motion Mechanics

- **State emphasis transitions (opacity, border, badge pop):** `240ms`, `cubic-bezier(0.22, 1, 0.36, 1)` (fast response, smooth settle, no overshoot).
- **Packet travel along SVG rails:** `650ms–750ms`, `cubic-bezier(0.4, 0, 0.2, 1)` (ease-in-out so the packet accelerates cleanly out of a node and decelerates into the next).
- **Failure rejection beat:** Brief `180ms` horizontal micro-shake (`±3px`) on the `503` chip only (never the whole diagram), followed by `250ms` pause before routing to the Retry Queue so the eye registers *why* it branched.
- **Time-compressed backoff (`1 min` → `5 min`):** Represented by a radial progress ring sweeping in `1.0s` (`1 min`) and `1.2s` (`5 min`), paired with a visible two-row backoff schedule inside Stage 3 (`#1: 1m`, `#2: 5m`) so the exponential jump is visually obvious without wasting real-time seconds.
- **Hold discipline:** Every beat that introduces a new status code or label holds for at least `1.0s–1.6s` after motion stops. The final frame holds for `2.3s` so viewers can absorb the complete end-to-end trace before a clip loops or the widget rests.

---

## 4. Interactive Widget Controls & Behavior

### Control Bar (Docked Below Caption Strip)
1. **Play / Pause** button (`Space` when widget is focused).
2. **Step Back / Step Forward** buttons (`←` / `→` arrow keys) — snaps cleanly between the 6 discrete beats (`0` through `4`) rather than scrubbing mid-flight.
3. **Segmented Beat Pills** (`1. Ingest`, `2. Dispatch`, `3. Retry #1 (1m)`, `3b. Retry #2 (5m)`, `4. Dead-Letter`) — shows current progress bar inside the active pill and allows direct random access.
4. **Static / Inspect All** toggle — switches between the animated narrative and a full-contrast static architecture view (see Section 5).
5. **Replay** button — replaces Play when the sequence finishes at `15.5s`.

### Direct Diagram Inspection
- **Clicking any stage node** pauses playback and jumps directly to that stage's beat.
- **Hovering or focusing a stage node** (when paused or in Static mode) reveals a lightweight popover/drawer with concrete developer detail (e.g., `X-Hookloom-Signature` header format in Stage 1, retry schedule JSON in Stage 3, replay CLI/API action in Stage 4).

### Playback Policy (Docs-Friendly)
- **Play once on first scroll into view** (`IntersectionObserver` at `≥50%` visibility), then **stop cleanly at the end state (`15.5s`)**. Do not auto-loop in documentation pages—continuous peripheral motion fatigues readers reading adjacent prose.
- If the user interacts with any control, auto-advance yields immediately to user control.

---

## 5. Reduced Motion & Static Inspection

### Interactive Widget under `prefers-reduced-motion: reduce`
- **No auto-play.** The widget loads directly into the **Static Full-Trace View** (equivalent to the end summary state, with all 4 stages and the `1 min` / `5 min` retry loop rendered at full contrast).
- **Zero spatial motion.** No traveling packets, no radial sweeps, no `503` shake, no pulsing indicators.
- **Instant state stepping.** Clicking a Beat Pill or pressing `←` / `→` switches the active stage highlight, breadcrumb chips, and caption bar immediately (instant swap or optional `120ms` opacity-only crossfade).

### Static Inspection Mode (Available to All Users)
- Toggling **Static / Inspect All** renders every stage at `100%` legibility with all numbered sequence markers (`① Sign` → `② POST → 503` → `③ Wait 1m → Retry #1 (503)` → `④ Wait 5m → Retry #2 (503)` → `⑤ Archive`) visible simultaneously.
- Supports clean **print / PDF export** (`@media print` automatically forces Static Full-Trace View and hides playback controls).

### Standalone Exported Clip
- **Poster frame:** Export the **Static Full-Trace View** (Beat 4 end summary with all annotations visible) as the `<video poster="...">` image—never frame `0.0s` where only dimmed scaffolding appears.
- **No unpausable GIFs:** Distribute as MP4/WebM `<video controls muted playsinline>` rather than an animated GIF.
- **Reduced-motion handling for the clip:**
  - When `prefers-reduced-motion: reduce` matches, do not autoplay the video; display either the static annotated SVG/PNG diagram or a paused `<video>` showing the full-trace poster frame with an explicit Play button.
  - Optionally export a **Reduced-Motion Clip Variant** (`hookloom-pipeline-reduced.mp4`) using the same `15.5s` timing and caption strip, replacing all packet travel and sweeps with clean `200ms` crossfades between the 6 keyframe states.

### Accessibility & Text Fallback
- The widget wraps the diagram in `role="region" aria-label="Hookloom 4-stage webhook delivery pipeline"` with an `aria-live="polite"` region bound to the caption bar so screen readers announce each beat when stepped.
- Provide a collapsible **"View pipeline steps as text"** disclosure directly beneath the widget/clip containing the 4 stages, `1 min` / `5 min` backoff schedule, and Dead-Letter Archive behavior for screen readers and quick copy-paste.

---

## 6. Single-Source Implementation Pattern

Build the explainer as a **pure state-driven SVG component** parameterized by `(beatIndex, beatProgress, reducedMotion, inspectAll)`:
- **Docs widget:** Drives `(beatIndex, beatProgress)` via `requestAnimationFrame` (or discrete state jumps when stepping / under reduced motion).
- **Standalone clip:** Renders the exact same component deterministically frame-by-frame (e.g., via Remotion or Playwright frame capture at `60fps`) to guarantee zero visual drift between the live docs widget, the reduced-motion variant, and the exported video.
