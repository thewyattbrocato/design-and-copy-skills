# Transition Specification: Barrowfield Supply Category-Revenue Chart

**Scope:** Single-interaction transition toggling **Grouped → Stacked** bars, applying the **Active Lines** filter (removing 2 discontinued categories), and switching sort order from **Alphabetical (A–Z) → Descending Total**.

| Dimension | Start State (A) | End State (B) |
| :--- | :--- | :--- |
| **Layout** | Grouped vertical bars (`2024` left, `2025` right) | Stacked vertical bars (`2024` bottom, `2025` top) |
| **Categories (X)** | 8 categories, alphabetical | 6 categories, descending combined total (`2024 + 2025`) |
| **Y-Axis Domain** | `$0` – `$8.4M` | `$0` – `$3.1M` |
| **Visible Marks** | 16 bar segments | 12 bar segments |

---

## 1. Exact Stage Order

Animating filter exit, x-axis reordering, bar stacking, and y-axis rescaling simultaneously breaks visual tracking and makes intermediate heights unreadable against a moving axis. Split the transition into **5 sequential stages** (~1,080 ms total):

| Stage | Window (ms) | Duration | What Changes | What Stays Fixed | Why This Position |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Exit & Clear Labels** | `0 – 160` | `160 ms` | Direct value labels fade out (`0–100 ms`). The 2 discontinued categories (4 bars + 2 x-axis labels) fade out in place (`opacity: 1 → 0`). | Remaining 6 categories' positions, bar widths, y-axis (`$0–$8.4M`). | Clears clutter first and explains *why* the y-axis will drop. Fading in place (not collapsing height) avoids implying revenue dropped to `$0`. |
| **2. Reorder X & Widen Slots** | `160 – 440` | `280 ms` | Remaining 6 category pairs slide horizontally to descending-total order; slot widths expand to fill the 6-column plot width. X-axis labels move in lockstep. | Grouped layout (`2024` beside `2025`), bar heights, y-axis (`$0–$8.4M`). | Moves each category as a cohesive pair before altering bar geometry. |
| **3. Stack (Grouped → Stacked)** | `440 – 740` | `300 ms` | **Beat 3a (`440–580 ms`):** `2025` bars lift vertically to `y = y_2024_top`.<br>**Beat 3b (`560–740 ms`):** `2024` and `2025` bars widen to full stacked width and align to the shared category center `x`. | Category x-order, **y-axis (`$0–$8.4M`)**, individual segment heights. | Holding the y-scale constant preserves segment height during stacking, so the manager sees `2025` physically stack onto `2024` without bars colliding through each other. |
| **4. Rescale Y-Axis** | `740 – 1000` | `260 ms` | Y-axis rescales from `$0–$8.4M` to `$0–$3.1M`. All 6 stacked bars grow proportionally upward from the `$0` baseline; ticks and gridlines update. | Stacked geometry, category x-order, `$0` baseline anchor. | Avoids a double-rescale (rescaling before stacking would require rescaling twice). |
| **5. Enter Value Labels** | `960 – 1080` | `120 ms` | New stacked total labels (and qualifying segment labels) fade in (`opacity: 0 → 1`) with a `4px` upward settle. | Everything else settled. | Slight `40 ms` overlap with Stage 4's deceleration tail keeps the finish crisp. |

### Reverse Transition (Stacked → Grouped + Restore 2 Lines + A–Z Sort)
Run the stages in **reverse order** so headroom exists before bars grow or enter:
1. **Fade out value labels** (`0–100 ms`)
2. **Rescale Y-axis** `$3.1M → $8.4M` (`100–360 ms`) — creates vertical headroom first
3. **Unstack (Stacked → Grouped)** (`360–660 ms`) — narrow and split horizontally first, then drop `2025` to the `$0` baseline
4. **Reorder X (Descending → A–Z) & narrow slots** to open gaps for the 2 restored categories (`660–940 ms`)
5. **Enter 2 restored categories & fade in grouped labels** (`920–1080 ms`)

---

## 2. Starting Durations & Easing

