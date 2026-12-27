**Recommendation: Do not build either animation.**

On a daily warehouse operations dashboard opened or tabbed into 30–50 times per shift, both the 1.8 s KPI count-up from 0 and the 1.2 s grow-from-bottom chart entrance degrade speed, trust, and accuracy. Render true values and full charts in `0 ms` on every load and tab switch.

---

### 1. Why to push back (and the cost math)

* **It briefly lies about operational state.** Nothing reset to `0` when a shift lead switched tabs. Starting **Late Shipments** or **Open Exceptions** at `0` displays a false "all clear" for nearly two seconds before revealing active incidents.
* **It taxes attention on a tool built for scanning.** Six counters rolling in parallel plus four charts rising from the bottom pull eyes away from the one number that actually needs action—and risk horizontal digit jitter or fake intermediate decimals (e.g., `3.42` open exceptions).
* **The wait-time math adds up fast:**
  * **Per view:** `1.8 s` forced wait for the KPI cards to reach truth (assuming the `1.2 s` chart entrance runs in parallel; longer if staggered).
  * **Per shift lead, per shift (30–50 views):** `54–90 seconds` (`~1–1.5 min`) of pure dead time staring at fake numbers that were already loaded.
  * **Per shift lead, per year (~250 shifts):** `~3.8–6.25 hours/year` wasted waiting on decorative motion.
  * **Across a 10-person ops/engineering team:** `~38–62.5 hours/year` of direct wait time—not counting the context-switch friction of alt-tabbing back from a WMS or ticket queue and having to pause before reading a single metric.

---

### 2. Where motion *does* make sense on this screen

Use motion only when it maps directly to a real change the user triggered or a real shift in warehouse data—never on initial load or tab return. (All timings below are starting points.)

#### A. Initial load & tab switches
* **`0 ms` entrance.** Render exact KPI numbers immediately using `font-variant-numeric: tabular-nums` and exact source precision. Render all 4 summary charts at their true values immediately with zero baselines on bars and areas.

#### B. User-triggered filter, sort, or shift-window changes
Motion helps shift leads preserve context when they actively change a view (e.g., filtering by dock zone or sorting exceptions):
* **Bind by stable domain key** (e.g., `dock_id`, `zone_id`), never array index, so a bar never morphs into a different entity.
* **Zero bounce or overshoot** on quantitative marks or axes (overshoot briefly displays values that never happened). Keep bar/area baselines anchored at `0`.
* **Single-dimension change** (pure sort, or filter where the axis scale does not change): `200–450 ms` (`ease-in-out` for reordering; `150–280 ms` `ease-in`/`ease-out` for exiting/entering marks).
* **Multi-dimensional change** (e.g., filtering out a high-volume zone *and* shrinking the y-axis *and* re-sorting): stage into 2–3 crisp beats (`~600–1,000 ms` total) so an axis rescale never disguises itself as data growth:
  1. **Exit removed marks:** `150–220 ms`, `ease-in`.
  2. **Rescale axis + surviving marks together:** `200–300 ms`, `ease-out` (if new items *expand* the axis, rescale first to make room, then enter).
  3. **Reorder surviving marks:** `250–350 ms`, `ease-in-out`.
* **KPI cards on filter change:** Update the number immediately (no rolling count-up from 0 or through invented decimals) with `tabular-nums`.
* **Interruptible:** Never lock filter or tab controls during a transition; rapid clicks must cancel remaining stages and retarget smoothly from the current visual state.

#### C. Real live data updates / polling
* **Update in place—never redraw from zero.** On rolling time-series charts, slide/append only the new bucket; on summary bars, transition only changed bar lengths (`200–400 ms`, `ease-out`, zero bounce).
* **Calm change cue instead of pulsing.** Skip "live" pulsing borders or glowing dots. Show one quiet status label (`Live` / `Paused` / `Reconnecting`) plus a `tabular-nums` timestamp (`Updated 14:22:10`).
* **Highlight real shifts, ignore noise.** Set a noise deadband (ignore `< 1–2%` jitter) and apply a brief, calm background tint or outline fade (`~800–1,200 ms`) only when a KPI or bar shifts meaningfully. Reserve high-contrast alert styling (paired with an icon/text label, never color alone) strictly for breached operational thresholds.
* **Stabilize live axes & mark late telemetry.** Add `~15–25%` y-axis headroom with hysteresis (expand promptly on spikes; shrink only after `3–5` consecutive polls stay below `~60%` of the current max). If late warehouse scans revise an earlier time bucket, mark that point visibly (e.g., `Revised` badge/tooltip) rather than silently altering history.
* **Pause control:** If live updates auto-advance over periods longer than `~5 s`, provide a keyboard-accessible **Pause / Resume** toggle.

---

### 3. Reduced-motion & accessibility behavior

Under `prefers-reduced-motion: reduce`:
* **Load and tab switches:** Already `0 ms`—identical instant state.
* **Filter, sort, and view changes:** Skip all staged slides, fades, and morphs; snap immediately to the accurate final state with updated axes, ticks, and direct labels (never leave charts blank or mid-draw).
* **Live updates:** Swap updated `tabular-nums` values and chart marks quietly in place while keeping the last-updated timestamp, threshold alerts, and late-revision markers intact.
* **Screen readers & lookup parity:** Announce settled user-triggered filter/sort changes once via a debounced `aria-live="polite"` region (never on every background poll), and keep an accessible underlying table/export for exact values.

---

### Practical way to reply to the VP

Acknowledge the goal—making the dashboard feel crisp and modern—and redirect the polish budget to where shift leads will actually feel it: **instant `0 ms` load/tab-switch rendering** (saving ~1–1.5 min per shift lead per shift and avoiding false-zero incident reads), **crisp `tabular-nums` typography**, **calm threshold highlights when a real metric moves**, and **fast, keyed filter transitions** when an engineer actively slices the data.
