*Assumptions: Interactive web chart inside a frequent-use operational dashboard; `2024` sits as the bottom stacked segment and `2025` stacks directly above it; all durations and gaps below are **starting points** to tune in implementation. Initial page load and tab switches use **0 ms** entrance animation (render true values immediately; no grow-from-bottom or count-ups).*

---

## 1. Stage Order, Starting Durations, and Easing

Because this single toggle combines four independent changes (filtering, y-axis rescaling, grouped-to-stacked form change, and x-axis reordering), run them in **4 crisp sequential stages** totaling **~1,140 ms** (within the `600–1,500 ms` budget for multi-dimensional interactive transitions). Zero bounce, overshoot, or elastic easing on any bar, axis, or label.

| Stage | Trigger | Target & Key | Visual Change (`from → to`) | Duration (start) | Easing | Post-stage gap |
| --- | --- | --- | --- | --- | --- | --- |
| **1. Exit removed lines** | Toggle click | 2 discontinued categories (`category_id`, 4 bar marks + labels) | `opacity: 1 → 0`, collapse `height` toward `$0` baseline | `180 ms` | `ease-in` | `40 ms` |
| **2. Rescale y-axis** | After Stage 1 | Y-axis ticks/grid + 6 surviving grouped pairs (`category_id::year`) | Y-domain `$0–$8.4M → $0–$3.1M` (`$0` locked); surviving bars grow vertically in place | `240 ms` | `ease-out` | `40 ms` |
| **3. Stack grouped bars** | After Stage 2 | 6 surviving pairs (`category_id::year`) | `2025` bars lift to `y = v2024`; `2024` + `2025` slide to category center and widen to full stacked column width | `280 ms` | `ease-in-out` | `40 ms` |
| **4. Reorder descending** | After Stage 3 | 6 unified category groups (`category_id`) | `translateX` from alphabetical slot → descending combined-total slot (`2024 + 2025`) | `320 ms` | `ease-in-out` | `0 ms` |

**Why this exact order:**
1. **Exit before rescale:** Viewers see *which* two categories dropped out, explaining why the peak is about to shrink.
2. **Rescale before stack/sort:** Surviving bars stay in their exact alphabetical slots and grouped form while the y-axis ticks update, so taller bars clearly read as a scale zoom rather than sudden revenue growth.
3. **Stack before sort:** Uniting each category's `2024` and `2025` bars in place makes the combined total visible first, so the subsequent descending sort makes immediate visual sense—and both segments then travel together under **common fate** as one column.
4. **Stagger:** Default to **no stagger** (`0 ms`) so all surviving bars share one honest instant. If crossing paths during Stage 4 feel tangled in QA, allow at most a subtle `15–20 ms` per-category wave (capped at `100 ms` total).

**Reverse transition (stacked + filtered + descending → grouped + unfiltered + alphabetical):**
Because restoring the 2 discontinued lines *expands* the y-axis back to `$8.4M`, rescale first to open headroom before entering the returning bars (~`800 ms` total):
1. **Rescale y-axis** (`$0–$3.1M → $0–$8.4M`, `220 ms`, `ease-out`, `40 ms` gap): shrink surviving stacked bars in place.
2. **Unstack & reorder** (`300 ms`, `ease-in-out`, `40 ms` gap): split `2024` and `2025` back to `$0`-anchored side-by-side bars while sliding the 6 surviving categories into their alphabetical slots (leaving 2 open slots).
3. **Enter restored categories** (`200 ms`, `ease-out`): fade in (`opacity: 0 → 1`) and grow the 2 restored categories from the `$0` baseline into their open slots.

---

## 2. Object Constancy & Key Binding

- **Never bind by array index.** Removing 2 of 8 categories by index would make surviving bars morph into neighboring categories' identities.
- **Composite mark key:** Bind every bar `<rect>` (or canvas entity) to `${category_id}::${year}` (e.g., `fasteners::2024`, `fasteners::2025`). Because grouped and stacked views have a true 1:1 segment mapping, every surviving bar keeps its exact DOM/scene identity from start to finish.
- **Category container key:** Wrap each category's bars, x-axis label, and total label in a group keyed by `${category_id}` so Stage 4 moves the entire category as a single rigid unit via GPU-composited `transform: translateX(...)`.
- **Identity cues travel with marks:** Series fill color (and any pattern/hatching) remains permanently bound to `year`; category labels remain attached to their category center throughout Stage 4.

---

## 3. Axis Ticks & Direct Value Labels

