# Category-Revenue Chart Transition Specification

**Scope:** Transition between **State A** (Grouped vertical bars, 2024 vs. 2025, 8 hardware categories, alphabetical sort, y-axis `$0–$8.4M`) and **State B** (Stacked vertical bars, 6 active categories after removing 2 discontinued lines, descending total sort, y-axis `$0–$3.1M`) triggered by a single toggle + saved-filter action.

---

## 1. Exact Stage Order

Running all four changes (exit, y-rescale, stack morph, horizontal reorder) simultaneously breaks object constancy and makes the chart unreadable. Stage them so each step visually explains the next:

1. **Exit first** — removing the 2 discontinued categories explains why the y-axis peak is about to drop from `$8.4M` to `$3.1M` (and prevents exiting bars from clipping off the top during rescale).
2. **Rescale + stack in place** — each remaining category becomes a single bar whose height visibly equals its combined `2024 + 2025` total at the readable `$3.1M` scale.
3. **Reorder horizontally** — the 6 stacked bars glide once (no double horizontal move) into descending height order while closing the gaps left by the 2 exited categories.
4. **Reveal labels** — new direct value labels fade in after geometry settles.

### Forward Timeline (`State A → State B`, 820 ms total)

| Stage | Window (ms) | Duration | What Changes |
| :--- | :--- | :--- | :--- |
| **0. Commit** | `0` | `0 ms` | Flip toggle/filter UI state immediately; disable `pointer-events` on exiting marks; snapshot current rendered geometry. |
| **1. Exit & Label Clear** | `0 → 160` | `160 ms` | Fade out the 2 discontinued categories (bar pairs, x-axis labels, value labels). Fade out the remaining 6 grouped value labels over `0 → 100 ms`. |
| **2. Y-Rescale & Stack Morph** | `120 → 480` | `360 ms` | Rescale y-axis `$8.4M → $3.1M`. In place at each category's current slot center: 2024 (bottom) and 2025 (top) rescale to the new y-domain; 2025 lifts onto 2024 (`120 → 480 ms`); both merge horizontally into the stacked bar width with a `40 ms` delay (`160 → 480 ms`) so 2025 clears 2024 before sliding over it. |
| **3. Horizontal Reorder & Reflow** | `440 → 740` | `300 ms` | Slide the 6 stacked category groups (bar segments + x-axis labels) simultaneously (`0 ms` stagger) from their old alphabetical x-positions to evenly distributed descending-total x-positions. |
| **4. Value Label Reveal** | `680 → 820` | `140 ms` | Fade in stacked direct value labels with a `4px` upward settle. |

### Reverse Timeline (`State B → State A`, 820 ms total)

Mirror the causal order so room is made *before* larger bars enter:

1. **Label Clear (`0 → 100 ms`):** Fade out stacked direct value labels.
2. **Y-Rescale & Unstack (`60 → 420 ms`):** Rescale y-axis `$3.1M → $8.4M` while splitting each stacked bar back into side-by-side 2024 / 2025 grouped bars.
3. **Reorder to Alphabetical (`380 → 680 ms`):** Slide the 6 active categories back to their alphabetical slots, opening the 2 gaps for the returning discontinued categories.
4. **Enter & Label Reveal (`640 → 820 ms`):** Fade in and grow the 2 discontinued categories into the open slots (`180 ms`), and fade in all 8 grouped value labels (`680 → 820 ms`).

---

## 2. Starting Durations, Easing & Implementation Notes

Treat these as starting values exposed via a single timing config (or CSS custom properties) for browser QA tuning:

| Motion Type | Duration | Easing | Notes |
| :--- | :--- | :--- | :--- |
| **Exits (bars, ticks, labels)** | `100–160 ms` | `cubic-bezier(0.4, 0, 1, 1)` (ease-in) | Fast departure; clears clutter without lingering. |
| **Geometry morphs & y-rescale** | `360 ms` | `cubic-bezier(0.4, 0, 0.2, 1)` (ease-in-out) | Controlled acceleration/deceleration for simultaneous height + stack changes. |
| **Horizontal reorder** | `300 ms` | `cubic-bezier(0.4, 0, 0.2, 1)` (ease-in-out) | `0 ms` stagger across all 6 categories so crossing bars move predictably. |
| **Enters & label reveals** | `140–180 ms` | `cubic-bezier(0, 0, 0.2, 1)` (ease-out) | Crisp arrival that settles gently. |

- **Rendering performance:** Drive bar/axis interpolation in a single `requestAnimationFrame` loop (SVG attributes or Canvas) or GPU-composited `transform`/`opacity` updates. Avoid animating layout-triggering CSS properties (`left`, `top`, `width`, `height` on HTML elements).
- **Paint order:** Render `2025` segments after `2024` segments in DOM/draw order so `2025` passes cleanly over `2024` during the stack merge.

---

## 3. Mark Identity & Object Constancy

Marks must never be matched by array index or recreated on layout toggle.

- **Stable keys:**
  - Category group: `category.id` (e.g., `cat_fasteners`), not array index or display name.
  - Individual bar mark: composite key `${category.id}:${year}` (e.g., `cat_fasteners:2024`, `cat_fasteners:2025`).
- **Node continuity:** Keep the same `<rect>` (or Canvas scene node) mounted across grouped and stacked layouts. Only its geometry (`x`, `y`, `width`, `height`) changes.
- **Visual invariants:**
  - Keep `2024` and `2025` fill colors, legend swatches, and hover tooltip series order identical.
  - Fix stack order chronologically bottom-to-top: **`2024` anchored on `$0`**, **`2025` stacked on top**.