Treat these as **starting values** to tune against real data in the browser (if managers toggle rapidly during reviews, tighten Stages 2–4 by ~15%):

| Motion Type | Stages | Starting Duration | Easing Curve | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| **Label Exit** | Stage 1 | `100 ms` | `cubic-bezier(0.4, 0, 1, 1)` (ease-in) | Clears text quickly before geometry moves. |
| **Mark & Axis Exit** | Stage 1 | `160 ms` | `cubic-bezier(0.4, 0, 1, 1)` (ease-in) | Decisive exit without lingering ghosts. |
| **Spatial Transform** (reorder, lift, widen, y-rescale) | Stages 2, 3, 4 | `260 – 300 ms` | `cubic-bezier(0.4, 0, 0.2, 1)` (standard ease-in-out) | Smooth acceleration and clear deceleration so eyes lock onto final positions. |
| **Enter** (labels, restored bars) | Stage 5 (and reverse Stage 5) | `120 – 160 ms` | `cubic-bezier(0, 0, 0.2, 1)` (ease-out) | Quick arrival with a gentle settle. |

- **No spring overshoot / bounce:** Analytical bars represent exact dollar values; overshoot implies false peaks.
- **No per-category stagger:** Staggering 6 categories adds duration without aiding comparison and breaks the visual link between bar heights and the y-axis.

---

## 3. Object Constancy & Mark Matching

Marks must preserve identity across layout, filter, and sort changes so the DOM/canvas never swaps one category's bar for another:

- **Stable Composite Keys (never array index):**
  - Bar segment key: `${categoryId}::${year}` (e.g., `fasteners::2024`, `fasteners::2025`)
  - Category group & x-axis tick key: `${categoryId}`
- **Element Reuse:** The same `<rect>` (or canvas mark instance) stays mounted across Grouped and Stacked states. Only `x`, `y`, `width`, and `height` interpolate; `fill` / series color (`2024` vs. `2025`) remains constant.
- **Consistent Series Ordering:** Map left-to-right grouped order (`2024` left, `2025` right) to bottom-to-top stacked order (`2024` anchored at `$0`, `2025` stacked on top).
- **Exit Lifecycle:** Discontinued marks (`categoryId` not in active set) stay mounted through Stage 1 (`opacity: 1 → 0`, `pointer-events: none`), then unmount in the Stage 1 completion callback—unless restored by an interruption.

---

## 4. Axis Ticks, Gridlines & Direct Value Labels

### Y-Axis Ticks & Gridlines (Stage 4: `$8.4M → $3.1M`)
- **Pinned `$0` Baseline:** `$0` stays locked to the bottom plot edge throughout; never animate or detach the baseline.
- **Fixed Gutter Width:** Reserve a consistent left-axis margin (sized for the widest formatted label, e.g., `$8.5M` / `$3.0M`) so the plot area width never shifts mid-transition.
- **Keyed by Numeric Value:** Key ticks by exact dollar value (e.g., `0`, `1000000`, `2000000`, `3000000`):
  - **Persisting ticks** (e.g., `$1M`, `$2M`, `$3M`): translate smoothly from their old y-position to their new y-position alongside their horizontal gridlines.
  - **Exiting ticks** (`$4M`, `$6M`, `$8M`): translate upward along the interpolating scale while fading `opacity: 1 → 0`, clipped cleanly at the top plot boundary (`clip-path`).
  - **Entering ticks** (e.g., `$0.5M`, `$1.5M`, `$2.5M` if tick density increases): enter at their projected old-scale y-position and translate to their final y-position while fading `opacity: 0 → 1`.

### X-Axis Category Labels
- Keyed by `${categoryId}` and bound to the same `280 ms` transform as their bar groups in Stage 2.
- Discontinued category labels fade out in Stage 1 (`160 ms`).
- Pre-compute truncation/wrapping for the target 6-column slot width before Stage 2 starts so labels do not reflow mid-slide.

