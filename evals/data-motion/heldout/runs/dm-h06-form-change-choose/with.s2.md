*Assumptions: interactive web report for general and technical readers, honoring `prefers-reduced-motion: reduce`; all durations below are starting points.*

---

### Switch A: 14 Monitoring Stations — Linear (`0–120 mg/L`) ↔ Log (`1–1,000 mg/L`)

**Decision:** **Smooth animated transition** (with a brief, visible axis/label lead).
All 14 dots share strict 1-to-1 entity constancy and only one dimension (the y-axis scale) changes, so continuous vertical movement helps readers track how individual stations compress or separate under the log transform.

#### Visual Honesty Risks
- **Zero, below-detection, or `< 1 mg/L` readings on a log scale:** `log₁₀(0)` is undefined, and readings between `0` and `1 mg/L` fall below the stated `1–1,000` domain. Never silently drop these stations, clamp them to `1`, or add an unlabeled `+1` offset. Route `0` / below-detection stations to a clearly separated, labeled bottom gutter (`0 / Below detection`) with a distinct hollow marker (and lower the log floor to `0.1` if positive sub-`1` readings exist). If non-positive values dominate, disable the log toggle with an inline explanation.
- **Scale change disguised as data change:** If dots jump vertically without an unmistakable axis cue, low-nitrate stations appear to spike. Lead with an explicit scale badge (`Log₁₀ scale`) and round-power ticks (`1, 10, 100, 1,000`).
- **Marks and easing:** Keep marks as **dots** (never switch to bars on a log axis, because bar length from zero breaks). Use zero bounce/overshoot so no dot briefly displays a concentration that never occurred.

#### Transition Plan (Starting Points)
Bind every dot and its attached direct label/color by stable domain key (`station_id`), never array index.

| Phase | Target & Key | Change (`from → to`) | Duration | Easing | Notes |
| --- | --- | --- | --- | --- | --- |
| **1. Axis & scale cue** (`0 ms` start) | Y-axis ticks, gridlines, scale badge | Swap badge (`Linear` ↔ `Log₁₀ scale`); cross-fade ticks (`0–120` ↔ `1, 10, 100, 1,000`) | `250 ms` (`100 ms` lead) | `ease-out` | Format ticks and tooltips with `font-variant-numeric: tabular-nums`; do not interpolate numeric text through invented decimals |
| **2. Dot reposition** (`100 ms` start) | 14 station dots (`station_id`) | `translateY` to new scale position (plus gutter entry/exit for `≤ 0` / non-detects) | `400 ms` (total `500 ms`) | `ease-in-out` | Zero bounce/overshoot; no stagger; keep x-position, color, and direct labels attached |

- **Interruption:** Keep the toggle clickable mid-flight. On rapid re-click, cancel pending timers, sample each dot's current visual `y` and current tick state, and retarget smoothly to the opposite scale (shortening duration to `~200 ms` if re-toggled within `~300 ms`).
- **Accessible status:** Announce the settled state once via a debounced `aria-live="polite"` region (e.g., `"Nitrate y-axis switched to logarithmic scale, 1 to 1,000 mg/L; 14 stations shown"` plus any gutter count).

#### Fallbacks
- **Reduced motion (`prefers-reduced-motion: reduce`):** Snap immediately (`0 ms`) to the final linear or log dot positions, updated ticks, scale badge, and gutter placement—no sliding or tick morphing.
- **Non-motion / edge-case parity:** Include a concise plain-language takeaway and an accessible data table of all 14 stations with exact `mg/L` values and detection flags. If non-positive readings dominate, fall back to linear-only with an inline note.

---

### Switch B: 240-Point Scatter (pH vs. Moisture) → 4-Bar Chart (Mean Moisture by Soil Type)

**Decision:** **Short cross-fade** (`~250–280 ms` total) or **clean cut**—never a smooth shape morph.
This is both a **data aggregation change** (240 individual samples → 4 category means) and a **coordinate/form change** (continuous `pH` x-axis → categorical `soil type` x-axis). There is no 1-to-1 entity mapping between dots and bars.

*(Note: Only if this is a guided explainer where teaching how the means are computed is the goal, you may use a 2-stage narrative option: (1) tint and gather dots horizontally into the 4 soil-type columns over `300–400 ms`, then (2) cross-fade dots out and bars in over `200–250 ms`—still never morphing dots into bars. For an interactive report toggle, default to the direct cross-fade below.)*

#### Visual Honesty Risks
- **False identity and meaningless intermediate shapes:** Morphing 240 dots into 4 rectangles implies individual soil samples physically become group averages and creates unreadable mid-flight geometry.
- **Truncated bar baseline:** A scatter plot of moisture may legitimately use a zoomed y-axis (e.g., `15%–65%`), but bars encode value by length from zero. Carrying a zoomed y-axis into the bar view exaggerates differences among clay, silt, loam, and peat—always reset the bar y-axis to **`0`**.
- **Axis/unit mismatch:** The x-axis shifts from quantitative `pH` to categorical soil types, and the y-encoding shifts from individual sample moisture to **mean** moisture. Leaving old ticks or titles on screen even briefly misleads readers.
- **Hidden variance and sample size:** Collapsing 240 points into 4 means hides spread and unequal group sizes—label each bar with its mean (`tabular-nums`, matching source precision) and sample count (`n = ...`).

#### Transition Plan (Starting Points)
Use separate keyed layers—scatter dots keyed by `sample_id`, summary bars keyed by `soil_type` (`clay`, `silt`, `loam`, `peat`). Never reuse scatter nodes for bars.

| Phase | Target & Key | Change (`from → to`) | Duration | Easing | Notes |
| --- | --- | --- | --- | --- | --- |
| **1. Fade out outgoing view** (`0 ms` start) | Scatter dots (`sample_id`) + `pH` x-axis | `opacity: 1 → 0`; update chart subtitle to reflect summary vs. raw view | `120 ms` | `ease-in` | Clear old `pH` ticks before categorical labels appear |
| **2. Swap axes & fade in incoming view** (`120 ms` start) | Bar y-axis (`0` baseline), soil-type x-axis, 4 bars (`soil_type`) | Reset y-axis to `0`; `opacity: 0 → 1` on bars and direct labels (`mean`, `n`) | `160 ms` (total `280 ms`) | `ease-out` | Render bars at true heights immediately—no grow-from-bottom count-up, zero bounce; `tabular-nums` on labels |

- **Reverse direction (4 bars → 240 scatter):** Run the symmetric `~250–280 ms` cross-fade (`120 ms` fade-out of bars/categorical axis → `160 ms` fade-in of `pH` axis and 240 dots).
- **Interruption:** Keep the view toggle active throughout; clicking mid-fade cancels the active opacity transition and fades directly back to the selected view from the current opacity without locking or queueing.
- **Accessible status:** Announce once after settling via debounced `aria-live="polite"` (e.g., `"Switched to mean moisture by soil type across 4 categories, y-axis starting at 0"`).

#### Fallbacks
- **Reduced motion (`prefers-reduced-motion: reduce`):** Instant clean cut (`0 ms`, zero fade) directly to the complete target chart with accurate axes, zero-based bar baseline, and direct labels.
- **Static / print / PDF parity:** Because readers comparing raw spread against group means benefit from seeing both without clicking, render a static companion layout (scatter plot alongside the 4-bar chart or a summary table listing mean, spread, and `n` per soil type) for print/PDF exports and screen-reader data access.
