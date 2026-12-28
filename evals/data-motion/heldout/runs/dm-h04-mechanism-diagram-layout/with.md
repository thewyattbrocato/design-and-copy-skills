*Assumptions: interactive web docs widget and silent-first standalone exported clip (16:9 or docs-column aspect), honoring system `prefers-reduced-motion`. All durations below are starting points.*

---

## 1. Scaffolding & Spatial Layout (Frame 0 / Resting State)

Display the entire pipeline structure in a calm, muted resting state **before** any token moves. Do not fly boxes in from off-screen or reflow nodes mid-walkthrough.

- **Layout geometry (fixed coordinates):**
  - **Main horizontal lane (top):** `[1. Ingest & Sign]` → `[2. Primary Dispatch]` → `[Customer Endpoint]` (shown as a lightweight external target so the failed HTTP response has a clear origin).
  - **Retry return lane (middle-lower):** A dedicated loop branching down from `Primary Dispatch` on failure into `[3. Exponential Backoff Retry Queue]` and returning back up into `Primary Dispatch`.
  - **Terminal failure lane (bottom-right):** A branch from `Primary Dispatch` (or from the retry limit check) into `[4. Dead-Letter Archive]`.
- **Direct labels, zero legend ping-pong:** Attach plain labels directly to every node and branch (`Primary`, `Failed · Retry`, `Final Failure → DLQ`). Keep a fixed, `tabular-nums` status readout pinned near Stage 2 (`Attempt 1 of 3` → `Attempt 2 of 3` → `Attempt 3 of 3`).
- **Path differentiation without color alone:**
  - Primary dispatch path: **solid** stroke.
  - Failure / retry loop: **dashed** stroke with directional arrowheads, dedicated return lane, and inline status badge (`503`).
  - Dead-letter path: **dotted or double-stroked** terminal branch with an explicit archive icon and label (`Max retries reached`).
- **Stable entity binding:** Bind the single webhook payload token (e.g., a small labeled chip `evt_01`) to a stable domain key (`webhook_id`) across the entire sequence—never swap or recreate it by index, and never teleport it across gaps.

---

## 2. Progressive Choreography & Beat-by-Beat Spec

Every step follows the same predictable 4-part micro-beat: **Spotlight node + outgoing edge** (`~180–220 ms`, `ease-out`) → **Move single token** (`~350–500 ms`, `ease-in-out`, zero bounce/overshoot) → **Show local outcome badge** (`~180–220 ms`, `ease-out`) → **Hold to read**.

After each beat completes, drop visited nodes and traversed edges to a **dimmed resting contrast** with a faint breadcrumb tint along already-traversed edges—never erase earlier steps, so readers can trace how the retry loop returns to Stage 2 and where the final failure diverges.

### Handoff Specification Table

