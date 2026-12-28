### 1. Visual Architecture & Spatial Grammar

Keep the diagram’s geometry fixed from frame 1 to the final frame—no camera pans, no collapsing panels, and no reflowing boxes. Readers should build one stable spatial map and watch state flow through it.

* **Layout:** Left-to-right 4-stage pipeline on desktop (`[1 Ingest & Sign] → [2 Primary Dispatch] → [3 Backoff Retry Queue] → [4 Dead-Letter Archive]`), with a **Customer Endpoint** target anchored above Stage 2/3 so the primary attempt and both retries visibly hit the same destination. On narrow viewports (`< 720px`), stack top-to-bottom with the endpoint rail on the right.
* **Three-tier visual hierarchy (context preservation):**
  * **Active stage / branch:** `100%` opacity, `2px` accent border, subtle elevation shadow, active status pill, and moving payload token.
  * **Completed / traversed path:** `70%` opacity, solid muted stroke, persistent compact badge (e.g., `Signed`, `500`, `1m · 503`, `5m · 503`) so the reader always sees *how* the event got here.
  * **Upcoming / inactive scaffolding:** `35–40%` opacity, thin dashed connectors, neutral borders—always visible so the full 4-stage mental model is never hidden.
* **Color + shape redundancy (colorblind-safe):**
  * Normal flow: Brand Indigo/Blue + solid arrow + check/lock icons.
  * Retryable failure: Amber + dashed-to-solid loop arc + clock/warning triangle icon.
  * Terminal failure (DLQ): Crimson + thick solid branch + archive/stop-octagon icon.
* **Synchronized Narration Bar:** A fixed-height 1–2 line caption strip directly beneath the canvas updates at each beat, preventing text overlays from cluttering the diagram.

---

### 2. Progressive Choreography Timeline (20.5s Total)

Use `cubic-bezier(0.22, 1, 0.36, 1)` (ease-out quintic) for entrances/focus shifts and `cubic-bezier(0.4, 0, 0.2, 1)` (standard ease-in-out) for payload travel along connectors.

| Time | Duration | Beat | Motion & Visual State | Hold / Reading Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **0.0 – 1.2s** | 1.2s | **0. Scaffolding** | All 4 stage containers, numbered headers (`1`–`4`), and the Customer Endpoint fade in together (`0.4s`) at `40%` opacity. Spine connectors and the retry/DLQ branch paths draw left-to-right (`0.5s`, staggered `80ms`). `0.3s` settle. | Establishes the full 4-stage topology before anything moves; zero layout shift. |
| **1.2 – 4.2s** | 3.0s | **1. Ingest & Sign** | **0.4s:** Payload token enters Stage 1; Stage 1 elevates to `100%`.<br>**0.8s:** HMAC signature badge (`HMAC-SHA256`) snaps onto the token with a brief `1.0 → 1.06 → 1.0` scale pulse.<br>**1.8s hold:** Caption: *"1. Ingest & Sign — Event validated and signed with `X-Hookloom-Signature`."* | Lets reader register the payload + signature attachment as the starting state. |
| **4.2 – 7.4s** | 3.2s | **2. Primary Dispatch** | **0.5s:** Signed token glides along `1 → 2` connector (path fills to solid traversed state; Stage 1 steps down to `70%` with a `Signed` check).<br>**0.6s:** Stage 2 sends a `POST` pulse up to the Customer Endpoint; endpoint flashes amber and returns a `500` badge.<br>**2.1s hold:** Failure branch `2 → 3` illuminates amber. Caption: *"2. Primary Dispatch — Endpoint returned `500`. Event queued for retry."* | Clearly separates the initial attempt from the retry queue and shows the failure cause. |
| **7.4 – 11.0s** | 3.6s | **3a. Retry #1 (+1 min)** | **0.5s:** Token drops into Stage 3; Stage 2 settles to `70%` keeping its `500` badge.<br>**0.9s:** Compressed radial timer sweeps to `1m` on a stepped backoff bar (`1m` highlighted, `5m` dimmed). Token loops up to the Customer Endpoint for **Retry #1**.<br>**0.4s:** Endpoint returns `503`; counter updates to `Retry 1/2 · Failed`.<br>**1.8s hold:** Inner retry arc persists as a ghost trail labeled `1m · 503`. Caption: *"3. Backoff Queue — Retry #1 after 1 min fails (`503`). Delay increases."* | Compresses real time without confusion while leaving a visual trace of the first retry. |
| **11.0 – 14.6s** | 3.6s | **3b. Retry #2 (+5 min)** | **0.4s:** Token re-enters Stage 3; backoff bar steps from `1m` to `5m` (wider bar segment to visually encode exponential growth).<br>**0.9s:** Timer sweeps `5m`; token travels an outer, wider loop arc to the Customer Endpoint for **Retry #2**.<br>**0.4s:** Endpoint returns `503`; Stage 3 badge flips to `Retries exhausted (2/2)`.<br>**1.9s hold:** Both retry arcs (`1m`, `5m`) stay visible simultaneously. Caption: *"3. Backoff Queue — Retry #2 after 5 min fails. Retry budget exhausted."* | Side-by-side inner (`1m`) and outer (`5m`) arcs make exponential backoff legible at a glance. |
| **14.6 – 17.8s** | 3.2s | **4. Dead-Letter Archive** | **0.6s:** Token exits Stage 3 along the crimson terminal branch into Stage 4; Stage 3 settles to `70%` retaining `1m / 5m` markers.<br>**0.6s:** Token locks into the DLQ vault; metadata chips fade in (`Stored · Inspectable · Replayable`).<br>**2.0s hold:** Caption: *"4. Dead-Letter Archive — Failed payload preserved for inspection and manual replay."* | Conveys durability and recoverability rather than silent data loss. |
| **17.8 – 20.5s** | 2.7s | **5. Full-State Overview** | **0.5s:** Active spotlight dissolves; all 4 stages, traversed connectors, both retry arcs (`1m`, `5m`), and final DLQ status rise to balanced `100%` legibility.<br>**2.2s hold:** Clean summary state. Caption: *"Full delivery lifecycle — click any stage to inspect."* (Omit click prompt in standalone clip.) | Gives readers a complete static reference frame before playback ends (widget) or loops (clip). |

