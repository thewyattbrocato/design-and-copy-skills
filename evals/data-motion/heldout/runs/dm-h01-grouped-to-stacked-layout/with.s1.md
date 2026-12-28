*Assumptions: Interactive web view for frequent-use regional managers (zero entrance/grow-from-zero animation on initial load or tab switch), system `prefers-reduced-motion` honored, and stacked order puts 2024 at the `$0` baseline with 2025 stacked above (`[confirm stack order]` and `[revenue rounding precision, e.g., $0.1M]`). All durations and thresholds below are **starting points**.*

---

### 1. Stage Order, Starting Durations, and Easing

This interaction combines four transition classes (**filtering**, **substrate/scale**, **visualization form**, and **ordering**). Firing them simultaneously hides the scale change behind moving bars and tangles 12 crossing trajectories. Split the transition into **4 brisk, sequential stages** (`~1,170 ms` total, within the `600–1,500 ms` interactive budget), separated by a `40 ms` breathing beat so each change registers cleanly.

#### Forward: Grouped · 8 Categories · Alphabetical · `$0–$8.4M` → Stacked · 6 Categories · Descending Total · `$0–$3.1M`

| Stage | Target & Key | Visual Change (`from → to`) | Duration (start) | Easing | Post-stage beat |
| --- | --- | --- | --- | --- | --- |
| **1. Exit discontinued** | 2 removed categories (`category_id`, 4 bars + x-labels + value labels) | `opacity: 1 → 0`; collapse bar height slightly toward `$0` baseline | `180 ms` | `ease-in` | `40 ms` |
| **2. Rescale Y-axis** | Y-axis ticks/grid + 12 surviving bars (`category_id::year`) | Y-domain `$0–$8.4M → $0–$3.1M` (`$0` pinned); surviving grouped bars grow in place on new scale | `250 ms` | `ease-out` | `40 ms` |
| **3. Stack in place** | 12 surviving bars (`category_id::year`) inside each category `<g>` | Lift 2025 bars to stacked `y` above 2024 (`160 ms`) then merge/widen 2024 + 2025 horizontally into one column (`140 ms`), or coordinate both inside the category's own x-lane (`300 ms`) | `300 ms` | `ease-in-out` | `40 ms` |
| **4. Reorder columns** | 6 surviving category groups (`category_id`) + x-labels + total labels | `translateX` each unified stacked column from alphabetical slot to descending-total slot | `320 ms` | `ease-in-out` | `—` |

- **Why this exact order:**
  1. **Exit before rescale:** Shows *why* the axis peak drops from `$8.4M` to `$3.1M` (the two dominant discontinued lines left).
  2. **Rescale before stack/sort:** Resizing the 12 surviving bars while they remain stationary in their grouped slots makes the height jump read honestly as a **scale zoom**, not fake revenue growth. Because the post-stack peak is `$3.1M`, all grouped bars fit comfortably inside the new domain without clipping.
  3. **Stack before reorder:** Combining 2024 + 2025 in place shows each category's combined total *before* sorting by that total, and reduces Stage 4 from 12 crossing bars to 6 unified columns (common-fate grouping).

#### Reverse: Stacked · 6 Categories · Descending · `$0–$3.1M` → Grouped · 8 Categories · Alphabetical · `$0–$8.4M`

Because the axis **expands** and 2 high-revenue lines **enter**, invert the order so incoming bars never fly off-screen or squash existing bars mid-entry:

1. **Rescale Y-axis first** (`$0–$3.1M → $0–$8.4M`, `250 ms`, `ease-out`, `40 ms` beat) — shrinks the 6 surviving stacks to make visible vertical room.
2. **Unstack in place** (`280 ms`, `ease-in-out`, `40 ms` beat) — narrow and split each column horizontally into side-by-side 2024/2025 bars, then drop 2025 down to the `$0` baseline.
3. **Reorder & open slots** (`300 ms`, `ease-in-out`, `40 ms` beat) — slide the 6 surviving category groups to their alphabetical x-slots, leaving gaps for the 2 returning categories.
4. **Enter discontinued categories** (`220 ms`, `ease-out`) — fade in (`opacity: 0 → 1`) and grow the 4 returning bars from the `$0` baseline.

#### Easing & Stagger Rules

- **Zero bounce, overshoot, or elastic curves** on any bar, axis, or label—overshooting briefly displays revenue values that never occurred. Use monotonic standard curves (e.g., `cubic-bezier(0.4, 0, 1, 1)` for `ease-in`, `cubic-bezier(0, 0, 0.2, 1)` for `ease-out`, `cubic-bezier(0.4, 0, 0.2, 1)` for `ease-in-out`).
- **Default to no stagger** so all bars share one honest instant. If Stage 4 crossing paths feel busy on narrow viewports, you may add a subtle `15–20 ms` per-category stagger (capped at `<= 100 ms` total) on Stage 4 only.

---

### 2. Object Constancy & Key Binding

- **Composite stable domain keys (never array index):**
  - Bind each category container (`<g>` or logical group) and its X-axis label to `category_id` (e.g., `cat_fasteners`).
  - Bind each individual bar mark to `${category_id}::${year}` (e.g., `cat_fasteners::2024`, `cat_fasteners::2025`).
  - Because grouped ↔ stacked preserves a true 1:1 mapping for the 12 surviving marks, the exact same keyed bar elements persist across all 4 stages; never reuse an exiting discontinued node for a surviving category.
- **Persistent identity cues:** Keep 2024 vs. 2025 fill color/pattern and category association attached to each keyed mark throughout every stage.
- **Common-fate grouping:** In Stage 4, translate the parent `category_id` group (`transform: translateX(...)`) so each category's 2024 bar, 2025 bar, stacked total label, and X-axis label move in lockstep as one entity.

