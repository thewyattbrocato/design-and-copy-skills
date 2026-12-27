Here is a focused polish plan to eliminate visual fatigue and make real operational spikes immediately legible on the Parcelbay Dispatch wallboard.

---

### 1. Fix the Four Root Issues

#### A. Wait-time line clearing and redrawing from zero
* **Root cause:** Unmounting/re-initializing the series on each poll destroys spatial memory and hides whether wait time is trending up or down.
* **Fix:**
  * **Update in place by timestamp:** Keep the chart mounted and key points by timestamp (not array index). On each poll, append only the new rightmost point and shift the time window left by one interval (`250–300ms`, `cubic-bezier(0.2, 0, 0, 1)`, no overshoot).
  * **Keep historical geometry stationary:** Existing points never drop to zero or replay.
  * **Anchor spikes visually:** Add a subtle static SLA/warning threshold line so spikes register immediately against a fixed reference.

#### B. Continuous 70%–100% opacity pulsing on all 6 hub bars
* **Root cause:** Ambient looping motion across large bars causes peripheral glare/headaches and destroys hierarchy—when everything moves, nothing signals a real change.
* **Fix:**
  * **Remove all continuous pulsing from the bars.** Keep hub bars at solid 100% fill at rest.
  * **Decouple "live" from data ink:** Move liveness to a single, small status indicator in the header (e.g., a static green dot + `Live · 14:24:10`, or a subtle single-tick pulse *only* on the 6–8px status dot when a payload arrives).
  * **Animate only changed bars:** Transition bar length (`200–250ms`, ease-out, no bounce) strictly for hubs whose courier count changed, and use `font-variant-numeric: tabular-nums` so counts don't jitter horizontally.

#### C. Bouncy y-axis / value-axis rescaling on 1% max changes
* **Root cause:** Tight auto-fitting shifts every bar/line simultaneously, making unchanged hubs look like they moved and masking spikes by quietly inflating the ceiling.
* **Fix:**
  * **Stepped ceilings with hysteresis (deadband):**
    * Snap the axis max to predictable round steps (e.g., multiples of 25 or 50 couriers; 5-minute steps for wait time) with **15–20% headroom** above the current peak.
    * **Expand immediately** if data exceeds ~90–95% of the current ceiling so real spikes are never clipped.
    * **Contract slowly:** Only scale down after the peak stays below ~65–70% of the ceiling for a sustained window (e.g., 5–10 minutes / 30+ polls).
  * **Eliminate bounce:** When a scale change is required, use a brief, critically damped ease-out (`200–250ms`, zero overshoot) and briefly tint the axis tick labels (`~1.5s`) or show a small `Scale adjusted` hint so dispatchers notice the ruler changed.

#### D. Silent jumps from late telemetry (2-minute backfills)
* **Root cause:** Mutating historical points without a visual cue erodes trust and can hide a spike that arrived late.
* **Fix:**
  * **Mark provisional vs. settled tail (optional but high-value):** If the newest 1–2 minutes are still settling, style the trailing segment as dashed or slightly lower contrast until finalized.
  * **Show a temporary visual diff on revision:** When a past point changes beyond a noise floor (e.g., `≥ 1 min` or `≥ 5%`):
    * Transition only the affected point/segment to its new height (`250ms`, ease-out).
    * Leave a **ghost marker** (hollow circle at the prior value + thin vertical delta stem) for `10–15 seconds` before fading out.
    * Surface a compact, non-blocking pill in the chart header—e.g., `14:22 revised (+1.8m · late telemetry)`—with hover/click details showing old vs. new values.

---

### 2. Update Cadence & Batching
* **Single-commit poll batching:** Keep the 10-second poll interval, but commit all updates from a poll (new wait-time point, hub bar deltas, and any late-telemetry revisions) in **one batched render** instead of staggered animations.
* **Diff before animating:** If a hub's count didn't change, don't trigger any transition or highlight. If a poll contains no meaningful delta, update only the header timestamp.
* **Fast-path spikes:** If you later relax routine hub-bar visual refreshes to every 20–30s to keep the wallboard calmer, **bypass the batch immediately** whenever a threshold is breached (e.g., wait time crosses SLA or a hub drops >15% active couriers).
* **Explicit stale detection:** If a poll fails or is delayed beyond `25s`, switch the header state to `Stale · Last update 30s ago` (amber) rather than leaving frozen data looking live.

---

### 3. Subtle Change Highlighting
Make the screen **quiet at rest and unmistakable on real spikes**:
* **Hub bars:** When a hub's count changes, show a brief, low-contrast highlight wash on the changed bar (`1.2–1.5s` fade-out) plus a small inline delta badge (`+4`, `-7`) that fades before the next poll (`~6–8s`). Keep ±1 churn visually quiet; reserve amber/red strictly for capacity drops or SLA breaches.
* **Wait-time line:** Keep the line neutral during normal operation. Highlight only the portion of the line above the SLA threshold in semantic warning/alert color, and trigger a **single one-shot ring pulse (`~1s`)** on the newest point *only* when a spike threshold is crossed.
* **Localize motion:** Gridlines, axis labels, and unaffected hubs remain completely static on routine updates.

---

### 4. Pause & Live Status Controls
Place a compact, high-legibility status bar in the wallboard header:
* **Three clear states:**
  * `Live` (solid green dot + exact timestamp `14:24:10`—avoid per-second ticking text like `1s, 2s, 3s` on a wallboard).
  * `Paused` (amber badge, user-initiated).
  * `Stale / Reconnecting` (amber/red badge, network or backend lag, with a manual `Retry` button).
* **Background queueing while paused:** Clicking **Pause** freezes all charts for inspection while polling continues in the background, showing `Paused · 3 updates queued` and a **Resume live** button that snaps cleanly to current state.
* **Auto-pause on inspection:** Automatically hold chart shifts while a dispatcher is hovering a data point or inspecting a late-telemetry revision, with a subtle `Paused on hover` indicator.

---

### 5. Reduced-Motion Behavior
Support **both** the OS/browser `prefers-reduced-motion: reduce` media query and an in-app **"Calm / Static Wallboard" toggle** (shared dispatch TVs rarely have OS accessibility settings enabled):
* **Zero spatial transitions:** Disable line shifting, bar-width interpolation, axis animations, and spike ring pulses (`0ms` snap updates).
* **Color and badge equivalents only:** Keep all informational cues intact using static visuals—solid delta chips (`-7`), static threshold coloring on spike segments, a static ghost dot + vertical stem for late-telemetry revisions, and the header revision/timestamp badges.

---

### Suggested Rollout Order
1. **Stop the headaches immediately:** Remove bar opacity pulsing, switch the wait-time line to timestamp-keyed incremental updates (no zero-redraw), and remove bounce easing.
2. **Stabilize comparisons:** Implement stepped axis ceilings with hysteresis, single-commit poll batching, and late-telemetry ghost markers + revision pill.
3. **Add operator controls & accessibility:** Ship the Live/Paused/Stale header bar, hover-pause, and `prefers-reduced-motion` + static wallboard toggle.