- **Exiting mark lifecycle:** Keep the 2 discontinued categories mounted in an `exiting` collection with `pointer-events: none` until Stage 1 finishes (`160 ms`). Unmount only on completion so they can be rescued cleanly if interrupted.

---

## 4. Axis Ticks & Direct Value Labels

### Y-Axis Ticks & Gridlines (`$0–$8.4M → $0–$3.1M`)
- **Key ticks by numeric value** (e.g., `0`, `1000000`, `2000000`), never by tick slot index.
- **Never interpolate tick label text** (no rolling numbers like `$4.0M → $3.7M → $3.1M`).
- **Behavior during Stage 2 (`120 → 480 ms`):**
  - **`$0` tick:** Stays fixed at the plot baseline.
  - **Shared ticks** (e.g., `$2M`): Translate smoothly from `yScaleA(v)` to `yScaleB(v)`.
  - **Exiting ticks** (e.g., `$4M, $6M, $8M`): Translate upward toward their projected off-chart `yScaleB(v)` position while fading `opacity: 1 → 0` over the first `180 ms` of Stage 2. Clip the y-axis/gridline group to the plot bounds so exiting ticks never bleed into the chart header.
  - **Entering ticks** (e.g., `$1M, $3M`): Start at their projected `yScaleA(v)` position, then glide to `yScaleB(v)` while fading `opacity: 0 → 1` over the final `200 ms` of Stage 2.

### X-Axis Category Labels
- Keyed by `category.id`.
- Exiting 2 labels fade out in Stage 1 (`0 → 160 ms`).
- Remaining 6 labels stay still during Stage 2, then translate horizontally in lockstep with their bar columns during Stage 3 (`440 → 740 ms`).

### Direct Value Labels
- **Grouped state:** Individual value above each bar (`2024` and `2025`).
- **Stacked state:** Combined total label above the top of each stacked bar. If per-segment labels are also shown inside segments, suppress any segment label whose rendered bar height is `< 20px` (keep full breakdown in hover/focus tooltips).
- **Transition rule:** Never count-up or slide value labels through a stack or reorder morph. Fade old labels out fast (`0 → 100 ms`), keep them hidden during Stages 2–3, and fade the new labels in at Stage 4 (`680 → 820 ms`).

---

## 5. Mid-Transition Interruption (Rapid Re-Toggle)

**Core rule:** Always **retarget immediately** from the current rendered frame. Never lock the toggle button, never queue a second transition, and never snap to the end state before reversing.

- **Architecture:** Maintain a single canonical `targetState` and a cancelable animation controller (`AbortController` or RAF timeline ID). On re-click, immediately flip `targetState`, cancel the active timeline, and **snapshot the live interpolated state** (`yDomain`, plus each mark/tick's current `x`, `y`, `width`, `height`, `opacity`).
- **Stage-specific recovery:**
  - **Interrupted in Stage 1 (`0–160 ms`):** The 2 discontinued categories are still mounted at partial opacity. Move them back from `exiting` to `active`, re-enable `pointer-events`, and fade them back to `opacity: 1` (plus restore grouped labels). No rescale or reorder needed.
  - **Interrupted in Stage 2 (`120–480 ms`):** Bars have not reordered yet. Skip reorder; interpolate directly from the current mid-flight `yDomain` and partially stacked geometry back to `$8.4M` grouped layout, then re-enter the 2 discontinued categories and reveal grouped labels.
  - **Interrupted in Stage 3 or 4 (`440–820 ms`):** Immediately fade out any partially visible stacked labels (`80 ms`), then run the Reverse Timeline starting from each mark's current interpolated `x`/`y`/`width`/`height`.
- **Proportional duration scaling:** Scale the first recovery stage's duration by the fraction of distance already traveled, with a **`120 ms` floor** so reversals keep consistent velocity without snapping.

---

## 6. Reduced-Motion Behavior

Honor `@media (prefers-reduced-motion: reduce)` / `window.matchMedia('(prefers-reduced-motion: reduce)')` (including runtime `change` listeners) and any app-level reduced-motion preference.

- **No spatial motion:** Disable all bar sliding, stack lifting, horizontal reordering, y-axis morphing, and tick translation.
- **Visual transition:** Use a flat **`150 ms` opacity crossfade** on the data and label layers (`75 ms` fade out → swap to final State B layout, ticks, and labels → `75 ms` fade in). Keep the chart container, title, legend, and baseline completely static. *(A `0 ms` instant swap is an acceptable fallback if zero animation is preferred.)*
- **Accessibility:**
  - Keep keyboard focus on the toggle button throughout the update.
  - Announce the new view in a polite `aria-live="polite"` region (in both standard and reduced-motion modes), e.g.: *"Chart updated to stacked bars. Showing 6 active categories sorted by total revenue descending. Y-axis peak $3.1M."*

---

## 7. Frontend QA Acceptance Checklist

- [ ] No bar, tick, or label teleports or swaps series color between `2024` and `2025`.
- [ ] Exiting bars never clip above the top of the plot area during the `$8.4M → $3.1M` rescale.
- [ ] No overlapping direct value labels appear at any frame of the transition.
- [ ] Rapidly clicking the toggle 3–4 times in a row leaves zero orphaned/ghost bars, zero stuck opacities, and exact final coordinates for the latest toggle state.
- [ ] With `prefers-reduced-motion: reduce` enabled, zero elements translate or resize; only opacity (or instant swap) changes, and the live-region summary announces once.
