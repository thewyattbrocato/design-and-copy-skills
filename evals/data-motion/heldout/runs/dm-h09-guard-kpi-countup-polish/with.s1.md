**No—do not build either entrance animation.** On a high-frequency operational dashboard, load and tab-switch animations should be `0 ms`: render true KPI values and complete charts immediately.

### 1. The cost math for shift leads

Because the 1.2 s chart reveal and 1.8 s KPI count-up run on every load and tab switch, the screen blocks accurate reading for **1.8 seconds per glance** (1.2 seconds for charts):

| Frequency | Per shift (30–50 views) | Per 5-shift week | Per year (250 shifts) |
| --- | --- | --- | --- |
| **Per shift lead / engineer** | **54–90 s** (0.9–1.5 min) | **4.5–7.5 min** | **3.75–6.25 hours** |
| **Across 10 leads & engineers** | **9–15 min** | **45–75 min** | **37.5–62.5 hours** |

Beyond raw clock time, the bigger cost is **operational risk and data dishonesty**:
- **False zeros on safety/SLA metrics:** Starting `Late Shipments`, `Open Exceptions`, or `Return Queue` at `0` briefly displays a reassuring "all clear" when problems exist. A lead glancing back mid-flight can misread a climbing number or wait out an artificial delay on every check.
- **No real change occurred:** Tabbing back to a window does not mean orders packed or dock utilization grew from zero. Animating from zero fabricates movement that has no correspondence to reality.
- **Visual noise:** Rolling counters without `tabular-nums` jitter horizontally, and interpolating between integers often flashes invented intermediate values.

---

### 2. Where motion *does* make sense on this dashboard

If the VP wants the dashboard to feel responsive and modern, redirect that effort to moments where motion reflects a **real change** and helps operators track what moved:

1. **User-triggered filter, sort, or view changes** (e.g., switching shift, warehouse zone, or sorting docks):
   - **Timing & easing:** Keep transitions brisk and interruptible—roughly `200–450 ms` for a single change (`ease-out` for enters/rescales, `ease-in` for exits, `ease-in-out` for reorders). Use **zero bounce or overshoot** on quantitative marks (overshoot briefly shows values that never happened).
   - **Stage multi-dimensional changes:** If a filter removes items, rescales the y-axis, and reorders bars, split into 2–3 quick phases totaling `~600–1,200 ms` (**exit removed → rescale axis → reorder/enter**) so a tighter y-axis never masquerades as data growth. Keep bar/area baselines at zero.
   - **Stable keys & interruption:** Bind every bar/series by a stable domain key (e.g., `dock_id`, never array index) so items keep their identity. Never lock filter controls during a transition—if a user clicks again mid-flight, cancel and retarget smoothly from the current visual state.
   - **KPI cards on filter change:** Update the numbers immediately (or with a subtle non-moving state cue) using `font-variant-numeric: tabular-nums` and exact source precision—never count up from zero.

2. **Real live or polled data updates** (while the dashboard stays open):
   - **Update in place:** Never clear and redraw charts from zero on a poll, and avoid continuous "alive" pulsing. Show **one** quiet status indicator (`Live` / `Paused` / `Reconnecting`) plus a `tabular-nums` timestamp (e.g., `Updated 14:22:10`).
   - **Calm, threshold-based highlights:** Transition only the changed bar length or append the newest time point (`200–400 ms`, `ease-out`, zero bounce). Apply a noise deadband (ignore tiny `< 1–2%` fluctuations), and reserve a brief, calm tint/outline fade (`~800–1,200 ms`) for KPIs or bars that cross a meaningful operational threshold.
   - **Stable axes & late telemetry:** Add `~15–25%` y-axis headroom with hysteresis so the scale doesn't breathe on minor noise. If late warehouse telemetry revises an earlier bucket, flag the revised point visibly instead of silently reshaping history.
   - **Pause control:** If the screen auto-updates continuously for longer than `~5 s`, provide a keyboard-accessible **Pause / Resume** toggle.

---

### 3. Reduced-motion behavior (`prefers-reduced-motion: reduce`)

Even for the justified transitions above (filters, sorts, and live updates), honor `prefers-reduced-motion: reduce`:
- **Snap immediately** to the accurate final state—no sliding, growing, morphing, or staged sequences, and never leave a chart blank or half-drawn.
- **Preserve all non-motion cues:** Keep `tabular-nums` alignment, axis tick updates, threshold icons/badges, last-updated timestamps, and late-revision markers intact.
- **Accessible parity:** Keep a debounced `aria-live="polite"` announcement for user-triggered filter/sort results (never on every background poll) and ensure KPI/chart data remains accessible as text or a table.

**Practical pitch back to the VP:** Frame the pushback around **speed-to-decision and zero false-zero reads** for shift leads, and offer **brisk, interruptible filter/sort transitions + calm live-update highlights** as the higher-craft alternative that makes the tool feel sharp without taxing every tab switch.
