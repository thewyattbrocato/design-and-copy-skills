*Assumptions: Interactive web analytics view used frequently by regional managers (no entrance animation on initial load or tab switches); honors system `prefers-reduced-motion`.*

---

## 1. Stage Order, Starting Durations, and Easing

All durations below are **starting points**—tune slightly faster if managers toggle this view repeatedly. Use **zero bounce, overshoot, or elastic easing** on any bar, label, or axis.

### Forward transition (Grouped, 8 categories, alphabetical, `$0–$8.4M` → Stacked, 6 categories, descending total, `$0–$3.1M`)

Separate the four changes into **4 short sequential stages (~1,140 ms total)** with `40 ms` breathing beats so only one analytical dimension shifts per beat. Stacking happens *before* sorting so each category's 2024 + 2025 segments merge into one rigid unit before sliding horizontally, and viewers see the stacked totals that drive the new rank order.

| Stage | Trigger | Target & Key | Visual Change (`from → to`) | Duration (start) | Easing | Hold / Beat | Interruption | Reduced Motion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **1. Exit discontinued lines** | Toggle + filter click | 4 bars (`(category_id, fiscal_year)`), their x-labels & value labels | `opacity: 1 → 0`, slight collapse toward `$0` baseline (`scaleY: 1 → 0.85`); surviving 6 categories stay still on `$0–$8.4M` | `180 ms` | `ease-in` | `40 ms` | Cancel & retarget from live `opacity`/`height` | Instant remove (`0 ms`) |
| **2. Rescale y-axis** | After Stage 1 | Y-axis ticks + 12 surviving grouped bars | Y-domain `$0–$8.4M → $0–$3.1M` (`$0` locked); surviving bars grow in place to match new scale | `260 ms` | `ease-out` | `40 ms` | Sample live y-domain & heights | Instant `$0–$3.1M` domain |
| **3. Stack in place** | After Stage 2 | 12 surviving bars (`(category_id, fiscal_year)`) | `2025` bar translates vertically onto top of `2024` bar; both merge horizontally (`x` and `width`) into one category column inside their current alphabetical slot | `260 ms` | `ease-in-out` | `40 ms` | Retarget from current `x, y, width` | Instant stacked geometry |
| **4. Sort descending** | After Stage 3 | 6 stacked category groups (`category_id`) + x-labels + total labels | Each 2024+2025 column slides horizontally as one unit from alphabetical slot → descending-total slot | `320 ms` | `ease-in-out` | — | Retarget from current `x` | Instant sorted slots |

### Reverse transition (Stacked, 6 categories, descending, `$0–$3.1M` → Grouped, 8 categories, alphabetical, `$0–$8.4M`)

When toggling back, **expand the y-axis first** so the 2 returning discontinued categories have visible headroom and never clip or fly off-screen:

1. **Rescale y-axis up** (`$0–$3.1M → $0–$8.4M`, `240 ms`, `ease-out`, `40 ms` beat): shrink surviving stacked bars first to open space.
2. **Unstack in place** (`240 ms`, `ease-in-out`, `40 ms` beat): split 2024 and 2025 segments back to side-by-side grouped bars anchored at `$0`.
3. **Sort alphabetical & open slots** (`300 ms`, `ease-in-out`, `40 ms` beat): slide the 6 surviving pairs to their alphabetical slots, opening gaps for the 2 returning categories.
4. **Enter 2 discontinued categories** (`220 ms`, `ease-out`): fade in (`opacity: 0 → 1`) and grow up from the `$0` baseline. *(Total: ~1,120 ms starting point.)*

---

## 2. Object Constancy and Key Binding

- **Composite bar key:** Bind every bar mark to `(category_id, fiscal_year)` (e.g., `cat_fasteners:2024`, `cat_fasteners:2025`)—**never** by array index. If array index is used, removing 2 categories will cause surviving bars to morph into the wrong categories and swap colors.
- **Category group key:** Bind category containers, x-axis labels, and stacked total labels to `category_id`.
- **Attached identity cues:** Series color/pattern (2024 vs. 2025), tooltip data, and labels remain bound to their keyed elements across all four stages.
- **Common-fate grouping:**
  - In Stage 3, each category's 2024 and 2025 marks move together inside their own slot so they read as parts of one category.
  - In Stage 4, the stacked 2024+2025 column, its x-axis category label, and its stacked total label translate horizontally with identical duration and easing.
  - **No stagger by default** so all 6 categories share one honest comparison instant (if crossing paths feel busy in QA, cap optional stagger at `15–20 ms` per category, `<= 100 ms` total).

---

## 3. Axis Ticks and Direct Value Labels