---

### 3. Axis Ticks & Direct Value Labels

- **Zero baseline integrity:** Pin the Y-axis baseline strictly to `$0` in both states and on every intermediate frame. Never truncate the bar baseline during rescale.
- **Y-axis ticks & gridlines (Stage 2):**
  - Switch to clean round intervals matching the new domain (e.g., `$0, $2M, $4M, $6M, $8M` → `$0, $1M, $2M, $3M`, plus a clean top headroom tick if your chart design uses one).
  - Cross-fade replaced ticks cleanly (outgoing ticks fade out `120 ms` `ease-in`; incoming ticks fade in `150 ms` `ease-out`) while translating ticks along the updated scale so labels never stack or collide.
  - Keep the axis title/unit (`Revenue (USD)`) fixed in place.
- **Numeric honesty (`tabular-nums` & precision):**
  - Apply `font-variant-numeric: tabular-nums` to all Y-axis ticks and direct value labels so digits occupy fixed widths and never jitter horizontally.
  - Match the dataset's real rounding precision (`[e.g., $1.4M]`). Never animate numbers through invented intermediate decimals (no rolling counters).
- **Direct value labels across form change:**
  - **Stage 1:** Exiting categories' per-bar labels fade out with their bars.
  - **Stage 2:** Surviving per-bar labels track their bars' vertical resize (`y` updates only; displayed text does not change).
  - **Stage 3 (Grouped → Stacked):** Do **not** morph a 2024 or 2025 label into a combined total. Fade out the per-bar top labels (`120 ms`, `ease-in`) as the bars merge, and fade in the precomputed combined total label above each stack (`150 ms`, `ease-out`) as stacking finishes. (If interior segment labels are shown inside tall stacked segments, fade them in only where segment height clears the minimum legibility threshold.)
  - **Stage 4:** Each stack's total label (and any interior segment labels) stays pinned to its parent `category_id` group and translates horizontally in lockstep.
- **X-axis category labels:** Fade out with exiting bars in Stage 1, hold steady in Stages 2–3, and translate horizontally with their category groups in Stage 4.
- **Filter/sort UI badges:** Switch discrete state labels (e.g., `"Sorted: Descending"` / `"Filter: Active lines"`) cleanly upon click—never cross-fade or interpolate categorical states mid-flight.

---

### 4. Mid-Transition Interruption & Rapid Toggling

- **Never lock or disable the toggle** while a transition is running.
- **Cancel and retarget from live geometry:**
  - Immediately clear pending stage timeouts and active tweens/RAF loops.
  - Sample each keyed mark's *current* rendered `x`, `y`, `width`, `height`, and `opacity`, plus the *current* live Y-axis domain.
  - Animate smoothly from those live in-flight values toward the newly requested target state—never queue stale stages back-to-back and never snap back to the original starting state before reversing.
- **Collapse stages on rapid re-toggle:**
  - If the manager clicks the toggle again within `~300 ms` (or before Stage 2 completes), skip the multi-stage choreography and run a single brisk retarget (`250–350 ms`, `ease-out`) directly to the latest target state so repeated A/B toggling feels instantaneous rather than sluggish.
- **Recovering mid-exit marks:**
  - Do not unmount exiting nodes from the DOM/scene graph until Stage 1 finishes. If the manager toggles back while the 2 discontinued categories are mid-fade (e.g., `opacity: 0.4`), cancel their removal and fade/grow those exact keyed nodes back to `1.0` from their current state.
- **Assistive-technology announcement:**
  - Use a single debounced `aria-live="polite"` status region to announce only the final settled state once (e.g., `"Stacked bars, 6 active categories, sorted descending by total revenue, axis $0 to $3.1M"`). Never announce intermediate stages or cancelled clicks.

---

### 5. Reduced-Motion Behavior & Non-Motion Parity

When `@media (prefers-reduced-motion: reduce)` matches:

- **Instant accurate snap (`0 ms`):** Bypass all 4 stages, collapses, slides, and cross-fades. Render the final target state immediately—6 surviving stacked columns, sorted descending, Y-axis `$0` to `$3.1M`, updated ticks, and final direct value labels.
- **Zero blank or half-drawn frames:** No lingering opacity transitions, hidden labels, or partially rescaled axes.
- **Focus & state feedback:** Keep keyboard focus on the toggle button, update the active toggle/filter chip immediately, and fire the same debounced `aria-live="polite"` settled announcement.
- **Non-motion parity (all users):** Pair the chart with a concise plain-language takeaway (e.g., top category and active filter note) and an accessible underlying data table (visible, expandable, or downloadable) exposing exact 2024, 2025, and combined total values for all categories.

---

### 6. Pre-Ship QA Checklist

- **Rapid-toggle stress test:** Click the toggle 4–5 times rapidly mid-flight; verify no frozen controls, no stranded/duplicate DOM nodes for the 2 discontinued categories, no queued replay lag, and accurate final values.
- **Mid-flight frame check:** Scrub or slow-mo Stage 2 and Stage 3 to confirm `$0` baseline stays anchored, no tick or direct-label collisions occur, and `tabular-nums` prevents horizontal digit jitter.
- **Edge cases:** Verify ties in descending total use a deterministic secondary sort (e.g., alphabetical `category_id`), and check narrow viewports for clipped X-axis or stacked-total labels.
- **Reduced-motion pass:** Enable OS reduced motion and toggle both directions; confirm instant, accurate updates with zero residual fades or blank frames.
