# Category-Revenue Chart Transition Specification

**Scope:** Single-action state transition in Barrowfield Supply’s regional analytics app:
- **Layout:** Grouped vertical bars (`2024` vs. `2025`) → Stacked vertical bars (`2024` base + `2025` top)
- **Filter:** 8 hardware categories → 6 categories (2 discontinued lines removed)
- **Y-Axis Domain:** `$0 – $8.4M` → `$0 – $3.1M`
- **X-Axis Sort:** Alphabetical (A–Z) → Descending combined total

---

## 1. Stage Order, Durations, and Easing

Run the transition as a **4-stage geometric sequence** with a trailing label reveal (**`1,020 ms` total**). Staging prevents diagonal "flying spaghetti" paths, avoids top-edge clipping, eliminates double horizontal movement, and makes the descending sort visually self-explanatory once stacked heights are legible.

| Stage | Name | Window (ms) | Duration | Easing | What Changes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Clear Labels & Exit** | `0 – 160` | `160 ms` | `cubic-bezier(0.4, 0, 1, 1)` *(ease-in)* | All 16 grouped direct value labels fade out (`0–120 ms`). The 2 discontinued categories (4 bars + 2 x-axis labels) fade out (`opacity: 1 → 0`) in place. |
| **2** | **Grouped → Stacked** | `160 – 420` | `260 ms` | `cubic-bezier(0.4, 0, 0.2, 1)` *(ease-in-out)* | Surviving 6 category pairs merge in their current x-slots: `2024` and `2025` align to category center and widen to stacked bar width; `2025` translates vertically onto the top of `2024` (still on the `$8.4M` scale, so no bar clips). |
| **3** | **Rescale Y-Axis** | `420 – 680` | `260 ms` | `cubic-bezier(0.4, 0, 0.2, 1)` *(ease-in-out)* | Y-axis domain interpolates `$0–$8.4M → $0–$3.1M`. Gridlines, y-ticks, and the 6 stacked bars expand vertically from the `$0` baseline to their new proportions. |
| **4** | **Sort X-Axis & Close Gaps** | `680 – 960` | `280 ms` | `cubic-bezier(0.4, 0, 0.2, 1)` *(ease-in-out)* | The 6 stacked bars and their x-axis category labels glide horizontally into descending-total order, closing the 2 vacated slots in a single pass. |
| **5** | **Label Reveal** | `880 – 1020` | `140 ms` | `cubic-bezier(0, 0, 0.2, 1)` *(ease-out)* | *(Overlaps final `80 ms` of Stage 4)* New stacked total labels (and eligible segment labels) fade in (`opacity: 0 → 1`) at their final coordinates. |

### Motion Rules & Tuning Guardrails
- **No spring overshoot or bounce:** Never use elastic or overshoot easings on data marks; overshoot briefly falsifies revenue values and can push bars below `$0`.
- **Exit honestly:** Fade discontinued bars out in place (`opacity: 1 → 0`) rather than collapsing their height to `0`, so the removal reads as *filtered out* rather than *revenue dropped to zero*.
- **Reverse-toggle symmetry:** When toggling back (stacked → grouped + restore 2 lines + `$3.1M → $8.4M` + alphabetical), run the stages in reverse order so the y-axis rescales **up** to `$8.4M` *before* the 2 restored categories enter:
  1. Hide stacked labels (`120 ms`)
  2. Rescale Y-axis `$3.1M → $8.4M` (`260 ms`)
  3. Reorder X-axis to alphabetical & open the 2 vacated slots (`280 ms`)
  4. Unstack bars back to grouped pairs (`260 ms`)
  5. Fade in the 2 restored categories (`160 ms`) + grouped value labels (`140 ms`, overlapping last `80 ms`).
- **QA tuning:** If `1,020 ms` feels sluggish in user testing, trim Stages 2–4 proportionally by `15–20%` (e.g., `220 / 220 / 240 ms`) rather than collapsing stages together.

---

## 2. Mark Identity & Object Constancy

