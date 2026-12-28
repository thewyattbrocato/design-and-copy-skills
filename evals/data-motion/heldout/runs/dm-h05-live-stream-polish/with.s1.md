*Assumptions: interactive web wallboard used continuously by frequent-use dispatchers, honoring system `prefers-reduced-motion`. All durations and thresholds below are starting points.*

---

### 1. Fixes for the four current issues

1. **Wait-time line redrawing from zero → Append and slide in place**
   - Bind line points by stable `bucket_timestamp` (never array index) and never clear or grow from zero on poll or initial load.
   - On each 10-second poll, append only the newest point/segment on the right and slide the rolling window left by one interval (`250–350 ms`, `ease-out`, zero bounce), dropping the oldest point off the left edge while existing history stays stationary.
   - If a poll returns no new bucket (e.g., delayed packet), hold the existing path steady—do not redraw.

2. **Hub bars pulsing 70%–100% opacity → Static bars, one quiet status indicator**
   - Remove all continuous opacity pulsing from the 6 horizontal hub bars. Keep bars at full resting contrast so operators can read real count changes at a glance.
   - Bind each bar by stable `hub_id` (not rank/array index). When a hub's active courier count changes meaningfully, transition only its bar length in place (`200–350 ms`, `ease-out`, zero bounce) with `font-variant-numeric: tabular-nums` on the bar-end count.
   - Replace the pulsing "alive" signal with a single quiet header status control (see Section 3).

3. **Bouncy 1%-trigger axis rescaling → Zero-anchored scale with headroom and hysteresis**
   - Remove bounce/elastic easing from all axes and marks. Keep horizontal hub bars anchored at `0` on their value axis (and keep the wait-time y-axis honest and clearly labeled).
   - Add **15–25% headroom** above the current peak, snapped to clean round ticks (e.g., `0, 20, 40, 60, 80`).
   - Apply **hysteresis** so minor `1%` fluctuations never move the axis:
     - **Expand promptly** only when a real value reaches `≥ 95%` of (or exceeds) the current ceiling, using a crisp, non-bouncy `250–350 ms` `ease-out` rescale with a brief, subtle highlight on the updated tick labels so operators notice the scale changed.
     - **Shrink slowly** only after the maximum stays below `60%` of the current axis ceiling for `3–5` consecutive polls (`30–50 s`).
   - If an axis rescale and a bar-length update occur on the same poll, rescale the axis first (`250 ms`), then update bar lengths (`250 ms`)—or cancel and snap/retarget cleanly if the user toggles a view mid-transition.

4. **Silent late-telemetry jumps → Provisional styling + explicit revision cues**
   - Visually separate **provisional/open** buckets (e.g., the trailing 2–3 minutes that can still receive late pings) from **finalized** points using a dashed trailing segment and hollow data markers, with a concise inline label (`Provisional (last 2m)`).
   - When a late reading revises an earlier point, adjust only that single point's position (`250 ms`, `ease-out`) and mark it visibly:
     - Add a small persistent **revision ring/dot** on the revised point for the remainder of its time in the rolling window.
     - Show `Revised` plus prior → updated values in its hover/focus tooltip (e.g., `14:18 · Revised: 4.2m → 5.1m`).
     - Surface a quiet, non-blocking note in the status strip (`1 earlier point revised at 14:18`) that clears after `~10–20 s` or on next acknowledgment—never trigger a full chart redraw.

---

### 2. Update cadence, batching, and subtle change highlighting

- **Cadence & batching:** Align visual commits to the `10 s` poll cycle. If the backend ever bursts multiple payloads (e.g., reconnect catch-up or late telemetry batches), coalesce them into a single frame update rather than firing rapid back-to-back animations (`≥ 1–2 s` minimum spacing between visual commits).
- **Noise deadband:** Skip bar transitions and change highlights when a hub changes by less than `~1–2%` or `< 1` meaningful unit (e.g., `±1` courier on a `100`-courier hub). Update the `tabular-nums` label quietly without motion.
- **Transient change highlighting (normal deltas):** When a hub bar or wait-time point shifts beyond the deadband, apply a calm, non-moving cue—a soft row tint or subtle halo around the new point—that fades out over `800–1,200 ms` (`ease-out`). Do not scale-pop, shake, or flash the mark.
- **Spike / threshold highlighting (real incidents):** Reserve strong accent/warning styling strictly for breached operational SLA thresholds (e.g., wait time `> [SLA threshold]` or hub couriers `< [min threshold]`). Pair color with a direct inline callout/icon and static threshold reference line so spikes stand out immediately against a calm wallboard.

