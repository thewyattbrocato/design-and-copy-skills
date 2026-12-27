*Assumptions: Interactive web documentation widget plus a silent-first standalone exported clip; system `prefers-reduced-motion` is honored; all durations below are starting points; `[HTTP 503]` is used as a representative failure status.*

---

## 1. Layout, Scaffolding, and Visual Grammar (Frame 0 / Resting State)

Motion is justified here because directional flow, retry loops, and terminal branching *are* the mechanism. Still, the full diagram must read cleanly at rest before anything moves.

- **Show complete scaffolding on Frame 1:** Render all 5 fixed-position nodes in a calm, muted resting state (`opacity: 0.45–0.55` on strokes/badges, readable neutral text) before any token moves—never fly boxes in from off-screen or open on a blank canvas.
  - **Main horizontal spine (primary path):** `1. Ingest & Sign` → `2. Primary Dispatch Attempt` → `Customer Endpoint` (external target).
  - **Lower return lane (retry loop):** `Customer Endpoint` → `3. Exponential Backoff Retry Queue` → loops back to `2. Primary Dispatch Attempt`.
  - **Lower-right exit lane (terminal path):** `3. Exponential Backoff Retry Queue` (or post-final-failure branch from `2. Primary Dispatch Attempt`) → `4. Dead-Letter Archive`.
- **Direct labels, zero corner legends:** Attach concise plain-word labels directly to each node and branch. Anchor all node coordinates so nothing shifts or reflows during playback.
- **Separate branches without color alone:**
  - *Primary dispatch path:* solid stroke (`2 px`), standard arrowhead.
  - *Failure / retry loop:* dashed stroke (`6 4`), dedicated lower return lane, explicit inline labels (`Failed — [HTTP 503]`, `Retry #1 · 1 min`, `Retry #2 · 5 min`) plus status icon.
  - *Dead-letter branch:* double-dashed or dotted stroke (`2 4`), dedicated lower-right lane, explicit inline label (`Final failure — Archived`) plus archive icon.
- **Object constancy & stable identity:** Bind a single representative webhook token (`evt_01`, key `event_id`) across the entire walkthrough. Never spawn competing parallel tokens, and never teleport the token back to Stage 2—trace the return edge explicitly.
- **Honest counters and compressed delays:**
  - Pin a discrete attempt indicator (`Attempt 1 of 3` → `Attempt 2 of 3` → `Attempt 3 of 3`) above Stage 2 in `font-variant-numeric: tabular-nums`. Switch the digit cleanly when each dispatch begins—never cross-fade mid-flight.
  - Mark compressed backoff waits explicitly on Stage 3 with an inline clock badge (`Wait: 1 min (compressed)` and `Wait: 5 min (compressed)`) and a calm, linear-filling radial ring (`~700 ms` on screen) so readers never mistake a sub-second pause for an instant retry.

---

## 2. Progressive Choreography & Beat-by-Beat Handoff Spec

Every active step follows a predictable **four-part micro-beat**:
1. **Spotlight** active node + outgoing edge (`180–220 ms`, `ease-out`).
2. **Move** the single labeled token along the edge (`380–520 ms`, `ease-in-out`, zero bounce/overshoot).
3. **Show local outcome** badge at the receiving node (`180–220 ms`, `ease-out`).
4. **Hold to read** (`1.2–1.6 s` in the clip; paused or calm auto-advance in the widget).

After each beat, drop visited nodes and traversed edges to a **dimmed resting contrast** (`~0.55` opacity) with a faint persistent breadcrumb tint along the path already taken—never erase prior stages, so readers can trace how each retry loops back and where the final failure exits.

