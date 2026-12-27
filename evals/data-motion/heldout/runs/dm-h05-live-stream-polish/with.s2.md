*Assumptions: interactive web wallboard for frequent operational monitoring, honoring `prefers-reduced-motion`; all durations and thresholds below are starting points.*

---

### 1. Fixes for the four core issues

1. **Wait-time line: append in place instead of redrawing from zero**
   - Bind every point by a stable `timestamp` key—never clear the series on poll.
   - On each 10-second poll, slide the rolling window left by one slot (`250–350 ms`, `ease-out`), append only the new segment on the right, and drop the oldest point off the left edge. Keep historical segments completely still.
   - Render the initial load immediately with zero grow-from-zero entrance animation.

2. **Regional hub bars: remove continuous pulsing**
   - Delete the 70%–100% opacity pulse completely.
   - Bind the 6 horizontal bars by stable `hub_id`, anchored at a `0` baseline in a fixed order (unless the user explicitly sorts).
   - Animate only bars whose count changed above the noise deadband (`200–350 ms`, `ease-out`, zero bounce). Set bar-end counts and KPI readouts in `font-variant-numeric: tabular-nums` at source precision so digits do not jitter horizontally.

3. **Axis scaling: add headroom and hysteresis, remove bounce**
   - Remove bounce/elastic easing everywhere on axes and marks (overshoot briefly displays false values).
   - Maintain `15–25%` headroom above the current peak, snapped to clean round ticks, with bars anchored at `0`.
   - Use **hysteresis** to stop 1% noise from breathing the axis:
     - **Expand upward** promptly when a reading exceeds `90–95%` of the current max (`250–350 ms`, `ease-out`), paired with a brief subtle tick/gridline highlight (`600–800 ms`) so dispatchers see the scale shifted rather than mistaking steady bars for a drop.
     - **Shrink downward** only after values stay below `< 60%` of the current axis max for `3–5` consecutive polls (`30–50 s`).

4. **Late telemetry: mark provisional windows and visible revisions**
   - Visually separate the trailing **provisional** window (e.g., the last `2–3 min` where late packets still arrive) using a dashed trailing segment or hollow point markers and a quiet `Provisional` label, transitioning to solid ink once finalized.
   - When a 2-minute-old reading is revised, move only that point smoothly in place (`200–300 ms`, `ease-out`, no global redraw), attach a small persistent **revision ring** on the point, record `Revised: [prior] → [updated] [unit]` in its tooltip/inspector, and show a quiet status note (`1 earlier point updated`) for `5–10 s`.

---

### 2. Update cadence, batching, and noise deadband

- **Cadence & batching:** Keep the `10 s` poll interval as a single batched frame—coalesce any out-of-order or bursty responses so the chart never renders more than once per `10 s` tick (and never faster than `1–2 s` if pushed via websocket later).
- **Noise deadband:** Suppress bar animation and change highlights for sub-threshold jitter (e.g., `< 1–2%` change, `< 1` courier, or `< [min meaningful wait delta]`). Update the `tabular-nums` label quietly in place so background noise never competes with real spikes.

---

### 3. Subtle change highlighting

- **Routine meaningful changes:** When a hub bar or wait-time point shifts past the deadband, apply a calm transient cue—a soft row tint or subtle point halo fading out over `800–1,200 ms`, with no scale pop or movement on the mark itself.
- **Real spikes / SLA breaches:** Reserve high-contrast warning color strictly for breached thresholds (e.g., wait time `> [SLA threshold]`), always paired with an explicit icon and direct text label so spikes stand out immediately without relying on motion or color alone.

---

### 4. Pause / Resume and live status controls

- **Single quiet status cluster:** Replace the pulsing bars with one header indicator showing state (`Live` / `Paused` / `Reconnecting` / `Stale`) plus a `tabular-nums` timestamp (`Updated 14:22:10` or `Updated 6s ago`).
- **Pause / Resume control:** Provide a prominent, keyboard-accessible **Pause / Resume** button (and optionally auto-pause while a dispatcher hovers/clicks to inspect a spike). While paused, buffer incoming polls, show `Paused · N updates waiting`, and offer a one-click `Jump to live` action.
- **Interruption:** Rapid Pause/Resume or range-toggle clicks must cancel in-flight transitions immediately and retarget from the current visual state without queueing stale jumps.

---

### 5. Reduced-motion behavior & accessibility parity

- **Under `prefers-reduced-motion: reduce`:** Disable sliding windows, bar-length transitions, axis-rescale animations, and highlight fade sweeps. Snap immediately to the accurate new values, updated axis bounds, threshold badges, and revision rings in place on every poll—never leave the plot blank or half-drawn.
- **Non-motion parity:** Keep `tabular-nums`, the `Updated` timestamp, revision tooltips, a concise plain-language status summary, and an accessible underlying data table (or expandable table view) for exact lookup.
- **Screen readers:** Do not trigger `aria-live` on routine `10 s` polls. Use debounced `aria-live="polite"` only for user-triggered `Paused`/`Live` toggles, connection loss, or newly breached SLA alerts.

---

### 6. Compact implementation spec (starting points)

| Event | Target & Key | Motion (`from → to`) | Duration | Easing | Interruption | Reduced motion |
| --- | --- | --- | --- | --- | --- | --- |
| New 10 s poll | Wait-time line (`timestamp`) | Slide window 1 slot left; append right segment | `250–350 ms` | `ease-out` | Cancel & snap to latest | Instant slot swap |
| Hub count > deadband | Hub bar (`hub_id`) | Bar width + `tabular-nums` label; soft row tint (`800–1,200 ms`) | `200–350 ms` | `ease-out` | Retarget from current width | Instant width + static tint |
| Axis expand (`> 90–95%` max) | Axis ticks + marks | Expand to peak + `15–25%` headroom; brief tick highlight (`600–800 ms`) | `250–350 ms` | `ease-out` | Sample live domain | Instant final domain |
| Axis shrink (`< 60%` for `3–5` polls) | Axis ticks + marks | Step down to round tick + headroom | `250–350 ms` | `ease-out` | Cancel if peak rises | Instant final domain |
| Late correction (`-2 min`) | Revised point (`timestamp`) | Update point `y` in place + persistent revision ring + status note | `200–300 ms` | `ease-out` | Retarget to latest value | Instant update + ring |

### Quick QA checks before shipping
- Watch 5 consecutive polls with `1%` noise: verify zero redraws from zero, zero pulsing, and zero axis breathing.
- Inject a simulated 2-minute-late telemetry correction and a real SLA spike: verify the revision ring/tooltip appears cleanly and the spike stands out without bounce.
- Toggle `prefers-reduced-motion: reduce` and rapidly click Pause/Resume: verify instant accurate state updates with no stranded transitions or blank frames.