| Step / Beat | Trigger | Target & Key | Visual Change (`from → to`) | Duration (start) | Easing | Hold (Clip / Widget) | Interruption (Widget) | Reduced Motion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **0. Orienting hold** | Load / Frame 0 | Full scaffolding (`pipeline_root`) | All 4 stages + endpoint + paths visible at muted resting contrast; title & caption ready | `0 ms` (already rendered) | — | `1.5 s` / Paused on Step 1 | Ready for Play or Step | Static full scaffolding + Step 1 caption |
| **1. Ingest & Sign** | Beat 1 / Step 1 | Node 1 (`stage_ingest`), token (`evt_01`), badge (`sig_badge`) | Spotlight Stage 1 (`200 ms`), token enters Stage 1 (`350 ms`), outcome badge `Signed · HMAC` appears (`200 ms`) | `750 ms` | `ease-out` / `ease-in-out` | `1.2 s` / Pause on click | Cancel & retarget/snap to target step | Instant snap to Stage 1 highlighted + `Signed · HMAC` |
| **2. Primary Dispatch (Attempt 1)** | Beat 2 / Step 2 | Edge `1→2`, Node 2 (`stage_dispatch`), Counter (`attempt_cnt`), token (`evt_01`) | Dim Stage 1; spotlight `1→2` & Stage 2 (`200 ms`); slide `evt_01` to Stage 2 → Endpoint (`450 ms`); counter shows `Attempt 1 of 3`; Endpoint returns `503 Timeout` badge (`200 ms`) | `850 ms` | `ease-out` / `ease-in-out` | `1.4 s` / Pause on click | Cancel & retarget from current `x,y` or snap | Instant snap to Stage 2 + `Attempt 1 of 3` + `503 Timeout` |
| **3. Queue & Backoff #1 (1 min)** | Beat 3 / Step 3 | Dashed failure edge `2→3`, Node 3 (`stage_retry`), delay ring (`delay_1m`), token (`evt_01`) | Dim primary edge; spotlight dashed failure branch (`200 ms`); slide `evt_01` into Stage 3 (`400 ms`); badge `Wait: 1 min (compressed)` + linear ring fill (`700 ms`) | `1,300 ms` | `ease-out` / `ease-in-out` / `linear` (ring) | `1.2 s` / Pause on click | Cancel ring/slide; snap if stepped | Instant snap to Stage 3 + static `Wait: 1 min (compressed)` badge |
| **4. Retry #1 Dispatch (Attempt 2)** | Beat 4 / Step 4 | Return edge `3→2`, Node 2 (`stage_dispatch`), Counter (`attempt_cnt`), token (`evt_01`) | Trace return loop `3→2` explicitly (`450 ms`); update counter cleanly `Attempt 1 of 3 → Attempt 2 of 3` (`tabular-nums`); re-dispatch to Endpoint (`300 ms`); badge `503 Timeout` (`200 ms`) | `950 ms` | `ease-in-out` / `ease-out` | `1.3 s` / Pause on click | Cancel & retarget/snap | Instant snap to Stage 2 + `Attempt 2 of 3` + `503 Timeout` |
| **5. Queue & Backoff #2 (5 min)** | Beat 5 / Step 5 | Dashed failure edge `2→3`, Node 3 (`stage_retry`), delay ring (`delay_5m`), token (`evt_01`) | Slide `evt_01` back into Stage 3 (`400 ms`); badge `Wait: 5 min (compressed)` + linear ring fill (`800 ms`, slightly longer/distinct stepped tick to reinforce exponential growth vs. 1 min) | `1,200 ms` | `ease-in-out` / `linear` (ring) | `1.2 s` / Pause on click | Cancel ring/slide; snap if stepped | Instant snap to Stage 3 + static `Wait: 5 min (compressed)` badge |
| **6. Retry #2 Dispatch — Final Failure (Attempt 3)** | Beat 6 / Step 6 | Return edge `3→2`, Node 2 (`stage_dispatch`), Counter (`attempt_cnt`), token (`evt_01`) | Trace return loop `3→2` (`450 ms`); update counter `Attempt 2 of 3 → Attempt 3 of 3`; re-dispatch (`300 ms`); badge `503 · Retries Exhausted` (`200 ms`) | `950 ms` | `ease-in-out` / `ease-out` | `1.4 s` / Pause on click | Cancel & retarget/snap | Instant snap to Stage 2 + `Attempt 3 of 3` + `Retries Exhausted` |
| **7. Dead-Letter Archive & Closing Hold** | Beat 7 / Step 7 | Terminal edge `2→4`, Node 4 (`stage_dlq`), token (`evt_01`), full breadcrumb path | Spotlight terminal branch (`200 ms`); slide `evt_01` into Stage 4 (`450 ms`); badge `Archived · Manual Replay Ready` (`200 ms`); subtly brighten full traversed path so the complete journey reads at a glance | `850 ms` | `ease-out` / `ease-in-out` | `3.5 s` / Final state | Ready for Replay or Step | Instant snap to Stage 4 + full traversed path highlighted |

### Handling Exponential Backoff & Compressed Time Honestly

- Never let a `0.7 s` pause imply that retry #1 and retry #2 happen immediately. Always pair the queue dwell with an explicit badge (`Wait: 1 min (compressed)` and `Wait: 5 min (compressed)`) and a calm `linear` filling progress ring (no bouncy spinner).
- Keep the attempt counter discrete (`Attempt 1 of 3`, `Attempt 2 of 3`, `Attempt 3 of 3`) in `font-variant-numeric: tabular-nums` so digits never jitter horizontally. Switch the counter at the exact moment the token arrives back at Stage 2—never mid-flight.

---

## 3. Pacing & Runtime Budget (Standalone Clip vs. Interactive Widget)

- **Standalone exported clip (`~19.5 s` total starting point):**
  - Opening orienting hold: `1.5 s` (full labeled diagram, title, zero movement).
  - Active choreography (Steps 1–7 motion + per-beat reading holds): `~14.5 s` (`6.85 s` motion + `~7.7 s` reading holds distributed across inflection points).
  - Closing summary hold: `3.5 s` (frozen on the complete, labeled final state with the full traversed path visible before any loop or end card).
  - *Silent-first rule:* Every step caption (`≤ 10 words`, pinned to a fixed caption bar beneath the diagram) and inline badge must explain the failure/retry mechanism completely with audio off.