| Beat | Trigger | Target & Key | Change (`from → to`) | Duration (start) | Easing | Clip Hold | Interruption (Widget) | Reduced Motion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **0. Orienting Frame** | Load / Frame 0 | Full 4-stage scaffold + title | All nodes/edges visible at calm resting contrast; `Attempt 0 of 3` | `0 ms` (static) | — | `1.8 s` | Any control jumps straight to Beat 1+ | Identical static scaffold |
| **1. Ingest & Sign** | Play / Step 1 | Node 1 (`stage_ingest`), token (`evt_01`) | Spotlight Node 1 (`180 ms`) → token appears at Node 1 → badge `Signed (HMAC)` (`200 ms`) | `380 ms` | `ease-out` | `1.2 s` | Cancel & snap/retarget | Instant Beat 1 state |
| **2. Primary Dispatch (Attempt 1)** | Auto / Step 2 | Edge `1→2→Endpoint`, token (`evt_01`), counter | Spotlight `1→2→Endpoint` (`180 ms`) → counter switches to `Attempt 1 of 3` → token slides along solid spine (`480 ms`) → endpoint badge `Failed [503]` (`200 ms`); Node 1 dims to breadcrumb | `860 ms` | `ease-out` / `ease-in-out` | `1.4 s` | Cancel tween; retarget from live pos or snap to clicked step | Instant Beat 2 state + breadcrumb |
| **3. Queue & Backoff #1 (1 min)** | Auto / Step 3 | Dashed return edge `Endpoint→3`, token (`evt_01`), delay ring | Spotlight failure branch (`180 ms`) → token traces dashed lower lane into Node 3 (`420 ms`) → badge `Wait: 1 min (compressed)` + linear ring fill (`700 ms`) | `1,300 ms` | `ease-in-out` (move), `linear` (ring) | `1.3 s` | Cancel & retarget | Instant Node 3 state with static `Wait: 1 min` badge |
| **4. Retry #1 (Attempt 2)** | Auto / Step 4 | Dashed loop `3→2→Endpoint`, token (`evt_01`), counter | Spotlight return loop (`180 ms`) → token traces `3→2` (`380 ms`), counter switches to `Attempt 2 of 3`, token dispatches `2→Endpoint` (`380 ms`) → badge `Failed [503]` (`200 ms`) | `1,140 ms` | `ease-in-out` | `1.3 s` | Cancel & retarget | Instant Beat 4 state (`Attempt 2 of 3`, failed) |
| **5. Queue & Backoff #2 (5 min)** | Auto / Step 5 | Dashed return edge `Endpoint→3`, token (`evt_01`), delay ring | Spotlight return edge (`180 ms`) → token traces `Endpoint→3` (`420 ms`) → badge `Wait: 5 min (compressed)` + linear ring fill (`850 ms`, slightly longer to reinforce exponential growth) | `1,450 ms` | `ease-in-out` (move), `linear` (ring) | `1.3 s` | Cancel & retarget | Instant Node 3 state with static `Wait: 5 min` badge |
| **6. Retry #2 (Attempt 3 — Final)** | Auto / Step 6 | Dashed loop `3→2→Endpoint`, token (`evt_01`), counter | Spotlight return loop (`180 ms`) → token traces `3→2` (`380 ms`), counter switches to `Attempt 3 of 3`, token dispatches `2→Endpoint` (`380 ms`) → badge `Final Failure [503]` (`200 ms`) | `1,140 ms` | `ease-in-out` | `1.4 s` | Cancel & retarget | Instant Beat 6 state (`Attempt 3 of 3`, final failure) |
| **7. Dead-Letter Archive** | Auto / Step 7 | Dotted exit edge `Endpoint/3→4`, token (`evt_01`), Node 4 | Spotlight dead-letter branch (`180 ms`) → token slides into Node 4 (`450 ms`) → badge `Archived (DLQ)` (`200 ms`); full traversed path stays visible in muted breadcrumb tint | `830 ms` | `ease-in-out` / `ease-out` | `3.5 s` (closing hold) | Cancel & retarget | Instant final complete state |

### Standalone Clip Time Budget (~20 s total, silent-first)
- **Opening orienting hold:** `1.8 s` (title, 4-stage scaffold, clear labels—readable with sound off).
- **Active beats (Beats 1–7 motion + reading holds):** `~14.7 s` (never steal time from holds; if a shorter `12–15 s` cut is needed, trim token travel to `300–350 ms` rather than cutting reading holds below `1.0 s`).
- **Closing reading hold:** `3.5 s` frozen on the complete final frame showing the full traversed path, `Attempt 3 of 3`, both backoff labels (`1 min`, `5 min`), and `Archived (DLQ)` before any loop or end card.

---

## 3. Interactive Controls & Interruption (Docs Widget)

