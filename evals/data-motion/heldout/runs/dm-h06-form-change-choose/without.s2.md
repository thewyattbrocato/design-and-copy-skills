### Summary Decision

| View Switch | Transition Choice | Why |
| :--- | :--- | :--- |
| **Switch A** (14 stations: Linear ↔ Log₁₀) | **Staged transition** (~550 ms) | Same 14 entities stay on screen (1-to-1 object constancy), so vertical motion helps readers track which stations compress or spread apart—but axes and marks must be staged so dots are never read against mismatched gridlines. |
| **Switch B** (240-point scatter ↔ 4-bar means) | **Clean cross-fade** (~220 ms) | No 1-to-1 correspondence, both axes change, and individual observations become aggregated means. Morphing or collapsing dots into bars creates false continuity and misleading intermediate shapes. |

---

### Switch A: 14 Monitoring Stations — Linear (0–120 mg/L) ↔ Logarithmic (1–1,000 mg/L)

**Choice:** **Staged transition**

#### Visual Honesty Risks
1. **Zero and sub-1 mg/L values (`0 ≤ x < 1 mg/L`):** `log₁₀(0)` is undefined, and any value between `0` and `1` falls below the `1 mg/L` floor.
   - *Never* clamp `0` or `< 1 mg/L` stations onto the `1 mg/L` tick (falsifies clean/non-detect readings) or silently hide them (breaks object constancy and distorts the station count).
   - *Fix:* Add a visually separated **`< 1 mg/L` (or `Non-detect / 0`) break band** below an explicit axis break beneath `1 mg/L`, rendering those stations as hollow/outlined dots with a count note (e.g., *"2 stations < 1 mg/L shown below axis break"*).
2. **Mismatched gridlines mid-flight:** Interpolating pixel `y` between linear and log puts dots at intermediate positions that are neither linear nor logarithmic. If the old gridlines stay up during motion—or new gridlines appear too early—readers momentarily see false values.
3. **Top-of-scale asymmetry (`120` vs. `1,000 mg/L`):** If all stations are `≤ 120 mg/L`, extending the log axis to `1,000 mg/L` leaves the top decade empty and pushes all dots downward; conversely, if any station exceeds `120 mg/L`, the linear view clips it. Ensure the active scale is clearly badged (`Linear` / `Log₁₀`) and any clipped values in linear mode are flagged rather than dropped.
4. **No zero-anchored stems:** Because dots encode value by position (not length), a log axis is honest—avoid adding vertical drop-lines/lollipops from the baseline in log mode.

#### Exact Transition Plan (~550 ms total)
- **0 ms (Immediate):** Toggle control updates; y-axis label/badge switches (`Linear` ↔ `Log₁₀`); any open tooltip dismisses immediately so it isn't orphaned at stale coordinates.
- **Stage 1 — Outgoing axis clears (`0–120 ms`, ease-out):** Fade out the old y-axis ticks, tick labels, and horizontal gridlines (`opacity: 1 → 0`). Keep the 14 dots and x-axis stationary and fully opaque. If switching to log and any station is `< 1 mg/L`, fade in the bottom `< 1 mg/L` axis-break band at `80–140 ms` so its destination is visible before dots move.
- **Stage 2 — Vertical re-projection (`100–450 ms`, 350 ms duration, `cubic-bezier(0.22, 1, 0.36, 1)`):** Tween only each dot's `y` coordinate (and any direct label attached to it) vertically from linear `y` to log `y`; keep `x` locked. Stations `< 1 mg/L` move into the break band and switch from filled to hollow markers (reversing cleanly when toggling back to linear).
- **Stage 3 — Incoming axis settles (`380–550 ms`, 170 ms duration, ease-out):** Fade in the new y-axis ticks (`1, 10, 100, 1,000` plus subtle minor log ticks) and gridlines (`opacity: 0 → 1`) as dots land, then re-enable hover/focus hit targets.

#### Fallbacks
- **`prefers-reduced-motion: reduce`:** Skip Stage 2's vertical slide. Perform an instant swap (0 ms) of dots and y-axis, paired with a brief, non-motion visual confirmation on the `Linear / Log₁₀` scale badge so the scale change is unmistakable.
- **Rapid toggling:** Cancel in-flight tweens immediately and either re-target from current positions or snap directly to the requested state so ticks and dots cannot desynchronize.
- **If an axis break doesn't fit the layout:** Lower the log floor to the next decade below the smallest positive reading (e.g., `0.1 mg/L`) and still list exact `0` / non-detect stations in a dedicated footer callout rather than clamping them.

---

### Switch B: 240-Point Scatter Plot (pH vs. Moisture) ↔ 4-Bar Chart (Mean Moisture by Soil Type)

**Choice:** **Clean cross-fade** (pure opacity, no geometric morph)

#### Visual Honesty Risks
1. **Fake continuity & misleading intermediate shapes:** 240 individual observations do not map 1-to-1 to 4 category bars, and both axes change (`pH` continuous → `soil type` categorical; individual sample moisture → aggregated mean). Morphing circles into rectangles or flying dots into bars creates meaningless mid-flight shapes.
2. **"Pile of dots" misreading (count vs. mean):** Animating dots collapsing into bars makes viewers intuitively read bar height as a *sum or sample count* (more dots = taller bar) rather than a *mean*.
3. **Baseline mismatch:** The scatter plot's moisture y-axis may be zoomed to the data range, whereas the 4-bar chart **must** start its y-axis at `0` because bars encode magnitude by length from zero. Reusing or morphing the y-axis across views risks leaving a truncated bar baseline.
4. **Hidden spread and sample size:** Moving from 240 points to 4 means conceals variance, outliers, and unequal group sizes. Display `n` directly on each bar label (e.g., `Clay (n = 58)`) and consider adding error bars (±1 SD or 95% CI) on the bar view.

#### Exact Transition Plan (~220 ms total)
- **0 ms (Immediate):** View switcher updates active state; chart title, subtitle, and legend update to reflect the new unit of observation (*"240 soil samples"* ↔ *"Mean moisture by soil type"*); dismiss open tooltips/selections.
- **Stage 1 — Outgoing chart fade-out (`0–100 ms`, ease-in):** Fade out the entire outgoing plot layer—all marks, axes, gridlines, and axis labels—together (`opacity: 1 → 0`). Keep the outer chart card/frame and view switcher stationary so the layout does not shift.
- **Stage 2 — Incoming chart fade-in (`100–220 ms`, ease-out):** Swap in the complete incoming chart (with its own axes, zero-based y-axis for the bar chart, gridlines, and marks) and fade it in (`opacity: 0 → 1`). Use pure opacity with **no positional translate** so y-values never appear shifted.
- **Static semantic continuity (instead of motion):** If the 240 scatter dots are colored by soil type (`clay`, `silt`, `loam`, `peat`), keep those exact same 4 colors on the 4 bars so readers immediately connect the two views without deceptive animation.

#### Fallbacks
- **`prefers-reduced-motion: reduce`:** Replace the 220 ms cross-fade with an **instant clean cut (0 ms)**—swap the chart immediately with no opacity transition.
- **Assistive tech:** Announce the view change via an `aria-live="polite"` status message (e.g., *"Switched to bar chart: mean soil moisture across 4 soil types, 240 samples"*) and swap the underlying accessible summary/table.
- **Low-end / canvas performance:** If fading 240+ DOM/SVG nodes drops frames, fade the parent plot container as a single layer or drop straight to a 0 ms clean cut.
