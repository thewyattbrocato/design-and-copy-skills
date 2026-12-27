### Summary Decision

| Switch | Recommendation | Why |
| :--- | :--- | :--- |
| **Switch A** (14 stations: linear `0–120` ↔ log `1–1,000`) | **Staged transition** | Strict 1-to-1 object constancy holds for the 14 dots, so vertical motion preserves station identity—but axis ticks, gridlines, and any `< 1 mg/L` values must be staged separately so intermediate states never mislead. |
| **Switch B** (240 scatter points ↔ 4 mean bars) | **Clean cross-fade** (or clean cut) | No 1-to-1 correspondence, different chart types, different x-axes (`pH` → `soil type`), and raw values → aggregated means. Morphing or flying dots into bars creates meaningless intermediate shapes and falsely implies summation rather than averaging. |

---

### Switch A: 14 Monitoring Stations — Linear (`0–120 mg/L`) ↔ Logarithmic (`1–1,000 mg/L`)

**Choice:** **Staged transition (~440 ms total)**

#### Visual Honesty Risks
1. **Zero and `< 1 mg/L` values (Critical):** `log10(0)` is undefined (`-∞`) and values between `0` and `1` fall below the `1 mg/L` floor.
   - *Never* silently clamp `< 1 mg/L` stations to `1 mg/L` (that fabricates higher nitrate readings) and *never* silently drop them (that breaks the 14-station count and hides clean/non-detect sites).
   - *Fix:* Either lower the log floor to cover the minimum positive value (e.g., `0.1–1,000 mg/L`), or render a clearly separated **"Below 1 mg/L / Non-detect"** strip beneath a visible axis break at the bottom of the log chart using distinct hollow markers and an explicit count label.
2. **Misleading intermediate scale:** Mid-tween dot positions do not correspond to either a linear or logarithmic scale. Do not interpolate tick numbers or stretch gridlines continuously; fade the old scale out and the new scale in.
3. **Upper-bound asymmetry (`120` vs. `1,000 mg/L`):** If all readings are `≤ 120 mg/L`, extending the log axis to `1,000 mg/L` leaves the top ~31% of the chart empty, visually compressing high-nitrate stations downward. Label the active scale prominently in the y-axis header and include minor log tick marks so the nonlinear spacing is unmistakable.
4. **No baseline stems on log scale:** Dots encode value by position (valid on a log scale). Do not draw lollipop stems or bars from the baseline, as length encoding is visually dishonest on a logarithmic axis.

#### Exact Transition Plan
1. **Stage 1 — Outgoing axis & grid exit (0–100 ms, `ease-out`):**
   - Fade out the current y-axis ticks, gridlines, and scale badge (`opacity: 1 → 0`).
   - Suppress hover tooltips during motion so readers never see stale coordinates.
   - If switching linear → log and any stations are `< 1 mg/L`, shift those markers to their hollow "below-floor" styling.
2. **Stage 2 — Vertical dot repositioning (60–380 ms, 320 ms duration, `cubic-bezier(0.22, 1, 0.36, 1)`):**
   - Animate each of the 14 station dots strictly along the y-axis (`cy` / `translateY`) to its new mapped position while keeping x-positions locked.
   - Move any `< 1 mg/L` stations cleanly into the dedicated strip below the axis break.
3. **Stage 3 — Incoming axis, grid & scale cue enter (260–440 ms, 180 ms duration, `ease-out`):**
   - Fade in the new y-axis ticks (including minor decade ticks in log mode), gridlines, axis-break rule (if applicable), and updated axis label (`Nitrate (mg/L) · Log scale` vs. `Linear scale`).
- **Interruptibility:** If the reader toggles again mid-animation, cancel the active tween and animate directly from current dot y-positions to the new target scale.

#### Fallback
- **`prefers-reduced-motion: reduce` / low-power / non-animated environments:** **Instant clean cut (0 ms)**—reposition dots immediately with no vertical travel, swap ticks/gridlines and any `< 1 mg/L` band indicator in a single frame, and announce the change via an `aria-live="polite"` region (e.g., *"Y-axis changed to logarithmic scale, 1 to 1,000 mg/L"*).

---

### Switch B: 240-Point Scatter Plot (`pH` vs. `moisture`) ↔ 4-Bar Chart (Mean `moisture` by Soil Type)

**Choice:** **Clean cross-fade (~240 ms total)**

#### Visual Honesty Risks
1. **Sum-vs-mean misconception:** Animating 240 dots flying or merging into 4 bars visually implies *stacking* or *counting* (accumulation), not taking an *arithmetic mean*.
2. **Misleading intermediate shapes:** Morphing circles into rectangles across unrelated x-axes (`pH` → `clay / silt / loam / peat`) creates false visual continuity and implies that `pH` maps onto soil-type positions.
3. **Silently dropped variable (`pH`):** Switching to the bar chart removes `pH` entirely. If the chart title and x-axis don't clearly reset, readers can momentarily misread the categorical axis as a binned `pH` axis.
4. **Y-axis baseline & hidden variance:** Bar charts must start at `0` on the moisture axis for honest length encoding, whereas the scatter plot may be zoomed to the data range. If the y-axis domain changes, do not tween it—cross-fade it with the plot. Also display `n` per soil type (and ideally error bars / IQR) on the bar chart so readers see that 4 means are summarizing uneven or dispersed samples.

#### Exact Transition Plan
1. **Keep the outer frame fixed:** Lock the chart container dimensions and view-switcher control so the layout does not shift.
2. **Phase 1 — Outgoing view fades out (0–120 ms, `ease-in`):**
   - Fade out the entire scatter layer (240 dots, `pH` x-axis, scatter annotations/legend) together (`opacity: 1 → 0`). Do not move dots or morph SVG paths.
   - If the y-axis domain differs between views (e.g., zoomed scatter vs. zero-based bars), fade the y-axis out here too. If both views intentionally share the exact same `0–100%` moisture y-axis, keep the y-axis anchored in place so readers immediately see that `moisture` stayed constant while the x-axis changed.
3. **Phase 2 — Incoming view fades in (100–240 ms, 140 ms duration, `ease-out`):**
   - Update the chart title/subtitle to state the new encoding explicitly (e.g., *"Mean Soil Moisture (%) by Soil Type (n = 240)"* vs. *"Individual Soil Samples: pH vs. Moisture (n = 240)"*).
   - Fade in the 4-bar layer (bars anchored at `0`, soil-type x-axis, `n` counts / uncertainty markers) (`opacity: 0 → 1`).
- **Interruptibility:** Immediately reverse or swap the opacity transition to the newly selected view.

#### Fallback
- **`prefers-reduced-motion: reduce` / low-power / static environments:** **Instant clean cut (0 ms)**—immediately hide the outgoing view and render the incoming view in place with updated title, axes, and an `aria-live="polite"` announcement (e.g., *"Showing bar chart of mean soil moisture by soil type across 240 samples"*).
