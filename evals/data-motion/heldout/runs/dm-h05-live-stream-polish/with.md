*Assumptions: frequent-use web wallboard viewed for multi-hour shifts, with system `prefers-reduced-motion` honored; all durations and thresholds below are starting points.*

---

### 1. Fix the Four Root Issues

#### A. Wait-time line clearing and redrawing from zero
- **Fix:** Append and update in place—never clear the path or replay a left-to-right sweep on polls or initial load.
- **Behavior:** Bind data points by stable `timestamp` key. On each poll, append only the newly arrived segment on the right and slide the rolling window by one interval (`250–350 ms`, `linear` or `ease-out`, zero overshoot), dropping only the oldest point off the left edge while existing history stays stationary.
- **Missing data:** If a poll returns a gap, break the stroke (or render a labeled dashed bridge) rather than drawing a solid line across unmeasured time.

#### B. Hub bars pulsing 70%–100% opacity to "show it is live"
- **Fix:** Remove the opacity pulse completely. Constant breathing causes visual fatigue and trains dispatchers to tune out real movement.
- **Behavior:** Bind the 6 horizontal bars by stable `hub_id` key (never array index), keep the value baseline anchored at `0`, and transition only bars whose values actually changed (`200–350 ms`, `ease-out`, zero bounce). Format bar-end courier counts with `font-variant-numeric: tabular-nums` and source integer precision.
- **Replacement for "live" proof:** Use a single calm header status pill plus a `tabular-nums` timestamp (see Section 4).

#### C. Value axis rescaling with a bounce on 1% changes
- **Fix:** Eliminate bounce/elastic easing on all quantitative marks and axes (overshoot displays values that never occurred). Apply **headroom + hysteresis** to both the hub bars' value axis and the wait-time line's y-axis:
  - **Headroom:** Set the ceiling `15–25%` above the current peak, snapped to clean round ticks (bars always anchored at `0`).
  - **Expand promptly:** Only rescale upward when a real value approaches or exceeds the ceiling (`250–350 ms`, `ease-out`, no bounce), paired with a brief, subtle highlight on the updated tick labels so operators register that the scale changed rather than misreading every other hub as shrinking.
  - **Shrink with hysteresis:** Step the ceiling down only after all values remain below `< 60%` of the current axis max for `3–5` consecutive polls (`30–50 s`).

#### D. Late telemetry silently rewriting a point 2 minutes earlier
- **Fix:** Distinguish provisional data from finalized data, and visibly flag retrospective corrections instead of snapping history silently.
- **Provisional tail:** Style the open/unsettled window (e.g., the trailing `2–3 min` where late telemetry can still land) with a subtle visual cue—such as a hollow point marker or lightly dashed trailing segment—labeled `Provisional` in the legend/tooltip.
- **Visible revision state:** When a corrected reading arrives for an earlier timestamp:
  - Transition only that point and its two adjacent line segments smoothly (`250–350 ms`, `ease-out`, no global redraw).
  - Place a persistent, low-noise **revision ring** (or small diamond marker) on the corrected point for the remainder of its stay in the rolling window.
  - Show `Revised` plus prior vs. updated values (e.g., `4.2 min → 5.6 min`) in the point's hover/focus tooltip.
  - Surface a quiet, non-blocking note in the feed status bar (e.g., `1 earlier point updated (14:20)`).

---

### 2. Update Cadence, Batching, and Noise Deadband

- **Cadence & batching:** Keep the `10 s` poll interval as a single atomic render frame—never dribble individual hub or point updates across staggered timers. If the backend later moves to WebSockets/SSE, coalesce incoming bursts into calm `2–5 s` (or `10 s`) batches.
- **Noise deadband:** Skip bar animation and change highlights for sub-threshold jitter (e.g., `< 1–2%` change or `< 1` courier / `< 0.1 min` wait time). Update the numeric readout quietly in place so routine noise never steals attention from a real spike.
- **Interruption safety:** If a user triggers a manual refresh or timeframe toggle mid-transition, cancel the in-flight animation and retarget smoothly from the current rendered positions—never queue stale jumps or lock controls.

---

### 3. Subtle Change Highlighting