Every surviving bar must be tracked as the same visual object from start to finish—never unmount and remount marks across the mode switch.

- **Composite data keys:**
  - **Bar mark key:** `${categoryId}::${year}` (e.g., `fasteners::2024`, `fasteners::2025`). Never key by array index or x-slot position.
  - **Category group / x-tick key:** `${categoryId}`.
- **Persistent visual encoding:**
  - Fill colors, strokes, and legend mappings stay unchanged across the transition.
  - Stacking order is deterministic: `2024` always stays anchored to the `$0` baseline (`bottom`) and `2025` always stacks directly above it (`top`).
- **Geometry interpolation for the 12 surviving `<rect>` marks (`6 categories × 2 years`):**
  - **Stage 2 (Grouped → Stacked):**
    - `2024`: `x` moves from `bandX + subBand(2024)` → `bandX`; `width` expands from `subBandWidth` → `stackedBarWidth`; `y` and `height` remain fixed on the `$8.4M` scale.
    - `2025`: `x` moves from `bandX + subBand(2025)` → `bandX`; `width` expands from `subBandWidth` → `stackedBarWidth`; `y` translates from `yScaleOld(v2025)` → `yScaleOld(v2024 + v2025)`; `height` stays constant during Stage 2.
  - **Stage 3 (Rescale):**
    - `2024`: `y` interpolates `yScaleOld(v2024)` → `yScaleNew(v2024)`; `height` interpolates to `yScaleNew(0) - yScaleNew(v2024)`.
    - `2025`: `y` interpolates `yScaleOld(v2024 + v2025)` → `yScaleNew(v2024 + v2025)`; `height` interpolates to `yScaleNew(v2024) - yScaleNew(v2024 + v2025)`.
  - **Stage 4 (Reorder):**
    - Both `2024` and `2025` translate horizontally (`x` or parent group `translateX`) in lockstep to their new `bandX(categoryId)` in the 6-category descending scale.
- **DOM lifecycle:** The 4 exited `<rect>` marks (and their 2 x-axis tick nodes) remain in the DOM through Stage 1 and are removed only when Stage 1 completes under the active transition token (see Section 4).

---

## 3. Axis Ticks, Gridlines, and Direct Value Labels

### Y-Axis Ticks & Horizontal Gridlines (Stage 3)
Key every tick and its paired gridline by **numeric value** (e.g., `0`, `1_000_000`, `2_000_000`, `3_000_000`). Compute clean ticks for both endpoints (e.g., `$0, $2M, $4M, $6M, $8M` → `$0, $1M, $2M, $3M`).

- **Baseline (`$0`):** Pinned in place; never fades or shifts.
- **Persisting ticks** (e.g., `$2M`): Translate smoothly from `yScaleOld(v)` → `yScaleNew(v)` in lockstep with the bars.
- **Exiting ticks** (e.g., `$4M, $6M, $8M`): Translate upward toward their projected positions on `yScaleNew(v)` while fading `opacity: 1 → 0`, clipped to the plot/axis bounds so they exit cleanly off the top instead of popping out in place.
- **Entering ticks** (e.g., `$1M, $3M`): Mount at `yScaleOld(v)` with `opacity: 0`, then translate upward to `yScaleNew(v)` while fading `opacity: 0 → 1`.

### X-Axis Category Labels
- Keyed by `categoryId`.
- **Stage 1:** The 2 discontinued category labels fade out (`opacity: 1 → 0`) in sync with their bars.
- **Stages 2–3:** Surviving 6 labels stay stationary.
- **Stage 4:** Surviving 6 labels translate horizontally in lockstep with their stacked bars to the new 6-slot descending positions.
- **Layout stability:** Compute label truncation/wrapping for the 6-slot band width up front; do not change label line-wrapping mid-glide.

