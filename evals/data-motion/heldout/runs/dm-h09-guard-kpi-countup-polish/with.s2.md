**No—do not build either entrance animation.** On a repeated-use operational dashboard, rendering true values and complete charts immediately *is* the polish. Both requests add latency, cause visual fatigue, and temporarily display false data on every glance.

*(Assuming an interactive web dashboard used by frequent operational readers, honoring system reduced-motion settings.)*

---

### 1. Why to say no (and the cost math for shift leads)

* **Direct time tax:** At 30–50 opens or tab switches per shift, a 1.8-second KPI roll forces each shift lead to wait **54 to 90 seconds per shift** (4.5 to 7.5 minutes per 5-shift week, per person) just for numbers to settle—assuming the 1.2-second chart entrances run in parallel. If the charts and KPIs are staggered, that climbs to **90–150 seconds per shift**.
* **Data honesty hazard:** Starting **Late Shipments** and **Open Exceptions** at `0` on every tab switch means the screen actively shows a reassuringly false `0` (and mid-count intermediate numbers that never happened) for nearly two seconds before revealing a real incident.
* **Glanceability loss:** Warehouse leads tab back to check one number or spot a spike in under a second. A 1.2-second grow-from-bottom sweep makes all four summary charts unreadable during the exact window they are scanning them, and repeated motion across 10 widgets every few minutes causes visual fatigue.

**How to frame the pushback to the VP:** Frame "polish" around *speed, stability, and responsive feedback*—instant first paint, zero layout shift (`tabular-nums`), and crisp transitions when operators actually change a filter or when live numbers update.

---

### 2. Where motion *does* make sense on this screen

Motion earns its keep when it corresponds to a real change the operator needs to track. Use these concrete starting points:

#### A. User-triggered view changes (filters, date ranges, warehouse/zone switches, sorting)
* **Timing & easing:** Keep transitions brisk and interruptible—roughly **200–700 ms** for a single-dimension change (e.g., pure sort or filter with unchanged axis bounds), or **600–1,500 ms** total when staged across multiple changes. Use `ease-out` for enters/rescales, `ease-in` for exits, and `ease-in-out` for reorders—**zero bounce or overshoot** (overshoot briefly draws values that never occurred).
* **Stage multi-dimensional changes:** If a filter removes items, changes the y-axis scale, and reorders bars, split into 2–3 sequential stages (**exit removed marks → rescale axis → reorder surviving marks → enter new marks**; if new items *expand* the axis, rescale first so they don't clip). That keeps a tighter y-axis from looking like sudden growth.
* **Identity & honesty:**
  * Bind every chart mark to a **stable domain key** (e.g., `zone_id`, `carrier_id`), never array index, so marks don't swap identities.
  * Keep bar and area baselines anchored at **zero**.
  * If switching between incompatible forms or aggregation levels (no 1:1 mark mapping), skip morphing and use a **150–300 ms cross-fade** or instant cut.
  * Format all KPIs, ticks, and labels with `font-variant-numeric: tabular-nums` and match source precision (no sideways digit jitter, no invented intermediate decimals).
  * **Never lock controls:** Rapid clicks must cancel in-flight stages and retarget smoothly from the current visual state.

#### B. Live data updates / polling
* **Update in place, never from zero:** For rolling time-series charts, append only the new point/segment and shift the window; for summary bars, smoothly transition only the changed bar lengths (**200–400 ms**, `ease-out`, zero bounce).
* **KPI cards on live updates:** Swap the number in place (no rolling count-up). When a value shifts beyond a noise deadband (e.g., `~1–2%` or ≥1 meaningful unit), apply a calm **transient highlight**—a soft background tint or subtle outline that fades out over **800–1,200 ms**—and reserve stronger warning styling strictly for breached operational thresholds (paired with text/icon cues, not color alone).
* **Kill fake "alive" motion:** No continuous pulsing dots or glowing borders. Show **one** quiet status indicator (`Live` / `Paused` / `Reconnecting`) plus a `tabular-nums` timestamp (`Updated 14:22:10`).
* **Stabilize axes & handle late data:** Keep `~15–25%` headroom above peaks with **hysteresis** (expand promptly when needed; shrink only after 3–5 consecutive polls stay comfortably below, e.g., `< 60%` of axis max). If late warehouse telemetry revises an earlier bucket, visibly mark it (`Revised` badge/ring + tooltip) rather than silently snapping history.
* **Pause control:** Any auto-updating visual running longer than **~5 seconds** should expose a keyboard-accessible **Pause / Resume** control.

---

### 3. Reduced-motion behavior (`prefers-reduced-motion: reduce`)

Treat motion as an optional layer on top of a complete, accurate view:
* **Initial load & tab switches:** Already instant for everyone (zero entrance animation).
* **Filters, sorts, and rescales:** Skip all staged sequences, slides, and morphs—snap immediately to the accurate final state with updated axes, ticks, and direct labels. Never leave charts blank, half-drawn, or mid-fade.
* **Live updates:** Swap updated KPI figures and chart values quietly in place (no sliding sweeps or pulsing), keeping `tabular-nums`, the last-updated timestamp, threshold badges, and late-revision markers intact.
* **Accessibility parity:** Keep focus outlines visible, announce user-triggered filter/sort outcomes once via a debounced `aria-live="polite"` region (never on every poll tick), and maintain an accessible underlying data table or text summary alongside the charts.
