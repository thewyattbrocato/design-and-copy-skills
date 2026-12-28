Here is a worst-first review of the prototype transition spec, ranked by severity across data integrity, visual tracking, accessibility, and legibility.

---

### 1. Dropping the zero baseline on bars (`$0–$640` → `$120–$210`) — **Critical (Data distortion)**
- **Why it misleads:** Bar charts encode magnitude by **length from a zero baseline**. Truncating the y-axis at `$120` exaggerates differences—for example, `$150` vs. `$180` (a 20% difference) renders as `$30` vs. `$60` above the baseline (a 2:1 visual ratio). Doing this mid-filter makes the remaining regions look far more divergent than they are. It is also mathematically inconsistent with morphing into pie slices, which always represent part-of-a-whole starting from zero.
- **Concrete fix:**
  - Keep the bar y-axis anchored at **$0** (e.g., `$0–$240` or `$0–$250` with clean ticks).
  - If users genuinely need to compare tight spreads within `$120–$210`, switch to a **dot plot** (position-encoded, not length-encoded) with an explicitly marked non-zero axis—never truncated bars.

---

### 2. Reusing DOM elements by array index while morphing bars into pie slices — **Critical (Broken object constancy)**
- **Why it breaks tracking:**
  - **Index-based key reuse** destroys object constancy. When 4 regions exit and 2 enter, surviving DOM nodes get reassigned to different regions by position, so a bar belonging to Region A visually morphs into a slice belonging to Region D. The animation actively lies about which regions stayed, left, or changed.
  - **Bar-to-pie morphing during a filter** changes both the data subset (and therefore the denominator) and the visual encoding (absolute dollars → share of a whole) at the same time. Viewers cannot tell whether a slice grew because its dollar value rose or because four other regions were filtered out.
- **Concrete fix:**
  - **Key every mark by stable `regionId`** (e.g., D3 `.data(rows, d => d.regionId)`, React `key={d.regionId}`), never by array index.
  - **Do not morph bars into pie slices.** If a part-of-whole view is needed, prefer a 100% stacked bar or sorted horizontal bar with share labels; if a pie/donut is required, complete the filter first and then **cross-fade** cleanly between the two chart views.

---

### 3. `prefers-reduced-motion: reduce` keeps the morph and only removes the axis fade — **High (Accessibility & vestibular safety)**
- **Why it fails:** This is backwards. `prefers-reduced-motion: reduce` protects users with vestibular disorders or motion sensitivity from large spatial transforms, scaling, and rotational morphs. Removing a subtle opacity fade on the axis while keeping a 2.2-second bounce-eased bar-to-pie morph leaves the exact motion that causes discomfort and disorientation.
- **Concrete fix:**
  - Under `@media (prefers-reduced-motion: reduce)`, **disable all spatial morphs, bounce curves, position/scale animations, and rolling number counters**.
  - Update the chart, axes, badges, and KPI totals **instantly (`0ms`)** or with a short, non-spatial **opacity cross-fade (`<= 150ms`, `ease-out`)** on the chart container.

---

### 4. Single 2.2-second bounce-eased compound animation — **High (Overshoot distortion & cognitive overload)**
- **Why it misleads and breaks tracking:**
  - **Bounce easing** causes quantitative marks to **overshoot their actual values** mid-flight (e.g., a `$200` bar briefly reads as `$220+`), implying peaks or volatility that do not exist in the data.
  - **Simultaneous compound changes** (filter exit/enter + axis rescale + view switch + KPI roll + badge flip) exceed human visual tracking limits. Staged transitions consistently outperform simultaneous ones for tracking data changes.
  - **2.2 seconds is far too slow** for an interactive filter change; it feels sluggish and increases the chance of overlapping state bugs when a user clicks another filter mid-flight.
- **Concrete fix:**
  - Use a **non-overshooting ease** (`cubic-bezier(0.22, 1, 0.36, 1)` or standard `ease-out` / `ease-in-out`).
  - **Stage the filter transition** and keep total duration **under ~650ms**, making it interruptible/cancellable on rapid input:
    1. **Exit (~150ms):** Fade/collapse the 4 removed regions.
    2. **Update (~250–300ms):** Rescale y-axis (anchored at `$0`) and move/resize surviving regions by `regionId`.
    3. **Enter (~150ms):** Fade/grow the 2 new regions into place.
  - If the view type is also changing, treat it as a separate cross-fade step (~150–200ms) rather than combining it with the filter.

---

### 5. Categorical risk badge cross-fading (`Low` → `High`) mid-transition — **Medium-High (Desynchronized state)**
- **Why it misleads:** Risk tiers are discrete threshold states, not continuous quantities. Cross-fading the text while the bar is only halfway to its new value creates a window where the badge contradicts the bar height and produces illegible, half-transparent overlapping words (`Low`/`High`).
- **Concrete fix:**
  - **Do not cross-fade text over text.** Update the badge **once the mark settles** on its final value (either atomically or with a crisp sequential fade-out `75ms` → swap label/style → fade-in `100ms`).
  - Ensure risk status uses clear text (and/or an icon) rather than color alone.

---

### 6. Rolling headline totals to 4 decimal places in a proportional font — **Medium (False precision & layout jitter)**
- **Why it misleads and breaks tracking:**
  - **Four decimal places** (`142.3817`) on dollar metrics scaled `$0–$640` implies meaningless sub-cent precision and visually clashes with whole-dollar axes.
  - **Proportional sans-serif digits** vary in width (`1` vs. `8`), causing the totals and adjacent layout to **jitter horizontally** on every frame and pulling attention away from the chart.
  - **Interpolating totals over 2.2s** displays fabricated intermediate numbers that never existed in the telemetry; anyone glancing mid-transition reads an invalid figure.
- **Concrete fix:**
  - Apply `font-variant-numeric: tabular-nums` (CSS) to all numeric readouts so digits hold fixed horizontal alignment.
  - Format to decision-appropriate precision matching the domain (e.g., `$142` or `$142.38`, not 4 decimal places).
  - **Remove the rolling counter**—update the headline total directly (or with a `150ms` opacity fade) when the new data lands. If a brief roll is kept, cap it at `<= 250–300ms`, format to the final precision on every frame, and disable it under reduced motion.

---

### Summary: Fixed Transition Spec

| Aspect | Prototype (Broken) | Fixed Spec |
| :--- | :--- | :--- |
| **Bar y-axis** | `$0–$640` → `$120–$210` | Always anchored at `$0` (e.g., `$0–$240`) |
| **Element identity** | Array index | Stable `regionId` key |
| **Choreography** | 1 simultaneous `2200ms` bounce morph | Staged `~600ms` total (`Exit 150ms` → `Update 300ms` → `Enter 150ms`), `ease-out`, interruptible; cross-fade if changing chart type |
| **Risk badges** | Cross-faded mid-flight | Discrete swap upon mark arrival (`75ms` out / `100ms` in or instant) |
| **Headline totals** | Rolling 4-decimal proportional font | `tabular-nums`, domain precision (`$142` / `$142.38`), instant or `150ms` fade |
| **Reduced motion** | Keeps morph, drops axis fade | No morph/movement/rolling; instant swap or `<= 150ms` container opacity cross-fade |