### Direct Value Labels
- **No Number Counting / Text Interpolation:** Never tween numeric strings frame-by-frame—the underlying revenue values are not changing.
- **Hide During Motion:** Fade all direct labels out at `0–100 ms` (`pointer-events: none`, `aria-hidden="true"`), and fade final labels in at `960–1080 ms`.
- **Mode-Specific Placement:**
  - *Grouped:* Individual year value above each bar (`$1.2M`, `$1.4M`).
  - *Stacked:* **Combined category total** above each stacked bar (reinforcing the descending-total sort). Render inside-segment values only if a segment's rendered height is `>= 22px` and contrast passes WCAG AA; otherwise expose exact `2024` / `2025` breakdown via hover/focus tooltip.

---

## 5. Mid-Transition Interruption (Re-Clicking the Toggle)

Never disable the toggle button or queue a second full animation behind the first.

1. **Immediate State Commit & Cancellation:**
   - Update UI controls (toggle state, filter chip, sort pill) synchronously on click.
   - Increment a monotonic `transitionId` and cancel all active tweens/timers (`selection.interrupt()` in D3, `animation.cancel()` in WAAPI, or `AbortController` in custom RAF loops).
   - Dismiss any open hover tooltip.
2. **Capture Live Frame (No Snap-Back):**
   - Read every mark's current rendered `{ x, y, width, height, opacity }` and the current interpolated y-domain directly from the active frame.
3. **Retarget Strategy by Stage:**
   - **Interrupted during Stage 1 (`0–160 ms`, before any layout/axis change):** Reverse locally—fade the 2 exiting categories back to `opacity: 1` and restore direct value labels (`140 ms`, ease-out). No other stages need to run.
   - **Interrupted during Stages 2–4 (`160–1000 ms`):** Do *not* replay all 5 stages in reverse. Re-mount any already-unmounted discontinued categories at `opacity: 0` in their target x-slots, and run a **single collapsed convergence transition (`280 ms`, `cubic-bezier(0, 0, 0.2, 1)`)** interpolating all marks, axes, and opacities directly from their live frame to the latest target state, followed by a `100 ms` label fade-in. This keeps rapid double-toggles feeling responsive and prevents choreography pileups.

---

## 6. Reduced-Motion Behavior (`prefers-reduced-motion: reduce`)

Detect via `window.matchMedia('(prefers-reduced-motion: reduce)')` (subscribe to `change` events so OS toggles apply live, and honor any app-level reduced-motion setting):

- **Zero Spatial Motion:** Disable all `x`, `y`, `width`, `height`, and axis-tick translation animations. Snap bar geometries, x-axis order, and y-axis domain (`$0–$8.4M` → `$0–$3.1M`) immediately (`0 ms`).
- **Gentle Opacity Crossfade Only:** Apply a single `120 ms` linear opacity crossfade (`opacity: 0.15 → 1`) on the updated bar layer and direct value labels so the state change registers visually without vestibular movement (or `0 ms` instant swap if the user's app setting disables all transitions).
- **Non-Motion State Confirmation:**
  - Keep filter chip (`2 discontinued hidden`), sort indicator (`Total ↓`), and mode toggle (`Stacked`) visibly updated immediately.
  - Announce the update in a visually hidden `aria-live="polite"` region (beneficial in both standard and reduced-motion modes):
    > *"Category revenue chart updated: stacked bars for 6 categories, sorted by descending total, y-axis $0 to $3.1M, 2 discontinued lines hidden."*

---

## 7. Frontend QA Checklist

- [ ] **Object constancy check:** Slow transitions to `0.25x` and verify each surviving category's `2024` and `2025` `<rect>` elements keep the same DOM identity from start to finish.
- [ ] **No overlap during Stage 3:** Confirm `2025` clears `2024`'s top edge before sliding horizontally onto it.
- [ ] **Rapid-click stress test:** Click the toggle 5 times in 1 second—verify zero orphaned exiting bars, no stuck `opacity: 0` labels, and exact match with final state.
- [ ] **Clip-path & gutter check:** Confirm exiting y-ticks (`$4M`–`$8M`) clip cleanly at the top plot edge and left axis gutter never shifts horizontally.
- [ ] **Reduced-motion verification:** Enable `prefers-reduced-motion: reduce` in DevTools and verify zero spatial movement plus clean `aria-live` announcement.
