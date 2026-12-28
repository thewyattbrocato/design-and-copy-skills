**Assumptions:** The interactive widget lives on a web documentation page honoring `prefers-reduced-motion: reduce`, and the standalone clip is designed silent-first (fully readable with sound off). All durations below are **starting points**; bracketed values like `[503]` or `[HMAC-SHA256]` are placeholders for Hookloom's exact error codes or header names.

---

## 1. Scaffolding & Visual Encoding (Frame 1)

Establish the full architecture on Frame 1 before moving anything so readers orient once and never chase flying boxes.

- **Full resting layout immediately:** Render all 4 pipeline stages (`1. Ingest & Sign`, `2. Primary Dispatch Attempt`, `3. Exponential Backoff Retry Queue`, `4. Dead-Letter Archive`), the `Target Endpoint` node, all connecting edges, and plain inline labels on Frame 1 in a calm, muted resting state (`opacity ~0.45–0.55` on inactive strokes/borders; full readable contrast on node labels). Lock node coordinates so nothing reflows mid-walkthrough.
- **Branch separation without color alone:**
  - **Primary path:** Solid stroke along the top horizontal spine (`Ingest & Sign → Primary Dispatch Attempt → Target Endpoint`).
  - **Failure & retry loop:** Dashed stroke routed along a dedicated lower return lane (`Target Endpoint / Primary Dispatch → Retry Queue → Primary Dispatch`). Always trace the return edge explicitly—never teleport the token back.
  - **Dead-letter path:** Dotted (or double-dashed) stroke with an explicit inline label (`Max retries reached`) and icon/badge leading into `Dead-Letter Archive`.
- **Stable token identity & honest counters:**
  - Bind a single representative webhook token (`evt_01` pill) to a stable key across the entire sequence so viewers track the same payload through retries.
  - Display a discrete attempt counter (`Attempt 1 of 3` → `Attempt 2 of 3` → `Attempt 3 of 3`) using `font-variant-numeric: tabular-nums` so digits never jitter horizontally; switch the integer only when the token actually re-enters `Primary Dispatch Attempt`.
- **Compressed-time honesty:** Because real `1 min` and `5 min` backoff delays are compressed into sub-second beats, display an explicit inline badge (`Wait: 1 min (compressed)`, `Wait: 5 min (compressed)`) paired with a calm, `linear` progress ring—never implying instant retries.
- **Context retention (dimmed, not erased):** After each beat finishes, drop visited nodes and traversed edges to dimmed resting contrast (`opacity ~0.55–0.65`) with a faint breadcrumb tint along the already-traversed path. Keeping prior structure visible lets readers trace where the failure branched and how the loop returned.

---

## 2. Progressive Choreography & Timing Spec

Each active step follows a predictable four-part micro-beat: **Spotlight node & outgoing edge** (`150–250 ms`, `ease-out`) → **Move single token** (`350–500 ms`, `ease-in-out`) → **Show local outcome badge** (`150–250 ms`, `ease-out`) → **Hold to read**. Use **zero bounce or overshoot** on tokens, badges, or progress indicators.