---

### 3. Live status and pause controls

Because the wallboard auto-updates continuously past `5 s`, place one compact, keyboard-accessible control group in the wallboard header:

- **Status pill:** `Live` (calm solid dot, no pulse) · `Paused` · `Reconnecting` · `Stale` (if `> 2` missed polls, e.g., `> 25 s`).
- **Timestamp:** `Updated 14:22:10` (or `Updated 4s ago`) set in `tabular-nums` so digits never jitter horizontally.
- **Pause / Resume button:** Always visible, keyboard-focusable (`Space`/`Enter` or `P` shortcut when focused).
  - While paused, buffer incoming polls without moving either chart and display a quiet counter (`3 updates buffered`) with a one-click **`Resume live`** action that jumps cleanly to the latest state (no fast-forward replay).
  - Optionally auto-pause when a dispatcher actively hovers/inspects a historical or revised point, clearly showing `Paused while inspecting` with immediate resume on blur/mouse-leave.

---

### 4. Reduced-motion behavior and accessible parity

- **`prefers-reduced-motion: reduce`:**
  - Disable all sliding window sweeps, bar-length transitions, axis rescaling animations, and fade-out highlight sweeps.
  - Swap updated bar lengths, line points, axis ticks, and timestamps **immediately in place** on each 10-second poll—never leave charts blank, half-drawn, or still morphing.
  - Keep non-moving state cues intact: `Live / Paused` status, `tabular-nums` timestamp, provisional dashed styling, persistent revision rings, and SLA threshold badges.
- **Non-motion & screen-reader parity:**
  - Provide a concise plain-text summary strip (e.g., `6 hubs · [total] active couriers · Avg wait [X.X min]`) and an expandable/toggleable accessible data table backing both charts.
  - Do **not** attach `aria-live="polite"` to every 10-second poll (it floods screen readers). Reserve debounced `aria-live="polite"` announcements strictly for user-triggered `Pause/Resume` changes, connection loss (`Reconnecting`/`Stale`), and breached SLA alerts. Mark purely decorative dots/halos `aria-hidden="true"`.

---

### 5. Compact implementation handoff

| Event | Target & Key | Visual change | Duration (start) | Easing | Interruption | Reduced motion |
| --- | --- | --- | --- | --- | --- | --- |
| **10s poll (line)** | Line segments (`bucket_timestamp`) | Append new point, slide window left 1 step | `250–350 ms` | `ease-out` | Cancel & commit latest | Instant in-place swap |
| **10s poll (bars)** | Hub bars (`hub_id`) | Length change if delta `> deadband` | `200–350 ms` | `ease-out` | Retarget from current width | Instant width update |
| **Axis rescale** | Value axis + ticks | Expand at `≥ 95%` max; shrink after `3–5` polls `< 60%` | `250–350 ms` | `ease-out` (0 bounce) | Sample live domain | Instant domain update |
| **Meaningful delta** | Changed hub row / new point | Soft background tint or dot halo fade-out | `800–1,200 ms` | `ease-out` | Reset fade on new delta | Brief static border/badge only |
| **Late revision** | Historical point (`bucket_timestamp`) | Adjust point height + persistent revision ring + status note | `250 ms` | `ease-out` | Commit revised value | Instant point update + ring |
| **Pause / Resume** | Wallboard feed | Freeze display, buffer polls; jump to latest on resume | `0 ms` (or `150 ms` snap) | — | Immediate toggle | Immediate toggle |

### Quick QA checks before shipping
- Watch `5+` consecutive polls with `≤ 1%` hub fluctuations: confirm zero redraw-from-zero, zero bar pulsing, and zero axis movement.
- Inject a `+40%` spike followed by a return to baseline: confirm immediate non-bouncy expansion with `15–25%` headroom, clear SLA callout, and delayed shrink-back after `3–5` quiet polls.
- Inject a late correction for `t - 2 min`: confirm only that point updates, shows a revision ring + tooltip diff, and logs a quiet status note.
- Toggle `prefers-reduced-motion: reduce` and test `Pause/Resume` via keyboard: confirm instant, accurate updates with zero residual motion and intact labels/table.
