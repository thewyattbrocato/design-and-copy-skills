Here is a focused polish plan for the **Parcelbay Dispatch** wallboard, designed to eliminate visual fatigue while making real operational spikes immediately legible.

---

### 1. Fix the Four Root Issues

#### A. Wait-Time Line: Incremental Append Instead of Full Redraw
* **Problem:** Clearing and redrawing from `0` left-to-right every 10s creates constant flicker and erases visual memory of the prior state.
* **Fix:**
  * Maintain a persistent data array keyed by **timestamp**; never unmount/clear the chart path on poll.
  * On each poll, append the new trailing point and shift the rolling time window left by one interval.
  * **Motion:** Smoothly pan the new segment in over `250–300ms` using `cubic-bezier(0.2, 0, 0, 1)` (monotonic ease-out, zero overshoot). Keep existing points anchored to their true coordinates.

#### B. Hub Bars: Remove Ambient Opacity Pulsing
* **Problem:** Continuous 70%–100% opacity pulsing across 6 bars causes eye strain and trains dispatchers to tune out motion.
* **Fix:**
  * Delete the continuous pulse animation entirely. Render bars at solid **100% opacity** when steady.
  * Animate a bar’s width **only when its value actually changes** (`250ms ease-out`).
  * Move the "live" signal out of the data visualization and into a single, calm header status indicator (see Section 4).

#### C. Y-Axis: Stepped Ceilings with Hysteresis (No Bounce)
* **Problem:** Auto-fitting to a 1% max change makes every bar/line jitter every 10s, hides spikes by stretching the scale to match them, and bounce easing briefly displays false values.
* **Fix:**
  * **Fixed `0` baseline** for active couriers (and wait time, paired with a visible SLA target line) so magnitude and spikes are always honest.
  * **Stepped ceilings with headroom:** Round the axis max up to clean increments (e.g., multiples of `25` or `50` couriers; `5` or `10` min for wait time) with **15–20% headroom**.
  * **Asymmetric hysteresis:**
    * *Scale up immediately* only when a value breaches the current ceiling (or enters the top 5% buffer).
    * *Scale down slowly*—only after the max stays below **65–70%** of the current ceiling for **3–5 consecutive polls** (30–50s).
  * **Motion:** Replace spring/bounce easing with a strictly monotonic `250ms ease-out` (`cubic-bezier(0.22, 1, 0.36, 1)`). When a step change occurs, briefly fade-highlight the new top axis tick (`1.5s`) so dispatchers register the scale shift.

#### D. Late Telemetry: Explicit Revision Markers & Audit Context
* **Problem:** Silently rewriting a point from 2 minutes ago erodes trust and makes trends look erratic.
* **Fix:**
  * Diff incoming payloads by timestamp against cached points. Flag any historical point whose value shifts beyond a noise threshold (e.g., `≥ 0.5 min` or `≥ 3%`).
  * **Visual cue:** Animate only the revised point’s vertical move (`250ms ease-out`). Mark it with a **hollow dot / subtle ring** and, for `10–15s`, show a faint ghosted marker or thin vertical delta stem from its previous value.
  * **Explanation:**
    * Hover/click tooltip displays: `14:12 · Revised from 8.2m → 11.4m (+3.2m, late telemetry)`.
    * Chart footer/subtitle shows a quiet, auto-clearing note for 1–2 poll cycles: `1 reading revised (14:12)`.
  * *(Optional)* If the last 1–2 minutes frequently receive late telemetry, render the newest unfinalized tail as a **dashed segment** labeled `Provisional` until settled.

---

### 2. Update Cadence & Batching

* **Atomic frame updates:** Apply all changes from a 10s poll in a single render pass (`requestAnimationFrame`). Never stagger bar-by-bar animations.
* **Change deadband:** Suppress transitions and highlights for unchanged bars or sub-threshold noise (e.g., `< 0.1 min` wait-time delta).
* **Configurable poll rate:** Default to `10s`, with an optional `30s` / `60s` wallboard mode for calmer room viewing.
* **Graceful degradation on lag/failure:** Never clear charts on a failed poll. Keep the last known dataset visible, switch the status badge to amber (`Delayed · Last updated 42s ago`), and back off retries.
* **Background tabs:** If `document.visibilityState === 'hidden'`, skip animations and snap straight to the latest state when the tab regains focus—never replay queued frames.

---

### 3. Subtle Change Highlighting (Surface Real Spikes)

Separate **routine movement** from **actionable anomalies**:

| Event Type | Visual Treatment |
| :--- | :--- |
| **Unchanged** | Completely static. Zero motion, zero highlight. |
| **Routine delta** (normal range) | Smooth width/point update (`250ms ease-out`). Show a compact tabular-nums delta pill next to changed hub labels (e.g., `+3`, `-2`) that fades gently after `4–5s`. |
| **Real spike / SLA breach** | High-contrast **static** semantic state—no strobing. Draw a persistent dashed SLA line on the wait-time chart; highlight breached segments/bars in amber/red with a bold delta badge (`▲ +4.2m`). At most a single calm attention ring on entry (`1` cycle, `600ms`), then hold steady until resolved. |

---

### 4. Pause & Live Status Controls

Add a compact, high-legibility status bar in the wallboard header:

* **Live state:** Steady green dot (no pulsing) + `Live · Updated 4s ago` (update the relative timer independently without re-rendering charts).
* **Manual Pause/Resume:** One-click toggle (plus `Space` or `P` shortcut). When paused:
  * Badge switches to `Paused at 14:18:20 · 3 updates queued`.
  * Incoming polls buffer in memory without touching the DOM.
  * Clicking `Resume` snaps/transitions directly to the latest state in one atomic update (no catch-up replay).
* **Auto-pause on inspection:** Automatically pause chart shifting while a dispatcher hovers or clicks a data point/tooltip (`Paused while inspecting`), resuming cleanly on dismiss so tooltips never jump away from the cursor.

---

### 5. Reduced-Motion Behavior

Support both OS-level `@media (prefers-reduced-motion: reduce)` **and** an explicit in-app **"Static / Wallboard Calm Mode"** toggle (since shared wallboard TVs rarely have OS accessibility flags enabled):

* **Zero spatial transitions:** Set line panning, bar width transitions, and axis rescale durations to `0ms` (instant snap on each 10s tick).
* **No pulses, rings, or springs** anywhere.
* **Preserve spike & change visibility via static cues:** Keep the SLA reference line, semantic spike colors, tabular delta badges (`+3`, `▲ +4.2m`), revised-point hollow markers + tooltips, and a brief non-animated background tint (`2–3s` instant on/off or `≤150ms` opacity cross-fade) on changed rows.

---

### Quick Implementation Spec

| Issue | Current Behavior | Target Behavior | Reduced-Motion Fallback |
| :--- | :--- | :--- | :--- |
| **Wait-time line** | Clears & redraws from `0` | Diff by timestamp; append + pan (`250ms ease-out`) | Instant snap (`0ms`) |
| **Hub bars** | Infinite `70–100%` opacity pulse | Static `100%` opacity; width transition only on change (`250ms`) | Instant width snap (`0ms`) + delta pill |
| **Y-axis scaling** | Auto-fit + bounce on `1%` change | `0`-anchored stepped ceilings, 15–20% headroom, 3–5 poll hysteresis, `250ms ease-out` | Instant tick/scale snap (`0ms`) + brief tick highlight |
| **Late telemetry** | Silent jump | Hollow revised marker + 10–15s ghost delta + tooltip + footer note | Same static marker, tooltip, and footer note (`0ms` jump) |