- **Interactive docs widget:**
  - **Default on load:** Start **paused on Step 1** (or Step 0 resting overview) with a prominent `Play` button so readers scanning docs are never pulled into an unpausable autoplay loop.
  - If auto-advance is enabled while playing, use the same `~1.2–1.5 s` reading holds per step; clicking `Next` / `Back` or any step indicator pauses auto-play and jumps directly to that step.

---

## 4. Interactive Controls & Accessibility

- **Control bar (keyboard-accessible, always active during animation):**
  - `Play / Pause` (Space / Enter)
  - `Step Back` / `Step Forward` (Left / Right arrows when focused)
  - Direct step pills or scrub bar (`Step 1 of 7` through `Step 7 of 7` with short step titles: `Ingest`, `Attempt 1`, `Wait 1m`, `Retry 1`, `Wait 5m`, `Retry 2`, `DLQ`)
  - `Replay` button (and a `View Static Overview` toggle for readers who want to inspect the entire flow at once)
- **Interruption handling:** Never disable controls while a beat is animating. Rapid clicks or scrubbing immediately cancel the in-flight animation and retarget (or snap cleanly) to the newly requested step—no queued stale jumps, no frozen state, and no token stranded mid-edge.
- **Assistive technology:**
  - Announce active step captions in a debounced `aria-live="polite"` region (triggered once per step change, never per animation frame).
  - Mark the moving token, progress ring, and decorative edge strokes `aria-hidden="true"`.
  - Animate only `transform` and `opacity` (or `stroke-dashoffset`) so layout never jitters.

---

## 5. Reduced Motion & Static Inspection Parity

Motion is an enhancement layered on top of a complete graphic—never the only carrier of the pipeline rules.

- **Interactive widget (`prefers-reduced-motion: reduce`):**
  - Replace all traveling tokens, ring fills, and animated transitions with a **click-through static step sequence**: pressing Next/Back or clicking a step pill snaps (`0 ms`) directly to that step's highlighted node, active path, outcome badge, `tabular-nums` attempt counter, and caption. No sliding tokens, no pulsing rings, no blank frames.
- **Standalone exported clip:**
  - Ship a meaningful **static poster frame** showing the complete labeled final state (all 4 stages, both retry intervals `1 min` / `5 min`, and the traversed path to Dead-Letter Archive)—never a blank frame or mid-fade blur.
  - Expose native or accessible `Play / Pause`, `Scrub`, and `Replay` controls; do not autoplay unpausably.
  - When `prefers-reduced-motion: reduce` is active on the page hosting the clip, render the static poster/overview by default while keeping the `Play` button available if the reader intentionally chooses to watch.
- **Static inspection & non-motion parity (for both widget and clip):**
  - Provide a **Static Overview** view (or printable/PDF-safe static diagram) where all 4 stages, numbered sequence badges (`1`–`7`), retry intervals (`1 min`, `5 min`), and final DLQ route are readable in one glance without clicking.
  - Pair the visual with a concise numbered text walkthrough directly beneath it:
    1. **Ingest & Sign:** Hookloom receives the event and signs the payload with HMAC.
    2. **Primary Dispatch (Attempt 1 of 3):** Sends the webhook to the customer endpoint; endpoint returns a failure (`503 Timeout`).
    3. **Exponential Backoff Queue (Retry #1):** Enqueues the event and waits **1 min**, then loops back to Dispatch (`Attempt 2 of 3`), which fails again.
    4. **Exponential Backoff Queue (Retry #2):** Re-queues the event and waits **5 min**, then loops back to Dispatch (`Attempt 3 of 3`), exhausting retries.
    5. **Dead-Letter Archive:** Moves the failed payload into the Dead-Letter Archive for inspection and manual replay.

---

## 6. Pre-Ship & Export QA Checklist

Inspect both the interactive build and the **actual exported video file** on these exact checks:
1. **Frame 0 / Poster:** Full labeled 4-stage scaffolding visible, crisp contrast, zero blank canvas, zero clipped labels at mobile/narrow doc widths.
2. **Failure & retry branch frames (Steps 2, 3, 4, 5, 6):** Pause on each beat and verify the `Attempt X of 3` counter, `Wait: 1 min (compressed)` / `Wait: 5 min (compressed)` badges, and dashed return loop align with the caption.
3. **Mid-transition frame:** Confirm no horizontal digit jitter on the attempt counter, no token teleporting across nodes, no bounce/overshoot, and no colliding inline labels.
4. **Final hold frame (Step 7):** Confirm `Archived` state, full traversed breadcrumb path, and `~3.5 s` hold before loop/end.
5. **Rapid-step & reduced-motion test:** Click Step Forward/Back rapidly mid-flight to verify clean cancellation; toggle `prefers-reduced-motion: reduce` and verify instant, accurate step snaps with zero residual motion.
