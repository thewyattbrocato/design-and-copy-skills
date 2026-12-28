*Assumptions: Interactive web report; all durations below are starting points.*

---

## Switch A: Linear (0–120 mg/L) ↔ Logarithmic (1–1,000 mg/L) — 14 Nitrate Stations

### Decision
**Smooth animated transition** (with a brief axis/tick lead). This is a **substrate (scale) change** with true 1:1 object constancy: the exact same 14 station dots stay on screen, and dot marks (unlike bars) remain honest on a logarithmic axis.

### Visual Honesty Risks
- **Zero, negative, and sub-1 mg/L readings:** The linear axis starts at `0 mg/L`, while the log axis starts at `1 mg/L`. Values at `0` (or below detection) cannot exist on a log scale, and values in `(0, 1) mg/L` fall below `1`. **Never** silently drop them or clamp them to `1 mg/L`.
- **Scale change masquerading as data movement:** If dots move before or without a clear axis/grid update, steady concentrations look like sudden spikes or drops.
- **Overshoot / bounce easing:** Any elastic or spring overshoot briefly plots nitrate levels that never occurred.
- **Range mismatch:** Check that no station exceeds `120 mg/L` (which would be clipped on the linear scale) and that `1,000 mg/L` is the next clean power of 10 rather than an arbitrary empty band.
- **Digit jitter and tick clutter:** Proportional numerals jitter horizontally during tick swaps, and linear ticks (`0, 20, 40…`) cannot stay on a log grid.

### Exact Transition Plan (Starting Points)
- **Key binding:** Bind each dot and its direct label/tooltip by stable `station_id` (never array index). Keep station color and label attached throughout.
- **Beat 1 — Axis & scale cue (`0–100 ms` lead, or synchronized with clean tick swap):**
  - Switch the y-axis badge/title immediately to explicitly state `Log scale (mg/L)` vs. `Linear scale (mg/L)`.
  - Cross-fade gridlines and ticks (`200–300 ms`, `ease-out`) to clean round powers (`1, 10, 100, 1,000`—or include `0.1` if valid readings exist in `(0, 1)`). Format all ticks and readouts with `font-variant-numeric: tabular-nums` at source precision.
- **Beat 2 — Dot repositioning (`300–550 ms`, `ease-in-out`, zero bounce/overshoot, no stagger):**
  - Interpolate each keyed dot vertically to its new scale-mapped y-position (x-position unchanged) so all 14 stations move in one honest instant.
- **Non-positive / below-detection handling:**
  - Route any `0` or below-detection stations to a visually separated, explicitly labeled bottom gutter (`0 / below detection`) with a distinct marker style when log mode is active.
- **Interruption & rapid toggling:**
  - Keep the toggle clickable mid-flight. On a re-click, cancel the active tween, sample each dot's current visual y-position, and retarget directly to the newest scale (shortening duration to `~200 ms` if toggled twice within `~300 ms`).
- **Accessible status:** Announce the settled view once via a polite, debounced `aria-live` region (e.g., `"Nitrate chart switched to logarithmic scale, 1 to 1,000 mg/L, 14 stations"`).

### Fallbacks
- **`prefers-reduced-motion: reduce`:** Snap immediately (`0 ms`) to the final log or linear state—updated axis title, round-power ticks, bottom gutter (if applicable), and final dot positions—with zero interpolation or blank frames.
- **Data-driven fallback (log invalid):** If most stations are `0` or below detection, disable or refuse the log toggle with an inline note explaining why a logarithmic scale does not apply.
- **Non-motion / print parity:** Keep a concise text summary and the underlying 14-station data table accessible alongside the chart.

---

## Switch B: 240-Point Scatter (pH vs. Moisture) ↔ 4-Bar Chart (Mean Moisture by Soil Type)

### Decision
**Short cross-fade (`150–250 ms`) or clean instant cut.** This is a **data schema / aggregation and visualization-form change** with **no 1:1 entity correspondence**. Direct morphing between 240 individual observations and 4 category averages is invalid.

### Visual Honesty Risks
- **False object constancy & misleading intermediate shapes:** Morphing circles into bars implies individual samples literally turn into group means and produces meaningless mid-transition geometry.
- **Missing zero baseline on bars:** The scatter plot's moisture y-axis may be zoomed to the observed data range (e.g., `20%–80%`), whereas the 4-bar chart encodes magnitude by length and **must** reset its y-axis baseline to `0%`.
- **Silent axis/variable swap:** The x-axis changes from continuous `pH` to 4 discrete soil categories (`clay`, `silt`, `loam`, `peat`), and the y-axis changes from individual moisture to mean moisture. Leaving old ticks or titles on screen while new marks appear causes misreading.
- **Masked sample size and spread:** Collapsing 240 points into 4 means hides uneven group counts and variance; label each bar with its sample count (`n`) and exact mean (using `tabular-nums`), and keep spread/raw data accessible.

### Exact Transition Plan (Starting Points)
- **Key binding:** Treat the two views as distinct datasets (`sample_id` for the 240 scatter points; `soil_type` for the 4 summary bars). Do **not** share keys or reuse DOM/SVG nodes across views.
- **Single-beat cross-fade (`150–250 ms`, `ease-out`, zero bounce):**
  - Fade out the 240 scatter dots, `pH` x-axis, and scatter moisture axis while fading in the 4 category bars, soil-type x-axis, and **zero-based** mean-moisture y-axis (`0` to max).
  - Swap chart subtitle, axis titles, units, and direct bar value/`n` labels cleanly at the same beat (no mid-flight number interpolation).
  - *Optional guided-explainer variant (only if teaching how the means are constructed matters more than fast toggling):* (1) tint and group the 240 dots by `soil_type` into 4 category columns (`300–400 ms`, `ease-in-out`), then (2) cross-fade the dots out while fading in the 4 bars on a zero-based axis (`200–300 ms`, `ease-out`). Still never morph dots into bars.
- **Interruption & rapid toggling:**
  - Keep the view toggle active throughout. On a rapid re-click, cancel the current fade/stage and cross-fade directly to the selected view (`~150 ms`).
- **Accessible status:** Announce the settled view once via a polite, debounced `aria-live` region (e.g., `"Showing mean moisture by soil type: clay, silt, loam, peat, axis 0 to [max]%"`).

### Fallbacks
- **`prefers-reduced-motion: reduce`:** Clean instant cut (`0 ms`) directly to the target view with all axes, zero baseline (on bars), labels, and `n` counts fully rendered—no fade, morph, or blank intermediate frame.
- **Non-motion / print parity:** Provide a companion summary table (soil type, `n`, mean moisture, and spread) alongside the chart, or show both views side by side in static/PDF exports.
