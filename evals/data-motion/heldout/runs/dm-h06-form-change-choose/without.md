### Summary Recommendation

| Switch | Transition Type | Total Duration | Core Rationale |
| :--- | :--- | :--- | :--- |
| **Switch A** (14 stations: Linear `0–120` ↔ Log `1–1,000`) | **Staged transition** | ~500 ms | True 1-to-1 object constancy exists, so motion helps track the same 14 stations—but staging the axis change before dot movement prevents mid-flight misreading. |
| **Switch B** (240-point scatter ↔ 4-bar soil means) | **Clean cross-fade** (sequential fade-out/in) | ~220 ms | No 1-to-1 correspondence, different x-axis variable, and a shift from individual observations to group means. Morphing creates false continuity and misleading intermediate shapes. |

---

### Switch A: 14 Monitoring Stations (Linear `0–120 mg/L` ↔ Log `1–1,000 mg/L`)

**Decision: Staged transition**

Because the exact same 14 station dots stay on screen at fixed x-positions, animating their vertical positions preserves object constancy and helps readers see how low-concentration stations separate while high-concentration stations compress. Staging the ruler change *before* the dots move makes it clear that **the scale changed, not the underlying data**.

#### Visual Honesty Risks
1. **Zero and sub-1 mg/L values (`< 1 mg/L`):** `log10(0)` is undefined, and values between `0` and `1 mg/L` (including non-detects / `< LOD`) fall below the `1 mg/L` floor. Silently clamping them to `1 mg/L` falsifies measurements; silently hiding them breaks the "14 stations" contract.
2. **Upper-bound jump (`120` → `1,000 mg/L`):** Moving the ceiling from `120` to `1,000` pushes a `100 mg/L` station *downward* on screen (from 83% height on linear to 67% height on log) while leaving the `100–1,000` decade mostly empty. Readers can misread downward motion as concentrations dropping. *(Unless a regulatory threshold or historical spike sits near 1,000 mg/L—which should be annotated—consider capping the log axis at `200` or `150` mg/L, or `1,000` only with a labeled reference line.)*
3. **Invalid intermediate positions:** Mid-transition, dots sit at interpolated pixel coordinates that match neither scale. Interactive tooltips must not read from interpolated positions, and numeric labels must never tween.
4. **Missed scale switch:** Without strong visual differentiation, readers may read log-spaced intervals as linear.

#### Exact Transition Plan (~500 ms total)
- **Pre-condition (Data handling for `< 1 mg/L`):** Render a clearly separated dashed gutter strip below the `1 mg/L` baseline labeled **"Below 1 mg/L (not on log scale)"** using hollow markers and an inline count (e.g., *"2 stations < 1 mg/L"*). Never clamp them onto `y = 1`.
- **Stage 1 — Axis & scale cue (0–150 ms, `ease-out`):**
  - Cross-fade the y-axis ticks, gridlines, and axis title/badge (`Linear (mg/L)` ↔ `Logarithmic (10× per major tick)`).
  - Add/remove logarithmic minor ticks (2–9 within each decade) so the non-linear spacing is visually unmistakable.
  - Hold the 14 dots stationary during this stage so the reader registers that the coordinate system changed first.
- **Stage 2 — Vertical dot repositioning (150–500 ms, `cubic-bezier(0.22, 1, 0.36, 1)`):**
  - Translate each dot along **y only** directly to its exact target scale coordinate; lock x-positions, radii, and colors.
  - Move any station into/out of the `< 1 mg/L` gutter smoothly while switching its fill between solid and hollow.
  - Disable hover hit-testing / hide tooltips during the 350 ms flight (re-enable on completion) so readers never inspect a mid-flight coordinate. If direct value labels are visible, move them rigidly with their dot—never interpolate the numbers.

#### Fallbacks
- **`prefers-reduced-motion: reduce`:** **Instant clean cut (0 ms)** to the new scale, paired with a brief static visual cue on the axis badge (e.g., subtle highlight border for 600 ms) so the scale switch is still noticed.
- **Rapid / interrupted toggling:** Cancel any in-flight animation immediately and retarget from each dot's current y-position to the newly selected scale's exact pixel coordinate (never queue transitions).
- **Zero/sub-1 data without a gutter:** If UI space prevents a below-axis gutter, lower the log floor to `0.1 mg/L` (with an explicit `< 0.1` note) rather than clamping to `1 mg/L`.

---

### Switch B: 240-Point Scatter Plot (pH vs. Moisture) ↔ 4-Bar Chart (Mean Moisture by Soil Type)

**Decision: Clean cross-fade (sequential fade-out → swap → fade-in)**

There is no 1-to-1 correspondence between 240 individual samples and 4 aggregate means, and the views change the x-axis variable (continuous pH → categorical soil type), the statistical level (raw observations → group means), and the mark grammar (dots → zero-anchored bars). A clean sequential cross-fade communicates a genuine change of analytical view without pretending one chart is physically transforming into the other.

#### Visual Honesty Risks
1. **False object constancy & misleading intermediate shapes:** Animating 240 dots into 4 bars sends points through meaningless `(pH, moisture)` coordinates mid-flight. Worse, visually merging or stacking dots into a bar makes the bar look like a **count or sum** rather than a **mean**.
2. **Hidden loss of distribution and sample size:** Switching to 4 mean bars hides pH entirely, masks within-group spread/outliers, and conceals uneven sample sizes across `clay`, `silt`, `loam`, and `peat`.
3. **Y-axis baseline mismatch:** A scatter plot's moisture y-axis may be cropped to the data range (e.g., `15%–85%`), whereas the 4-bar chart **must** anchor at `0%` so bar lengths remain proportional to mean moisture. Blending the two y-axes together risks readers misreading bar lengths against the old scale.

#### Exact Transition Plan (~220 ms total)
- **Keep the frame anchored:** Keep the outer chart container (with a fixed `min-height`), header area, and view-switch control stationary to prevent layout shift.
- **Phase 1 — Fade out current view (0–100 ms, `ease-in`):**
  - Fade the entire plot layer (marks, axes, gridlines, and view-specific annotations) from `opacity: 1` to `0`.
  - Do **not** morph marks, collapse dots, or slide axes.
- **Phase 2 — Swap & fade in target view (100–220 ms, `ease-out`):**
  - Swap the DOM/SVG/Canvas content while invisible (`opacity: 0`): update the chart subtitle to declare the new encoding (*"Mean soil moisture (%) by soil type, n = 240"* vs. *"Individual soil samples (n = 240): pH vs. moisture"*), reset the bar chart's y-axis to `0%`, and include **`n = …` sample counts** (and ideally SD/IQR error bars or faint jittered sample dots) on each of the 4 soil-type bars.
  - Fade the new plot layer from `opacity: 0` to `1`. Do not add a separate "bars grow from zero" animation—it adds latency without encoding new information.
  - *(Optional visual bridge without morphing)*: If you want readers to connect the two views mentally, use the same 4 soil-type colors on both the scatter dots and the 4 bars.

#### Fallbacks
- **`prefers-reduced-motion: reduce`:** **Instant clean cut (0 ms)** with no opacity fade.
- **Rapid / interrupted toggling:** Abort any active fade timer and render the latest selected view immediately at `opacity: 1`.
- **Low-power / small-screen devices:** Fall back to an instant cut while preserving the fixed container height so toggling never triggers scroll jumps.