---

### 3. Emphasis & Branching Mechanics (Without Losing Context)

* **Dim, never hide:** Non-active stages stay at `35–40%` (upcoming) or `70%` (completed). Because the outline and labels remain readable, the reader never loses track of where a retry sits relative to Ingest or DLQ.
* **Single moving focus:** Only one payload token moves at a time. When a status badge appears (`500`, `1m`, `5m`, `DLQ`), the token pauses so the eye isn't split between two simultaneous animations.
* **Persistent failure breadcrumbs:** Instead of erasing Retry #1 when Retry #2 starts, render Retry #1 on an inner loop (`1m · 503`) and Retry #2 on a concentric outer loop (`5m · 503`). By Beat 4, the entire failure history is readable as a single static diagram.
* **Compressed time cue:** Use a fast `0.9s` radial sweep + explicit label (`Wait 1m`, `Wait 5m`) rather than a ticking digital clock, which avoids implying a literal 1-second wait.

---

### 4. Interactive Widget Controls (Docs Page)

Keep controls in a compact toolbar directly below the narration bar so they feel native to developer docs:

* **Transport controls:** `Play / Pause`, `Previous Step`, `Next Step`, and `Replay` (shown automatically at Beat 5; **do not auto-loop** in docs, as perpetual motion next to prose is distracting).
* **Discrete Stage Stepper (Scrubber):** 5 clickable pills (`1. Ingest`, `2. Dispatch`, `3a. Retry 1m`, `3b. Retry 5m`, `4. Dead-Letter`) plus an `Overview` pill. Clicking any pill jumps immediately to that beat’s settled state and pauses playback so the reader can study it.
* **Direct Canvas Inspection:** Hovering or clicking any stage node or failure badge opens a lightweight popover/drawer with concrete doc details (e.g., HMAC header format on Stage 1, retryable HTTP status codes `429 / 5xx` on Stage 2–3, DLQ retention & replay API endpoint on Stage 4).
* **Playback Speed:** Optional `1× / 0.5×` toggle for readers who want slower pacing without stepping manually.
* **Deep-linking & State:** Support URL hash or query params (e.g., `?stage=retry-2`) so docs prose can link directly to a specific step.
* **Keyboard & Screen-Reader Accessibility:**
  * `Space` (play/pause), `←` / `→` (prev/next step), `1`–`4` (jump to stage), `0` (static overview).
  * Expose the narration bar as an `aria-live="polite"` region when stepping manually (muted during auto-play to avoid spamming screen readers).
  * Provide a visually hidden or expandable structured step list (`<ol>`) describing all 4 stages and retry intervals.

---

### 5. Reduced Motion & Static Inspection Behavior

#### Interactive Widget
* **When `prefers-reduced-motion: reduce` is active:**
  * **Default state:** Opens directly on **Beat 5 (Full-State Overview)**—no auto-play on scroll or load.
  * **Stepping behavior:** If the user clicks a stage pill or `Next`, swap focus using a `150ms` opacity/border crossfade only—zero token travel, zero scale pulses, zero radial sweeps, and zero path-drawing animations.
* **Static Inspection Mode (for any user):**
  * Provide a **"Static view" / "Overview"** toggle in the toolbar that freezes the diagram in Beat 5 with all badges (`Signed`, `500`, `1m · 503`, `5m · 503`, `DLQ`) visible simultaneously and all nodes clickable for inspection.
  * Auto-pause whenever the widget scrolls out of the viewport (`IntersectionObserver`) or the browser tab loses focus.

#### Exported Standalone Clip (MP4 / WebM)
* **Poster frame & Final frame:** Set the video `poster` attribute to **Beat 5 (Full-State Overview)** so that before playback starts—or if autoplay is blocked—the viewer sees a complete, self-explanatory architecture diagram rather than an empty canvas.
* **Reduced-motion embed behavior:** Where the clip is embedded on the web (marketing, changelog, README), gate autoplay behind `prefers-reduced-motion: no-preference`. Under `reduce`, render the static Beat 5 SVG/PNG (or paused video at the poster frame) with native play controls so the user opts in explicitly.
* **Looping & Pacing in Clip:** Hold Beat 5 for `2.2s`, then crossfade `0.5s` back to Beat 0 if exported as a looping social/changelog clip. Include burned-in captions matching the narration bar so the clip works silently.

---

### 6. Widget vs. Standalone Clip Parity Summary

| Dimension | Interactive Docs Widget | Standalone Exported Clip |
| :--- | :--- | :--- |
| **Start behavior** | Starts paused on Beat 5 (under reduced motion) or plays once when scrolled into view (optional). | Plays from Beat 0 → Beat 5 (`20.5s`), poster set to Beat 5. |
| **End behavior** | Stops cleanly on Beat 5 with `Replay` button. | Holds Beat 5 (`2.2s`), then optional `0.5s` fade-reset loop. |
| **Caption text** | Live DOM narration bar (`aria-live` on step) + clickable node details. | Burned-in bottom caption bar; no click affordances shown. |
| **Static fallback** | Built-in `Overview` mode + semantic `<ol>` text alternative. | Companion static SVG/PNG of Beat 5 + alt text/transcript. |