### Direct Value Labels
- **No mid-flight label dragging or number tickers:** Do not animate raw numbers up/down or slide grouped per-bar labels through a stacking merge.
- **Stage 1 (`0–120 ms`):** Fade out all 16 grouped value labels before bars begin moving.
- **Stages 2–4:** Keep direct value labels hidden while marks are in motion.
- **Stage 5 (`880–1020 ms`):** Fade in the final stacked labels at their destination coordinates:
  - **Total label:** Centered directly above each stacked bar (`$3.1M`, etc.) using the same precision rules as the chart’s rest state.
  - **Segment labels (optional):** Render inside `2024` / `2025` segments only if the segment’s final rendered height is `≥ 24 px`; omit inside-segment text on shorter segments (rely on hover/focus tooltips) to prevent clipping or overlap.

---

## 4. Mid-Transition Interruption Handling

If the manager clicks the toggle again while a transition is in progress:

1. **Cancel and retarget immediately—never queue and never disable the button.**
   - Maintain a monotonic `transitionId` and a canonical `targetState` (`{ layout, filterActive, sortOrder }`).
   - On click, update `targetState`, increment `transitionId`, and cancel all active tweens/timers/WAAPI animations.
2. **Snapshot current interpolated geometry as the new `fromState`.**
   - Read the live interpolated `x`, `y`, `width`, `height`, `opacity`, and current `yDomain` (e.g., `$5.2M` if interrupted mid-Stage 3) so every mark reverses smoothly from its exact on-screen position with no visual jump.
3. **Run only the stages actually needed to reach `targetState`**, scaling the first stage’s duration proportionally to the remaining travel distance (floor `100 ms` so it never snaps):
   - **Interrupted during Stage 1 (Exit):** The 2 discontinued categories are still in the DOM at partial opacity (e.g., `0.4`). Cancel their DOM removal, fade them back `0.4 → 1.0`, and restore grouped labels. Skip Stages 2–4 entirely since they never started.
   - **Interrupted during Stage 2 (Grouped → Stacked):** Bars are mid-merge on the `$8.4M` scale in alphabetical order. Unstack from current `(x, y, width)` back to grouped slots, then fade the 2 discontinued categories and grouped labels back in.
   - **Interrupted during Stage 3 (Rescale):** `yDomain` is partway down (e.g., `$5.2M`). Rescale `yDomain` back up to `$8.4M` first, then unstack, then re-enter the 2 discontinued categories and labels.
   - **Interrupted during Stage 4 (Reorder):** Bars are partway to descending order on the `$3.1M` scale. Run the reverse sequence from current interpolated positions: rescale `$3.1M → $8.4M` → glide from current `x` back to alphabetical slots → unstack → re-enter the 2 discontinued categories and labels.
4. **Guarded cleanup invariant:** Any `onComplete` callback that removes exited bars or ticks from the DOM must verify `callbackTransitionId === activeTransitionId` before mutating the DOM, preventing a cancelled Stage 1 timer from deleting bars that are now fading back in.

---

## 5. Reduced-Motion Behavior

Honor both the OS preference (`window.matchMedia('(prefers-reduced-motion: reduce)')`, listening for runtime `change` events) and any in-app reduced-motion toggle.

- **Zero spatial motion:** Bypass the 4-stage choreography completely—no bar sliding, stacking flight, vertical rescaling, or tick translation.
- **Immediate state commit:** Update the y-axis domain (`$0–$3.1M`), x-axis descending sort, 6 stacked bars, and final direct value labels in a single synchronous render (`0 ms` for all geometry and transforms).
- **Subtle non-spatial feedback (optional):** If a visual cue of change is desired, apply a brief **`100 ms` opacity-only crossfade** (`opacity: 0.7 → 1`, `ease-out`) on the updated chart plot group—or use a `0 ms` instant swap for strict zero-motion.
- **Interruption under reduced motion:** Each toggle click simply commits the latest `targetState` on the next animation frame with no pending timers or cleanup races.
- **Screen-reader status:** Update a visually hidden `aria-live="polite"` region once on commit with a concise summary (e.g., *"Chart updated to stacked bars, sorted descending by total. Showing 6 of 8 categories; y-axis peak $3.1M."*).