- **Default on page load:** Start **paused on Beat 1** (complete resting scaffold with `1. Ingest & Sign` highlighted and a prominent `Play` button). Never trap docs readers in a fast, unpausable autoplay loop; because total playback exceeds `~5 s`, visible playback controls are required.
- **Control bar (keyboard-accessible, Tab/Enter/Space/Arrow keys):**
  - **Play / Pause**
  - **Step Back** / **Step Forward**
  - **Direct step selector / scrub bar** showing `Step X of 7` plus short plain titles (`Ingest & Sign`, `Attempt 1`, `Backoff 1m`, `Retry #1`, `Backoff 5m`, `Retry #2`, `Dead-Letter`).
  - **Replay** (resets cleanly to Beat 1) and **Overview** toggle (freezes on the complete annotated diagram).
- **Interruption behavior:** Keep all controls active mid-animation. Clicking any step pill, pressing Step Forward/Back, or clicking a diagram node cancels the active tween immediately and transitions cleanly to the target beat—no queued stale animations, no disabled buttons, and no token stranded mid-edge.
- **Assistive technology:** Announce only the active step title and one-line caption in a single debounced `aria-live="polite"` region when the step changes (never per frame). Mark moving tokens, path highlights, and progress rings `aria-hidden="true"`.

---

## 4. Reduced Motion & Static Inspection

Treat motion as an enhancement layered over a complete, accurate diagram—never the sole carrier of pipeline semantics.

- **Interactive widget under `prefers-reduced-motion: reduce`:**
  - Disable all token slides, ring fills, and pulsing/glowing accents.
  - Convert the widget into a **click-through static step sequence**: pressing Step Forward/Back or clicking a step pill snaps immediately (`0 ms`) to that beat's highlighted node, dimmed breadcrumb path, discrete `Attempt X of 3` badge, outcome badge, and caption.
  - Default the **Overview** view to one click away (or initial state) so readers can see all 4 stages and failure branches simultaneously.
- **Static inspection (for any reader):**
  - Clicking any node or step pill pauses playback and holds that stage's state indefinitely for inspection.
  - Provide a **complete numbered static diagram** mode (all 4 stages, `1 min` and `5 min` retry loop labels, `Attempt 1–3` annotations, and Dead-Letter exit visible together) suitable for screenshots, copy-paste, or print/PDF docs.
  - Pair the widget with a **concise numbered text walkthrough** (4–7 short bullets directly beneath or in an expandable disclosure) so every timing, retry rule, and outcome is readable without motion.
- **Standalone exported clip:**
  - Ship a meaningful **static poster frame** showing the complete annotated final state (full traversed path, `1 min` / `5 min` backoff labels, `Archived (DLQ)`)—never a blank canvas or mid-transition blur.
  - Expose native/accessible play, pause, scrub, and replay controls; never force unpausable autoplay.
  - When embedded on pages where `prefers-reduced-motion: reduce` is active, display the static annotated final diagram by default while still allowing the reader to press Play intentionally.

---

## 5. Pre-Ship & Export QA Checklist

- **Exported clip frame checks (inspect the actual rendered file):**
  1. *Frame 0 / Poster:* Full 4-stage scaffold, title, and node labels legible with zero overlap and zero blank canvas.
  2. *Retry loop & inflection frames (Beats 2, 3, 4, 5, 6):* Verify `Attempt 1 of 3` / `2 of 3` / `3 of 3`, `Wait: 1 min (compressed)`, and `Wait: 5 min (compressed)` match the active pass with zero `tabular-nums` jitter.
  3. *Mid-transition frame:* Confirm zero bounce/overshoot on token motion, no colliding labels, and clear dashed/dotted distinction without relying on color alone.
  4. *Final hold frame:* Full traversed breadcrumb path and `Archived (DLQ)` state stay crisp inside safe margins for the full `~3.5 s` hold.
- **Interactive widget checks:**
  - *Rapid interruption:* Click across steps 1 → 5 → 2 → 7 rapidly; confirm zero stuck tokens, zero stale queued steps, and accurate `Attempt X of 3` counter.
  - *Reduced motion:* Toggle `prefers-reduced-motion: reduce` and step through Beats 1–7; confirm instant `0 ms` state snaps, zero residual animations, and intact text walkthrough.
  - *Narrow viewports:* Verify labels do not clip or rotate awkwardly on mobile widths (stack or scale cleanly while keeping the return loop readable) and animate only `transform`/`opacity` for smooth playback.