### Y-Axis & Ticks
- **Zero baseline locked:** Keep the y-axis anchored strictly at `$0` across every frame—never truncate the baseline or switch bars to a log scale.
- **Clean tick cross-fade (Stage 2):** Compute clean round ticks for the target domain (e.g., `$0, $2M, $4M, $6M, $8M` → `$0, $1M, $2M, $3M`, with headroom to `$3.1M`). Cross-fade departing ticks out (`140 ms`, `ease-in`) and entering ticks in (`180 ms`, `ease-out`) while moving any shared ticks (`$0`, `$2M`) smoothly along the y-axis so tick labels never pile up or collide.
- **Tabular numerals:** Apply `font-variant-numeric: tabular-nums` to all axis ticks and direct value labels so digits occupy fixed horizontal widths and never jitter sideways.

### X-Axis Category Labels
- Keyed by `${category_id}`.
- Exiting categories' labels fade out in Stage 1 (`180 ms`, `ease-in`).
- Surviving labels stay pinned to their category's x-center and slide horizontally in lockstep with their stacked bars during Stage 4 (`320 ms`, `ease-in-out`).

### Direct Value Labels
- **No fake interpolation or count-ups:** Match the dataset's source precision (e.g., `$1.4M` or `$420K`). Never animate text through invented intermediate decimals or count up from `$0`.
- **Stage 1 (Exit):** Exiting bars' direct labels fade out with their bars.
- **Stage 2 (Rescale):** Surviving bars' values have **not** changed—keep their numeric text completely static while their `y` position rides smoothly with the top of each growing bar. This reinforces that only the axis scale changed.
- **Stage 3 (Stack):**
  - Transition individual `2024`/`2025` top-of-bar labels either into centered inside-segment labels (only when a segment's rendered height is `>= 20 px` with accessible contrast) or fade them out (`120 ms`, `ease-in`).
  - Fade in the new **combined stacked total label** (`2024 + 2025`, formatted with `tabular-nums` at source precision) anchored above the stacked bar top (`150 ms`, `ease-out`) as the stack settles. Do not roll or interpolate the total from the `2024` value up to the combined sum.
- **Stage 4 (Reorder):** Each category's stacked total label (and any visible inside-segment labels) travels rigidly with its `${category_id}` group.

---

## 4. Mid-Transition Interruption & Rapid Toggling

- **Never lock controls:** The grouped/stacked + saved-filter toggle remains clickable at every millisecond of the transition.
- **Cancel and retarget from live state:** If the manager clicks again mid-flight:
  1. Immediately cancel all pending stage timers/promises and active tweens.
  2. Sample every mark's **current interpolated geometry** (`x`, `y`, `width`, `height`, `opacity`) and the **current live y-axis domain**.
  3. Retarget smoothly from those live values toward the newest target state—never snap back to the pre-click origin and never queue stale transitions back-to-back.
- **Rapid double-toggle collapse:** If a second click arrives within `~300 ms` of the first (e.g., toggling back and forth to compare views), bypass the 4-stage sequence and run a single brisk direct transition (`240 ms`, `ease-out`) straight from the current live state to the final target geometry and domain.
- **Debounced status announcement:** Announce the settled chart state **once** via an `aria-live="polite"` region after the final stage completes (e.g., *"Showing 6 hardware categories, stacked 2024 and 2025 revenue, sorted descending by total, y-axis $0 to $3.1M"*). Cancel any pending announcement on interruption so intermediate stages are never read aloud.

---

## 5. Reduced-Motion Behavior (`prefers-reduced-motion: reduce`)

- **Instant accurate snap (`0 ms`):** Skip all 4 stages, axis fades, slides, and height morphs. Render the exact final state immediately: 6 surviving categories, stacked `2024` + `2025` columns, `$0–$3.1M` y-axis with final ticks, descending total order, and final direct value labels.
- **No blank or partial frames:** Ensure the DOM/canvas swaps atomically in one frame with zero residual opacity fades, pulsing, or half-drawn bars.
- **Focus & status parity:** Preserve keyboard focus on the toggle control and fire the same single `aria-live="polite"` settled-state announcement.
- **Non-motion parity:** Pair the chart with a concise plain-language takeaway line (or active-filter summary) and an accessible underlying data table (inline or expandable) so exact comparisons never depend on watching the transition.

---

## 6. Pre-Ship QA Checks

- **Rapid click stress test:** Click the toggle rapidly during Stages 1, 2, 3, and 4; verify no frozen bars, orphaned exiting nodes, stuck axis domains, or queued replay loops.
- **Mid-transition frame check:** Pause during Stage 2 and Stage 3 to confirm the `$0` baseline never shifts, tick labels never collide, and direct value labels stay static during rescaling with `tabular-nums`.
- **Edge cases:** Verify ties in combined total preserve a deterministic secondary order (alphabetical), small stacked segments hide internal labels cleanly when `< 20 px`, and narrow viewports do not clip x-axis category names.
- **Reduced motion check:** Enable OS reduced motion and toggle back and forth repeatedly; confirm `0 ms` accurate snaps and clean screen-reader announcements.
