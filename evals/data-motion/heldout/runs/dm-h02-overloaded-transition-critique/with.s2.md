*Assumptions: interactive web view for repeated operational analysis at Tamarack Telemetry; system `prefers-reduced-motion` must be honored.*

### Defects Ranked Worst-First

1. **Dropped zero baseline on bars (`$0–$640` → `$120–$210`)** *(Data honesty)*
   - **Why it misleads:** Bars encode value by length from zero. Truncating the y-axis at `$120` exaggerates differences between surviving regions (e.g., `$150` vs. `$180` reads as `2×` instead of `1.2×`), and rescaling simultaneously behind moving marks disguises a scale zoom as real data growth.
   - **Fix:** Keep bar axes anchored at `$0` (e.g., `$0–$220`). If a zoomed `$120–$210` window is genuinely required to inspect small differences, switch to a dot plot (never bars) and label the zoomed range explicitly. Update the axis in its own beat with cross-faded ticks so the scale change is unmistakable.

2. **DOM elements reused by array index instead of `region_id`** *(Broken object constancy)*
   - **Why it breaks tracking:** When four regions exit and two enter, index-based binding reassigns surviving regions to vacated slots—visually turning Region C into Region A with the wrong color and label, and making entering regions look like exiting regions that changed value.
   - **Fix:** Key every mark, direct label, and risk badge by a stable domain key (`region_id`, never array index). Keep each region's color and label attached to its mark, and give exits and entries distinct departing/arriving treatments.

3. **Bounce easing on quantitative marks and axes** *(Data honesty)*
   - **Why it misleads:** Overshoot/bounce curves briefly render bar heights, slice angles, and axis positions for values that never occurred in the dataset.
   - **Fix:** Remove bounce/elastic easing on all data marks and axes. Use `ease-in` for exits, `ease-out` for rescaling and entries, and `ease-in-out` for on-screen moves—zero overshoot.

4. **Risk badge cross-fading `Low` → `High` mid-transition** *(State contradiction)*
   - **Why it misleads:** Discrete categories have no halfway state. Cross-fading while the bar is only halfway through moving produces muddled text and briefly pairs a `High` badge with a mark that still reads as `Low`.
   - **Fix:** Never cross-fade categorical badges mid-flight. Swap the badge cleanly either at the exact numeric threshold crossing or once the value settles in its final state.

5. **Direct bar-to-pie shape morph** *(Meaningless intermediate geometry)*
   - **Why it breaks tracking:** Warping rectangles into circular wedges creates distorted intermediate areas that encode neither bar length nor wedge angle honestly, making values unreadable mid-flight. *(Also question whether the pie view is needed at all—sorted bars usually compare regional shares more accurately.)*
   - **Fix:** Do not morph bars into pie slices. If both views are required, use a short cross-fade (`150–300 ms` starting point, `ease-out`) between the bar chart and pie chart while preserving identical `region_id` colors and direct labels so identity carries across the view switch.

6. **Broken `prefers-reduced-motion: reduce` behavior** *(Accessibility)*
   - **Why it fails:** Removing only the subtle axis fade while keeping the large-area shape morph violates the user's reduced-motion setting and leaves the most disorienting motion intact.
   - **Fix:** Under `prefers-reduced-motion: reduce`, skip all morphs, slides, and staged sequences—snap immediately to the accurate final state (updated filter, axis/view, labels, and badges) with no blank frames. Pair the chart with a concise text takeaway and an accessible underlying data table, and announce settled filter/view changes once via a debounced `aria-live="polite"` region.

7. **Simultaneous 2.2-second sweep across all changes** *(Working-memory overload & sluggish pacing)*
   - **Why it breaks tracking:** Running exit, enter, axis rescale, and form change at once makes it impossible to tell which regions left, which arrived, and how much was scale vs. value change. At `2.2 s`, it is also too slow for interactive analysis (`600–1,500 ms` total is the upper starting range for staged interactive transitions).
   - **Fix:** Stage changes into `2–3` crisp beats totaling `~600–900 ms` (starting point) when staying in bars, or `~400–500 ms` total when switching to a pie view via cross-fade. Keep filter and view controls clickable during transitions: on a new click mid-flight, cancel pending timers, sample current visual positions/domain, and retarget smoothly (collapsing stages on rapid clicks).

8. **Headline totals rolling through four decimal places in a proportional font** *(False precision & jitter)*
   - **Why it misleads and hurts legibility:** Four decimal places (`142.3817`) fabricate precision beyond dollar/integer source data, and proportional sans-serif digits vary in width, causing the totals to jitter horizontally while ticking.
   - **Fix:** Set `font-variant-numeric: tabular-nums` on all numeric totals, labels, and axis ticks. Match the dataset's real rounding precision (e.g., whole dollars `$142`). For brisk transitions (`<= 400 ms`), update the headline totals cleanly at the settled state rather than rolling through unreadable intermediate frames.

---

### Recommended Replacement Spec (Starting Points)

**Option A — If the filter stays in bars** (keeps zero baseline; total `~640 ms`):

| Stage | Target & Key | Change (`from → to`) | Duration (start) | Easing | Interruption | Reduced motion |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Exit removed | 4 removed bars (`region_id`) | `opacity 1 → 0`, gentle collapse | `180 ms` | `ease-in` | Cancel & retarget | Instant remove |
| 2. Rescale axis | Y-axis (`tabular-nums`) + surviving bars (`region_id`) | `$0–$640 → $0–$220`, cross-fade ticks | `240 ms` | `ease-out` | Sample live domain | Instant final domain |
| 3. Enter new + settle | 2 new bars (`region_id`), headline totals (`tabular-nums`), risk badges | Fade/grow new bars; snap totals at source precision; swap badges at settled state | `220 ms` | `ease-out` | Cancel & retarget | Instant final state |

**Option B — If the click also switches from bars to pie** (no bar-to-pie morph; total `~430 ms`):

| Stage | Target & Key | Change (`from → to`) | Duration (start) | Easing | Interruption | Reduced motion |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Exit removed | 4 removed bars (`region_id`) | `opacity 1 → 0` | `180 ms` | `ease-in` | Cancel & retarget | Instant remove |
| 2. Cross-fade view | Bar container → Pie container (matching `region_id` colors + direct labels) | Cross-fade `opacity`; update `tabular-nums` totals at source precision; swap risk badges cleanly on settle | `250 ms` | `ease-out` | Cancel & retarget | Instant final pie |
