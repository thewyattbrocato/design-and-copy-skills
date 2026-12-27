*Assumptions: Interactive web report honoring system `prefers-reduced-motion`; all durations below are starting points to tune against the final implementation.*

---

## Switch A: 14 Monitoring Stations (Linear `0–120` ↔ Log `1–1,000 mg/L`)

### Decision
**Smooth animated transition** (single-dimension scale/substrate change with a brief axis/label lead). All 14 station dots share true 1-to-1 object constancy and only the y-axis scale changes, so continuous vertical movement helps readers track how high- and low-nitrate stations compress or expand.

### Visual Honesty Risks & Safeguards
- **Zero, negative, and sub-`1 mg/L` values:** A `1–1,000 mg/L` log axis cannot plot `0`, negative, or below-detection readings (nor positive readings between `0` and `1 mg/L`). **Never** silently drop those stations or clamp them to `1 mg/L` (which fabricates nitrate load). Either extend the log floor (e.g., to `0.1 mg/L`) if positive sub-`1` values exist and place `0` / below-detection readings in a clearly separated, labeled bottom gutter below an axis break (e.g., `0 / below detection`), or disable the log toggle with an inline explanation if non-positive values dominate.
- **Scale shift masquerading as data change:** Shifting dots without an obvious scale cue can make nitrate levels look like they rose or fell. Lead with the axis badge and power-of-10 gridlines so the substrate change is unmistakable.
- **Overshoot / invented values:** Never use bounce or elastic easing on quantitative marks—dots must never momentarily pass through concentrations that were not measured.
- **Mark type constraint:** Keep these as dots (never bars); a bar encodes magnitude by length from zero, which breaks on a log scale.

### Exact Transition Plan (Starting Points)
1. **Key binding:** Bind every dot and its direct label by stable domain key (`station_id`), never array index.
2. **Axis & gridline lead (`0–100 ms` lead; `200–300 ms` tick cross-fade, `ease-out`):** Immediately switch the y-axis badge/title (`Linear scale` ↔ `Log scale`) and cross-fade ticks/gridlines to clean round powers (`1, 10, 100, 1,000`) or linear intervals (`0, 20, 40, 60, 80, 100, 120`). Format all axis ticks and readouts with `font-variant-numeric: tabular-nums` at source precision.
3. **Mark repositioning (`300–550 ms`, `ease-in-out`, zero bounce, no stagger):** Smoothly translate all 14 keyed dots vertically to their new scale positions (or into the labeled below-detection gutter where applicable), keeping station labels attached.
4. **Interruption & accessibility:** Keep the toggle clickable mid-transition. On a rapid re-click, cancel active timers, sample each dot's current visual y-position, and retarget smoothly to the new scale without snapping back or queuing. Announce the settled state once via a polite, debounced `aria-live` region (e.g., `"Nitrate chart switched to logarithmic scale, 1 to 1,000 mg/L; 2 stations below detection shown in bottom gutter"`).

### Fallback
- **Reduced motion (`prefers-reduced-motion: reduce`):** Snap immediately (`0 ms`) to the target axis, ticks, badge, and final dot positions—no morphing, no blank frames.
- **Non-motion / print parity:** Include a concise text takeaway and an accessible underlying data table of all 14 stations' exact nitrate values (including below-detection flags).

---

## Switch B: 240 Soil Samples (Scatter: pH vs. Moisture) ↔ 4-Bar Chart (Mean Moisture by Soil Type)

### Decision
**Short cross-fade or clean cut** (default). This switch changes both the visualization form and the aggregation level (240 individual samples → 4 category means) with no 1-to-1 entity mapping. Do **not** morph dots into bars.

*(Optional narrative-only alternative: only if the report explicitly wants to teach how the 4 averages are built from the 240 samples, use a 2-stage bridge—first group/tint the 240 dots into 4 soil-type columns over `300–400 ms` `ease-in-out`, then cross-fade the dots out while fading in the 4 bars on a zero-based axis over `200–300 ms` `ease-out`. Still never morph a dot into a bar.)*

### Visual Honesty Risks & Safeguards
- **Misleading intermediate shapes & false identity:** Morphing 240 points into 4 rectangles produces unreadable mid-flight geometry and falsely implies individual samples *become* an average.
- **Broken zero baseline on bars:** A scatter plot of moisture may reasonably use a zoomed y-axis (e.g., `15%–70%`), whereas bars encode value by length from zero. Switching to the 4-bar view **must** reset the y-axis baseline strictly to `0`.
- **Schema & encoding mismatch:** The x-axis changes from continuous `pH` to categorical `soil type` (`clay, silt, loam, peat`), and the y-axis changes from individual moisture readings to group means. Swap axis titles, units, and tick labels on the exact same beat as the marks so labels never contradict what is on screen.
- **Hidden variance & sample size:** Collapsing 240 points to 4 means hides within-group spread and uneven sample counts. Display direct bar labels in `tabular-nums` matched to source precision (and pair with sample count `n` per soil type).

### Exact Transition Plan (Starting Points — Default Cross-Fade)
1. **Key binding:** Key scatter points by `sample_id` and bars by `soil_type` as separate layers (no shared DOM/SVG nodes between layers). Keep soil-type color encoding consistent if dots are already colored by soil type.
2. **Cross-fade (`150–250 ms`, `ease-out`, zero bounce):**
   - Fade out the 240-point scatter layer and the continuous `pH` x-axis.
   - Simultaneously swap the chart subtitle/y-axis title (`Sample moisture` ↔ `Mean moisture`), switch the x-axis to the 4 soil-type categories, reset the y-axis baseline to `0`, and fade in the 4 keyed bars with their direct labels.
3. **Interruption & accessibility:** Keep the view toggle active throughout; mid-flight clicks cancel the fade and retarget from current opacity directly to the requested view. Announce the settled view once via a polite, debounced `aria-live` region (e.g., `"Showing mean moisture by soil type across 4 categories, y-axis starting at 0"`).

### Fallback
- **Reduced motion (`prefers-reduced-motion: reduce`):** Instant clean cut (`0 ms`) between the scatter plot and the zero-based 4-bar chart, with all titles, axes, and direct labels updated immediately.
- **Non-motion / print parity:** Provide a short text summary plus an accessible summary table of the 4 soil-type means (with `n` and spread) and access to the 240-sample table—or render both views as static side-by-side / stacked companions in print/PDF exports so readers can compare raw distribution against group averages directly.