| Beat / Step | Trigger | Visual Emphasis & Token Action (`key: event_id`) | Duration (start) | Easing | Hold (Clip / Widget) | Interruption (Widget) | Reduced Motion |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **0. Opening Hold** | Frame 1 / Load | Full 4-stage scaffolding, title, and plain inline labels visible; no motion. | `0 ms` | — | `1.5 s` clip / Paused on load | Clicking `Play` or `Step` advances immediately | Static resting diagram (or Step 1) |
| **1. Ingest & Sign** | Auto (clip) / Next | Spotlight `Ingest & Sign` (`200 ms`) → token enters node (`350 ms`) → inline badge `Signed [HMAC-SHA256]` + `Attempt 1 of 3` (`200 ms`). | `750 ms` | `ease-out` / `ease-in-out` | `1.2 s` clip / Wait for click (or `1.5 s` in Play mode) | Cancel in-flight tween; jump/retarget cleanly | Snap immediately to highlighted Stage 1 + badge |
| **2. Primary Dispatch → Fail** | Auto / Next | Dim Stage 1 (keep breadcrumb). Spotlight Stage 2 + solid edge (`200 ms`) → token travels to `Target Endpoint` (`450 ms`) → outcome badge `Failed — [503]` + error icon (`200 ms`). | `850 ms` | `ease-out` / `ease-in-out` | `1.5 s` clip (branch inflection hold) / Wait | Cancel & retarget; keep `Attempt 1 of 3` accurate | Snap to Stage 2 + `Failed — [503]` state |
| **3. Retry Queue → Retry #1 (1 min)** | Auto / Next | Spotlight dashed lower lane (`200 ms`) → token travels to `Retry Queue` (`450 ms`) → compressed-wait ring fills with badge `Retry #1 · Wait: 1 min (compressed)` (`700 ms`, `linear`) → spotlight return lane (`150 ms`) → token traces return loop to Stage 2 (`450 ms`) → counter snaps to `Attempt 2 of 3`, badge `Failed — [503]` (`200 ms`). | `2,150 ms` | `ease-out` / `ease-in-out` / `linear` (wait ring) | `1.5 s` clip / Wait | Clear wait timer immediately; snap counter to target step | Snap to Retry #1 static state (`1 min` badge + dashed loop + `Attempt 2 of 3` failed) |
| **4. Retry Queue → Retry #2 (5 min)** | Auto / Next | Spotlight dashed lower lane (`200 ms`) → token travels to `Retry Queue` (`450 ms`) → compressed-wait ring fills slightly longer with badge `Retry #2 · Wait: 5 min (compressed)` (`850 ms`, `linear`) → spotlight return lane (`150 ms`) → token traces return loop to Stage 2 (`450 ms`) → counter snaps to `Attempt 3 of 3`, badge `Failed — [503] (Final)` (`200 ms`). | `2,300 ms` | `ease-out` / `ease-in-out` / `linear` (wait ring) | `1.5 s` clip / Wait | Clear wait timer immediately; snap counter to target step | Snap to Retry #2 static state (`5 min` badge + dashed loop + `Attempt 3 of 3` final fail) |
| **5. Dead-Letter Archive** | Auto / Next | Dim retry loop (keep breadcrumb). Spotlight dotted terminal edge + Stage 4 (`200 ms`) → token travels to `Dead-Letter Archive` (`500 ms`) → outcome badge `Archived (DLQ) · Ready for replay` (`200 ms`). | `900 ms` | `ease-out` / `ease-in-out` | `1.2 s` clip / Wait | Cancel & retarget to Stage 4 | Snap to Stage 4 + `Archived (DLQ)` state |
| **6. Closing Summary Hold** | Auto / End | Raise all visited stages to balanced readable contrast; show complete traversed path (`3 attempts · 1 min, 5 min backoff → DLQ`) and final caption. | `250 ms` | `ease-out` | `3.0 s` clip (`2.5–4.0 s`) before stop/loop / Paused | `Replay` resets cleanly to Beat 0/1 | Static complete annotated diagram |

- **Total standalone clip runtime:** `~18.5 s` (`~7 s` active motion + `~11.5 s` structured reading/inflection/closing holds). Never cut to blank or an end card before the full `3.0 s` closing hold completes.

---

## 3. Interactive Docs Widget Controls & Interruption

- **Default entry state:** Start **paused** on Beat 0 (or Step 1) with full scaffolding visible and a clear primary `Play` button. Do not trap docs readers in an unpausable autoplay loop; if viewport-triggered playback is used, honor `prefers-reduced-motion`, stop cleanly at Beat 6, and keep controls visible at all times.
- **Required keyboard-accessible controls:**
  - **Play / Pause** (`Space` / `Enter` on focused control; required for any self-advancing visual over `~5 s`).
  - **Step Back / Step Forward** (`ArrowLeft` / `ArrowRight`) to inspect one beat at a time without watching the whole sequence.
  - **Direct step selector / scrub bar:** 6 labeled stops (`Overview`, `1. Ingest & Sign`, `2. Primary Attempt`, `3. Retry #1 (1m)`, `4. Retry #2 (5m)`, `5. Dead-Letter Archive`) showing `Step X of 6` so readers can jump straight to backoff or DLQ behavior.
  - **Replay** button at end state.
  - **Static view toggle (`Show full diagram`):** Snaps immediately to the Beat 6 complete annotated state so a reader who just wants to scan the whole pipeline can bypass stepping altogether.
