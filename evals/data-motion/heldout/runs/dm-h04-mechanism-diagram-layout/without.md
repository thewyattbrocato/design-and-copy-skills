Here is a complete choreography and interaction specification for Hookloom’s 4-stage webhook delivery pipeline explainer, designed to work both as an **embedded interactive documentation widget** and as a **~24.5-second standalone exported clip**.

---

## 1. Spatial Layout & Persistent Scaffolding

Establish the full mental model on **Frame 1** so the viewer always knows where they are in the system and the layout never shifts.

```text
[ Event ] ──► [ 1. Ingest & Sign ] ──► [ 2. Primary Dispatch ] ──► (( Customer Endpoint ))
                                                ▲      │
                                   Retry #1 (1m)│      │ HTTP 503 / Timeout
                                   Retry #2 (5m)│      ▼
                                         [ 3. Backoff Retry Queue ]
                                                       │
                                                       │ After final failure (3/3)
                                                       ▼
                                         [ 4. Dead-Letter Archive ]
```

* **Fixed-height Canvas**: Four stage cards plus an external `Customer Endpoint` node on the right. Every card, badge slot, and connector track has reserved geometry from Frame 1 (**zero layout shift**).
* **Persistent Caption & Telemetry Bar** (pinned below the diagram):
  * Left: Step badge + single-line explanation (≤12 words).
  * Right: Live event metadata pills (`evt_9f2a`, `attempt 1/3`, `status: 503`).
* **Frame 1 State (`t = 0.0s`)**: Never start on a blank canvas. Render the entire 4-stage skeleton in its muted **upcoming state** (`opacity: 0.45`, neutral `1px` borders, dashed tracks) with the incoming event pill poised at the left intake port. This also doubles as a legible thumbnail/poster frame.

---

## 2. Progressive Choreography (Frame 1 → End)

Total standalone clip runtime: **24.5 seconds** (paced for silent reading in developer docs).

| Beat | Time | Duration | Hold | Visual Action & Emphasis | Caption Bar Copy |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **0. Establish** | `0.0s – 1.2s` | 1.2s | 0.4s initial + 0.8s settle | Full 4-stage scaffold visible at `0.45` opacity. Incoming event pill (`order.paid`) fades/slides 12px into the intake port. | *Webhook pipeline ready — incoming `order.paid` event.* |
| **1. Ingest & Sign** | `1.2s – 4.6s` | 3.4s | **1.8s** | Stage 1 activates (`1.0` opacity, indigo border, light tint). Event enters Stage 1; an `HMAC-SHA256` signature chip snaps onto the payload pill (`240ms`). | *1. Ingest & Sign — Payload verified and signed with HMAC-SHA256.* |
| **2. Primary Dispatch & Failure** | `4.6s – 9.2s` | 4.6s | **1.8s** | Signed token travels `1 → 2` (`700ms`); Stage 1 settles to *visited* (`0.78` opacity + `✓ Signed`). Stage 2 dispatches to `Customer Endpoint` (`POST /webhooks`). Endpoint returns a `503` error chip back to Stage 2; path marks failed (`×` icon + red/amber stroke). | *2. Primary Dispatch — Endpoint returned 503. Queuing automatic retry.* |
| **3A. Retry #1 (`1 min`)** | `9.2s – 14.0s` | 4.8s | **1.4s** | Token routes down into Stage 3; retry loop illuminates in amber. Stage 2 settles to *visited/failed* keeping its `1st: 503` badge. Inside Stage 3, a backoff progress bar fills for **`1 min`** (`1.0s` sweep with a fast-clock icon signaling compressed time). Token loops back to Endpoint labeled `Retry #1` → returns `503` (`600ms`, faster since mechanic is already learned). | *3. Backoff Queue — Retry #1 after 1 min failed (503).* |
| **3B. Retry #2 (`5 min`)** | `14.0s – 18.6s` | 4.6s | **1.4s** | Token re-enters Stage 3. Backoff visualizer visibly **steps up** (`1m ✗` locks, wider **`5 min`** slot activates and fills over `1.3s` to encode exponential growth). Token loops back labeled `Retry #2 (final)` → returns `503`. Token receives an `Exhausted (3/3)` badge. | *3. Backoff Queue — Retry #2 after 5 min failed. Retries exhausted.* |
| **4. Dead-Letter Archive** | `18.6s – 22.4s` | 3.8s | **2.0s** | Token exits Stage 3 along the downward terminal branch (`800ms`) into Stage 4. Retry loop dims to *visited* (`0.65`) with `1m ✗ / 5m ✗` history intact. Stage 4 activates; payload locks into an archived card (`Attempts: 3`, `Replay Ready`). | *4. Dead-Letter Archive — Event preserved with full log for manual replay.* |
| **5. Complete Trace** | `22.4s – 24.5s` | 2.1s | **2.1s** | All 4 stages and traversed paths rise to balanced `0.85–1.0` contrast with all outcome badges (`Signed`, `503`, `1m ✗`, `5m ✗`, `Archived`) visible together. | *Full lifecycle complete — inspect any stage or replay.* |