- **Routine meaningful change** (exceeds deadband, within normal SLA): Apply a calm, transient emphasis—a soft background tint on the changed hub row or a faint halo around the newly appended/revised wait-time point—that fades out over `800–1,200 ms` (`ease-out`). Keep the bar and dot geometry completely steady (no scale pop or shake).
- **Real spikes / SLA breaches:** Reserve high-contrast warning color strictly for breached operational thresholds, always paired with a non-color cue (explicit threshold line, concise badge/icon, and direct value callout at the peak) so spikes stand out immediately against a calm wallboard.

---

### 4. Pause and Live Status Controls

Place one compact control bar in the wallboard header:
- **Status indicator + clock:** A static dot (no pulse) + text state (`Live`, `Paused`, `Stale — reconnecting`) paired with a `tabular-nums` timestamp (`Updated 14:22:10` or `Updated 6s ago`).
- **Pause / Resume control:** Required for any auto-updating visual running longer than `~5 s`. Must be keyboard-accessible (`Space` or `Enter` on focus) and clearly toggle `Live` ↔ `Paused`.
- **Inspect-friendly buffering:** Optionally auto-pause when a dispatcher hovers or focuses a point/bar to read a tooltip, displaying a calm buffered badge (`Paused · 2 new updates`) and a one-click **Jump to live** button so the chart never shifts under their cursor.
- **Assistive-technology hygiene:** Never attach `aria-live` to every `10 s` poll. Use `aria-live="polite"` (debounced) only for meaningful state changes: pause/resume toggles, connection loss/recovery, SLA breaches, and late-telemetry revision summaries. Mark decorative halos `aria-hidden="true"`.

---

### 5. Reduced-Motion Behavior & Non-Motion Parity

- **Under `prefers-reduced-motion: reduce`:**
  - Disable all sliding window scrolls, bar-length transitions, axis transitions, and highlight fades (`0 ms`).
  - Swap updated bar lengths, line points, axis ticks, and `tabular-nums` readouts **immediately and accurately in place** on each poll—never leave the chart blank, frozen, or mid-morph.
  - Keep all non-motion state cues intact: the `Live / Paused` status + timestamp, revision rings on late-corrected points, threshold lines, and SLA badges.
- **Non-motion parity:** Pair the charts with a concise live summary line (e.g., highest-load hub and current rolling wait time) and a keyboard-accessible/expandable underlying data table with hub counts, wait times, and revision flags.

---

### 6. Compact Implementation Spec

| Element | Trigger | Key Binding | Change (`from → to`) | Duration (start) | Easing | Reduced Motion |
| --- | --- | --- | --- | --- | --- | --- |
| Wait-time line | `10 s` poll | Point `timestamp` | Append right segment, slide window by 1 step | `300 ms` | `linear` / `ease-out` | Instant swap in place |
| Hub bars (6) | `10 s` poll (above deadband) | `hub_id` | Bar width `prev → next` (0-anchored), `tabular-nums` label | `250 ms` | `ease-out` | Instant width + label swap |
| Axis rescale | Peak > ceiling or `< 60%` for `3–5` polls | Axis domain | Smooth linear domain shift + brief tick highlight | `300 ms` | `ease-out` (no bounce) | Instant domain + tick swap |
| Change highlight | Delta > deadband | `hub_id` / `timestamp` | Row tint or point halo `1 → 0` opacity | `1,000 ms` | `ease-out` | Static subtle badge or none |
| Late revision | Corrected past point | Point `timestamp` | Update point + 2 adjacent segments; add revision ring + status note | `300 ms` | `ease-out` | Instant point update + ring + note |
| Live status | Poll / user toggle | Control state | `Live` / `Paused` + `tabular-nums` clock (no pulse) | `0 ms` | — | Identical |

### Quick QA Checks Before Ship
1. **1% noise test:** Feed `5` consecutive polls with `±1%` hub jitter—confirm zero axis movement, zero bar animation, and zero pulsing.
2. **Spike + cooldown test:** Inject a `2×` hub surge, then return to baseline—confirm immediate non-bouncy upward rescale with tick highlight, and downward step only after `3–5` quiet polls.
3. **Late correction test:** Revise a wait-time point from `2 min` ago—confirm no full-line redraw, a visible revision ring on that point, old→new values in the tooltip, and a quiet status note.
4. **Reduced-motion & pause test:** Enable `prefers-reduced-motion: reduce` and toggle Pause/Resume during active polls—confirm instant accurate updates with zero residual motion, buffered update count while paused, and clean jump back to live.
