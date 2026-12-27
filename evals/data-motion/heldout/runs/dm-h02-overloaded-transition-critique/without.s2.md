Here is a ranked review of the prototype transition spec, ordered from worst (data distortion and broken identity) to lowest-severity (visual jitter and noise), with concrete fixes and a replacement spec at the end.

---

### 1. Truncating the bar chart y-axis ($0–$640 → $120–$210) — *Critical (Data Distortion)*
* **Why it misleads / breaks tracking:** Bar charts encode values by **length from a shared zero baseline**. Starting the axis at `$120` exaggerates differences—for example, `$130` vs. `$200` renders as an 8× height ratio (`10` vs. `80`) instead of the true `1.54×`. Rescaling away from zero mid-transition also makes surviving bars appear to plunge or spike purely from the axis shift, even when their underlying values barely moved. Unlike the animation bugs below, this distortion persists **after** the transition finishes.
* **Concrete fix:**
  * Keep the bar chart y-axis anchored at **`$0`** (e.g., `$0–$240` or `$0–$250` after filtering).
  * If subtle differences inside `$120–$210` genuinely need magnification, switch from bars to a **dot plot / Cleveland dot chart** or **line/slope chart** (which encode position, not length from zero), and add an explicit visual note that the axis is zoomed.

---

### 2. Reusing DOM elements by array index instead of `regionId` — *Critical (Broken Object Constancy)*
* **Why it misleads / breaks tracking:** When 4 regions exit and 2 enter, binding by array index (`data[i]`) reassigns surviving DOM nodes to different regions. A viewer tracking "Midwest" watches its bar morph into "West's" value and color, falsely attributing one region's trajectory to another and destroying **object constancy**.
* **Concrete fix:**
  * Key every mark, label, and risk badge by a stable canonical **`regionId`** (e.g., D3 `.data(rows, d => d.regionId)` or React `key={row.regionId}`).
  * Handle **exit / update / enter** explicitly: exiting regions leave the chart, surviving regions stay bound to their own marks and colors, and entering regions appear cleanly as new elements.

---

### 3. Single 2.2s bounce-eased simultaneous filter + bar-to-pie morph — *High (False Values & Cognitive Overload)*
This combines three distinct tracking failures into one transition:
* **Bounce easing lies about data:** Overshoot makes bars and wedges momentarily display **values that never existed in the dataset** (e.g., a `$200` bar bouncing past `$220` before settling).
* **Bar-to-pie morph conflates incompatible encodings:** Bars show absolute dollars on a linear scale; pie slices show part-to-whole shares summing to `100%`. Morphing directly from bars to wedges while 4 regions drop out and 2 enter makes it impossible to tell whether a slice grew because its dollar value increased or because the total denominator shrank.
* **Un-staged 2.2s duration defeats tracking:** Changing membership, scale, and geometry simultaneously overloads working memory, while 2.2 seconds feels sluggish and prolongs ambiguous, unreadable mid-flight frames.
* **Concrete fix:**
  * **Replace bounce easing with monotonic easing:** Use `cubic-bezier(0.2, 0, 0, 1)` (ease-out) or `ease-in-out` with **zero overshoot**.
  * **Stage filter changes separately from view changes** and keep total duration **≤ 600–700 ms**:
    1. *Phase 1 — Filter & Rescale (~250–300 ms):* Fade/shrink exiting regions out, smoothly rescale the `$0`-anchored axis and surviving bars, and fade/grow entering regions in.
    2. *Phase 2 — View Switch (~200–250 ms):* **Cross-fade** from the bar chart to the new view rather than geometrically morphing bars into wedges. (Also consider whether a sorted horizontal bar chart with `% of total` labels serves regional comparisons better than a pie chart.)

---

### 4. Inverted `prefers-reduced-motion: reduce` behavior — *High (Accessibility & Vestibular Risk)*
* **Why it misleads / breaks tracking:** `prefers-reduced-motion: reduce` exists to protect users with vestibular or motion sensitivities. Large-area spatial transforms—especially a 2.2s bounce-eased morph—are the **exact** trigger for nausea and disorientation, whereas a subtle opacity fade on an axis is benign. Keeping the morph and dropping the fade gets accessibility backwards.
* **Concrete fix:**
  * Under `@media (prefers-reduced-motion: reduce)` and `window.matchMedia('(prefers-reduced-motion: reduce)').matches`, **disable all spatial movement, bounce easing, morphing, and rolling counters**.
  * Snap geometry, axes, and values immediately (`0ms`), or use at most a brief **opacity-only cross-fade (`≤ 150ms`)** with zero translation, scaling, or rotation.

---

### 5. Risk badge cross-fading `'Low'` → `'High'` mid-transition — *Medium (Temporal Contradiction)*
* **Why it misleads / breaks tracking:** Categorical states are discrete, not continuous blends. Cross-fading text halfway through a 2.2s move produces unreadable overlapping letters (`Low`/`High` ghosted together) and leaves the badge claiming `'High'` while the bar next to it is still near a `'Low'` position.
* **Concrete fix:**
  * Never cross-fade overlapping categorical text mid-flight.
  * Update the badge **atomically when the data state commits** (or immediately at the end of the short ~250 ms data transition) via a clean swap—fade out old (`60–80ms`) → swap text/color → fade in new (`80–100ms`), optionally with a subtle static highlight ring so the status change is noticeable without contradicting the bar.

---

### 6. Headline totals rolling through 4 decimal places in a proportional font — *Medium (False Precision & Layout Jitter)*
* **Why it misleads / breaks tracking:**
  * **Horizontal jitter:** In a proportional sans-serif font, digits like `1` and `8` have different widths. Rapidly cycling 4 decimal places makes the numbers jump sideways every frame, pulling attention away from the chart.
  * **False precision & unreadable intermediates:** Displaying `142.3817` for `$0–$640` telemetry implies hundredths-of-a-cent precision and forces users to wait 2.2s before seeing the true total.
* **Concrete fix:**
  * Apply tabular numerals to all KPIs, axis ticks, and tooltips:
    ```css
    .kpi-value, .chart-axis-tick {
      font-variant-numeric: tabular-nums;
      font-feature-settings: "tnum" 1;
    }
    ```
  * Match displayed precision to real data precision (e.g., whole dollars `$142` or cents `$142.38`—not 4 decimal places).
  * **Remove the rolling counter.** Snap to the new total immediately on filter commit (with a subtle `150ms` opacity or background flash to confirm it updated).

---

### Drop-in Replacement Transition Spec (Summary)

| Element | Standard Motion | `prefers-reduced-motion: reduce` |
| :--- | :--- | :--- |
| **Data binding** | Keyed by `regionId` (`exit` → `update` → `enter`) | Same |
| **Y-axis baseline** | Pinned at `$0` for bars (or switch to dot plot if zoomed) | Same |
| **Phase 1: Filter & rescale** | `250–300ms`, `cubic-bezier(0.2, 0, 0, 1)` (monotonic, no bounce) | `0ms` snap |
| **Phase 2: Bar → Pie switch** | `200–250ms` opacity cross-fade (no bar-to-wedge morph) | `0–150ms` opacity-only cross-fade |
| **Risk badges** | Discrete swap at end of Phase 1 (`150ms` fade/swap, no overlap) | `0ms` instant swap |
| **Headline totals** | `tabular-nums`, real currency precision, instant update + `150ms` subtle highlight | `0ms` instant update |