- **Zero baseline locked:** Keep the y-axis anchored at `$0` in every frame of every stage. Never truncate the baseline.
- **Y-axis ticks (`$0–$8.4M → $0–$3.1M`):**
  - Update during Stage 2 only, synchronized with the bar height rescale so taller bars unmistakably read as a zoomed scale rather than revenue growth.
  - Pin `$0` in place. Any tick value shared by both scales (e.g., `$2M`) slides smoothly to its new y-coordinate; retiring ticks (e.g., `$4M, $6M, $8M`) fade out (`120 ms`, `ease-in`) while new ticks (e.g., `$1M, $3M`) fade in (`160 ms`, `ease-out`) so labels never collide or pile up.
  - Format all tick labels with `font-variant-numeric: tabular-nums`.
- **Direct value labels:**
  - Apply `font-variant-numeric: tabular-nums` and match the dataset's true rounding precision (e.g., `$1.2M`—never animate through invented intermediate decimals like `$1.2847M`, and never run rolling count-ups from zero).
  - **Grouped labels (2024 / 2025):** Track their keyed bar tops through Stage 2. At the start of Stage 3 (stacking), fade out top-of-bar grouped labels (`100 ms`, `ease-in`) so they never float over a stacked segment. Only render centered inside-segment labels after Stage 3 if a segment meets minimum height and contrast thresholds.
  - **Stacked total labels:** Fade in (`150 ms`, `ease-out`) above each stacked column once Stage 3 settles (or upon Stage 4 completion), displaying the exact settled `2024 + 2025` total.
  - **X-axis category labels:** Fade out with their bars in Stage 1, stay anchored during Stages 2–3, and translate horizontally in lockstep with their stacked columns in Stage 4.

---

## 4. Mid-Transition Interruption (Re-clicking the Toggle)

- **Never lock or disable controls:** The toggle and filter controls stay clickable throughout every stage.
- **Cancel and retarget from live state:** On a mid-flight click, immediately cancel all pending stage timers, sample each keyed mark's current rendered state (`x`, `y`, `width`, `height`, `opacity`) and the current interpolated y-domain (`[0, liveMax]`), and transition smoothly from there to the newest target. Never queue stale animations back-to-back and never snap back to the original start state before reversing.
- **Stage-specific retargeting:**
  - *Clicked during Stage 1 (exit in progress):* Reverse the 2 discontinued categories back to `opacity: 1` and full height (`150 ms`, `ease-out`); skip Stages 2–4 entirely since the axis, stack, and sort haven't moved yet.
  - *Clicked during Stage 2 (mid-rescale, e.g., live axis at `$5.6M`):* Retarget y-axis from `$5.6M → $8.4M` (`200 ms`, `ease-out`), then enter the 2 discontinued categories (`180 ms`, `ease-out`).
  - *Clicked during Stage 3 or 4 (mid-stack or mid-sort):* Run the reverse sequence starting from the sampled live `x, y, width, height` and live y-domain (`expand axis → unstack → restore alphabetical → enter discontinued categories`).
- **Rapid double-toggle (`<= 300 ms` apart):** Collapse intermediate stages and retarget directly to the final state in a single short beat (`200–250 ms`, `ease-out`) so rapid exploration feels responsive rather than sluggish.
- **Screen-reader announcements:** Debounce and announce only the **settled** view once via `aria-live="polite"` (e.g., `"Showing 6 hardware categories, stacked 2024 and 2025 revenue, sorted descending, y-axis $0 to $3.1M."`)—never announce intermediate stages or canceled transitions.

---

## 5. Reduced-Motion Behavior (`prefers-reduced-motion: reduce`)

- **Instant accurate snap:** Bypass all 4 stages, timers, fades, slides, and morphs (`0 ms`). On the next paint, render the exact final state: 6 surviving categories, stacked 2024 + 2025 bars, sorted descending by total, y-axis `$0` to `$3.1M` with final ticks, and final direct total labels. No blank frames, no half-faded bars, and no residual morphing.
- **State and focus continuity:** Keep keyboard focus on the toggle control, update active filter/view indicators immediately, and emit the same single `aria-live="polite"` settled announcement.
- **Non-motion parity:** Pair the chart with a concise plain-language takeaway (e.g., active filter scope and top category) and an accessible underlying data table (expandable or adjacent) containing exact 2024, 2025, and total revenue per category so no value depends on motion.

---

## 6. Quick Frontend QA Checks

- Prefer GPU-composited `transform`/`opacity` or batched SVG/Canvas geometry updates over layout-triggering CSS properties.
- Test clicking the toggle mid-flight during **every** stage (1, 2, 3, and 4) plus rapid double-clicks; verify no stranded bars, frozen controls, or stale queued jumps.
- Test edge cases: ties in descending total (use stable secondary alphabetical tie-breaker), 0-value 2024 or 2025 segments, and `prefers-reduced-motion: reduce` toggled on/off.