### Pacing & Motion Tokens
* **One focal movement at a time**: Never move the payload token while a badge or backoff bar is animating. Sequence: *travel → transform/outcome → reading hold*.
* **Hold-time floors**: Minimum **1.4s** on repeated mechanics (retries), **1.8s–2.0s** on new concepts (signing, initial failure, DLQ archival) so readers can parse HTTP codes and labels without pausing.
* **Easing**:
  * Node activation / badge snap: `cubic-bezier(0.22, 1, 0.36, 1)` (`240ms–300ms`, zero bounce overshoot).
  * Token path travel: `cubic-bezier(0.4, 0, 0.2, 1)` (`600ms–800ms`).
  * Time-compressed backoff fill: `linear` (honest progress sweep so `1 min` vs `5 min` reads like a timer).

---

## 3. Emphasis Without Losing Context

Use a strict **4-state visual hierarchy** so the active branch pops while the rest of the pipeline remains legible:

| State | Opacity | Border / Stroke | Role |
| :--- | :--- | :--- | :--- |
| **Upcoming** | `0.45` | `1px` neutral dashed/muted | Preserves spatial map; never hidden or blurred. |
| **Active** | `1.00` | `2px` semantic accent + soft focus ring | Commands sole attention for the current beat. |
| **Visited** | `0.78` | `1px` solid neutral + compact outcome pill | Preserves narrative trail (`✓ Signed`, `503`, `1m ✗`, `5m ✗`). |
| **Complete Trace** | `0.90` | Solid semantic accents on all traversed paths | End-of-clip and static-inspection overview state. |

* **Color-independent encoding**: Pair every color state with a shape/icon and text label (`✓`, `×`, clock + `1m` / `5m`, archive box) and distinct line styles (solid for primary dispatch, animated/dashed amber for retry loop, double/slate-crimson for DLQ terminal path).
* **Failure & Retry clarity**: Keep `Customer Endpoint` visually distinct (pill/cloud outline on the right) so it’s obvious the `503` originates *externally*, while retries and backoff state live *inside* Hookloom.

---

## 4. Interactive Controls (Docs Widget)

Place a compact, single-row control bar directly beneath the caption bar:

1. **Playback**:
   * `Play / Pause` (`Space` when widget is focused) + `Replay` once finished.
   * **No infinite looping**: If auto-played on viewport entry, run **one complete pass** and stop cleanly on **Beat 5 (Complete Trace)** so surrounding documentation stays calm to read.
2. **Step Controls**:
   * `Prev` / `Next` buttons (`←` / `→`) that jump directly to the **settled hold frame** of each beat (`1. Ingest`, `2. Dispatch`, `3a. Retry 1m`, `3b. Retry 5m`, `4. DLQ`, `All`).
   * **Direct node clicking**: Clicking any stage card or segmented timeline pill pauses playback and jumps to that stage’s settled state.
3. **Timeline Scrubber & Speed**:
   * Segmented progress bar showing the 6 beats proportionally; dragging scrubs smoothly.
   * Compact speed selector (`0.75×`, `1×`, `1.5×`) for skimming or close reading.
4. **Static Inspection (`Full Flow` Toggle & Inspector)**:
   * A **`Static View`** toggle switches immediately to Beat 5 (Complete Trace) at full contrast with all retry timings and failure badges visible simultaneously.
   * Clicking or focusing any stage in paused/static mode opens a lightweight, non-shifting **Stage Inspector** drawer below the bar showing concrete developer artifacts (e.g., sample `X-Hookloom-Signature` header, `HTTP 503` response snippet, backoff schedule `1m → 5m`, and DLQ JSON record).
5. **Accessibility**:
   * `role="region"` with `aria-label="Hookloom webhook delivery pipeline"`.
   * Caption bar uses `aria-live="polite"` during **manual stepping**, and suppresses live announcements during continuous playback to avoid screen-reader spam.

---

## 5. Reduced Motion & Static Inspection Behavior

### Interactive Widget (`prefers-reduced-motion: reduce`)
* **Zero autoplay**: Opens directly into **Beat 5 (Complete Trace / Static View)** with numbered sequence markers (`① → ② → ③a (1m) → ③b (5m) → ④`) so the entire flow is immediately readable without motion.
* **Discrete state transitions**: Clicking `Next / Prev` or any stage node performs an instant cut (or subtle `150ms` opacity cross-fade) to that stage’s settled hold state—**no traveling tokens, no animated dashed lines, no pulsing halos, no sweeping progress bars**.
* **No lost information**: Directionality, failure points, and exponential backoff (`1 min` → `5 min`) are all carried by static arrows, numbered badges, and the Stage Inspector.

### Standalone Exported Clip
* **Poster & End Frame**: Set the video poster to **Beat 5 (Complete Trace)** (or Beat 0 with full scaffold) and hold Beat 5 for `2.1s` at the end so paused players, social cards, and docs previews always show a complete, self-explanatory diagram.
* **Self-contained muted playback**: Burn the high-contrast (≥4.5:1) Caption & Telemetry Bar into the clip so it requires no voiceover or external text.
* **Reduced-motion embed handling**:
  * In web/docs pages, never auto-play `<video>` under `prefers-reduced-motion: reduce`; either swap to a **static high-res SVG/PNG export of Beat 5** via CSS/JS media query, or render `<video controls preload="metadata" poster="hookloom-pipeline-complete.png">` paused by default.
  * **Optional Reduced-Motion Clip Variant**: Export a companion "slide-cut" MP4 using the exact same `24.5s` beat timings where each beat cross-fades (`200ms`) directly into its settled hold frame with static directional arrows—zero vestibular motion while preserving the guided narrative.