- **Interruption handling:** Keep all controls enabled mid-animation. Rapid clicks or scrubbing immediately cancel active tweens and `setTimeout` hold/wait timers, clear intermediate badges, and retarget directly to the selected step—never queuing stale transitions, stranding the token mid-edge, or leaving a mismatched `Attempt X of 3` badge.
- **Screen-reader hygiene:** Announce the concise step caption via a debounced `aria-live="polite"` region only when the active step changes (never per frame). Mark the traveling token, progress ring, and decorative SVG paths `aria-hidden="true"`.

---

## 4. Reduced Motion & Static Inspection Parity

Motion is an enhancement layered on top of a complete, accurate diagram—never the sole carrier of pipeline semantics.

- **Interactive widget (`prefers-reduced-motion: reduce`):**
  - Disable all token travel, stroke-draw sweeps, and filling wait rings.
  - Default to a **click-through static step sequence**: pressing `Step Forward`, `Step Back`, or any step pill snaps immediately (`0 ms`) to that step's highlighted node, active path, discrete `Attempt X of 3` / `Wait: 1 min` badge, and caption.
  - Keep the **Show full diagram** option available so reduced-motion users can also view the single complete numbered diagram immediately.
- **Standalone clip (`<video>` / embedded export):**
  - **Poster frame:** Export the complete Beat 6 annotated diagram (all 4 stages, `1 min` / `5 min` dashed retry labels, and DLQ path) as the video's static poster—never a blank canvas or mid-transition frame.
  - **Playback behavior:** Do not autoplay under `prefers-reduced-motion: reduce`; show the static poster frame by default while allowing the reader to press `Play` intentionally, with native/accessible Play/Pause, Scrub, and Replay controls.
- **Universal non-motion parity (docs page & print/PDF):**
  - Include a concise **numbered text walkthrough** directly beneath or expandable next to the widget (covering Ingest & Sign, Primary Attempt failure, Retry #1 at `1 min`, Retry #2 at `5 min`, and Dead-Letter Archive after final failure).
  - For `@media print` / PDF exports, render the Beat 6 complete static diagram + numbered walkthrough instead of an interactive control bar.

---

## 5. Pre-Ship & Export QA Checklist

- **Exported video file (inspect actual rendered frames, not only editor preview):**
  1. **Frame 0 / Poster:** Full 4-stage scaffolding, clear title, zero blank canvas, zero clipped or overlapping labels.
  2. **Failure & retry branch frames (Beats 2, 3, 4):** Confirm dashed/dotted line styles read clearly in grayscale, `Attempt 1/2/3 of 3` matches the exact pass, and `Wait: 1 min (compressed)` / `Wait: 5 min (compressed)` labels are legible.
  3. **Mid-transition frame:** Confirm no horizontal digit jitter (`tabular-nums`), no orphaned badges from the prior beat, and no token colliding with node labels.
  4. **Final hold frame (Beat 6):** Confirm the complete traversed path and DLQ end state sit cleanly inside safe margins and hold for the full `~3.0 s`.
- **Interactive widget:**
  1. **Rapid-click stress test:** Mash `Step Forward`, `Step Back`, and step pills mid-transition; verify zero frozen states, zero queued jumps, and accurate attempt counters.
  2. **Reduced-motion pass:** Enable OS `prefers-reduced-motion: reduce`; verify instant, accurate step snaps with zero sliding tokens or pulsing indicators.
  3. **Narrow/mobile viewport & performance:** Verify labels do not clip or overlap at narrow doc-column widths, and animate only GPU-friendly `transform` and `opacity` (plus SVG `stroke-dashoffset` where needed) rather than layout properties.
