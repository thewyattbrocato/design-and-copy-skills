*Assumption: Interactive web dashboard for frequent-use Tamarack Telemetry analysts, honoring system `prefers-reduced-motion`, with whole-dollar source precision (`[unit: USD]`).*

### Ranked Defects (Worst-First)

1. **Dropping the zero baseline on bars (`$0–$640` → `$120–$210`)**
   - **Why it misleads:** Bars encode value by length from zero. Truncating the baseline to `$120` exaggerates modest differences into dramatic visual ratios, and doing it while marks move disguises an axis zoom as real data growth or shrinkage.
   - **Fix:** Keep the bar y-axis anchored at `$0` (e.g., `$0–$210` or `$0–$220`). If zooming into `$120–$210` is genuinely required to compare tight values, switch the mark form from bars to a dot plot and label the truncated axis explicitly.

2. **Binding DOM elements by array index instead of `region_id`**
   - **Why it breaks tracking:** When four regions exit and two enter, index reuse forces surviving and incoming regions to hijack the DOM nodes of departed regions. One region visibly turns into a different region, destroying object constancy.
   - **Fix:** Bind every mark, direct label, and badge to a stable domain key (`region_id`). Keep color and label attached to that key so departing regions exit cleanly, surviving regions keep their identity, and new regions enter distinctly.

3. **Morphing bars straight into pie slices**
   - **Why it misleads and breaks tracking:** Warping rectangles into circular wedges produces meaningless intermediate shapes whose areas and angles represent no real values, and there is no valid continuous geometric bridge between length-from-baseline and part-of-whole angle.
   - **Fix:** First question whether the pie view is needed at all (a sorted horizontal bar chart with `% of total` direct labels usually answers part-to-whole and comparison questions better). If both views are required, never morph bars into wedges: cross-fade cleanly (`150–300 ms`, `ease-out` starting point) with matching `region_id` colors and direct labels.

4. **Bounce easing on quantitative marks and axes**
   - **Why it misleads:** Bounce/overshoot easing briefly displays bar lengths, slice angles, and axis positions that never existed in the dataset.
   - **Fix:** Remove bounce/elastic easing from all data marks and axes. Use `ease-in` for exits, `ease-out` for axis rescaling/entries/cross-fades, and `ease-in-out` for on-screen movement—zero overshoot.

5. **Broken `prefers-reduced-motion: reduce` behavior (keeps the morph, only drops axis fade)**
   - **Why it fails accessibility:** Removing an axis fade while keeping a `2.2 s` bar-to-pie morph leaves the largest, most disorienting motion active for motion-sensitive users.
   - **Fix:** Under `prefers-reduced-motion: reduce`, skip all stages, morphs, and counter rolls; snap immediately (`0 ms`) to the accurate final filtered view with updated axes, ticks, direct labels, totals, and badges, backed by a plain-language takeaway and an accessible data table.

6. **Cross-fading the categorical risk badge (`Low` → `High`) halfway through bar movement**
   - **Why it misleads:** Discrete categories have no halfway state. Cross-fading early creates a blurred hybrid label and shows `High` while the bar still looks `Low`, contradicting the plotted mark.
   - **Fix:** Switch categorical badges cleanly in one discrete step—either at the exact threshold crossing or once the mark settles in its final state—never via a mid-flight cross-fade.

7. **Headline totals rolling through four decimal places (`142.3817`) in a proportional font**
   - **Why it misleads and breaks tracking:** Interpolating four decimals fabricates precision beyond the underlying dollar data, while proportional numerals shift horizontally as digit widths change, causing visual jitter.
   - **Fix:** Apply `font-variant-numeric: tabular-nums` to all totals, labels, and axis ticks. Match the dataset's real rounding precision (e.g., whole dollars), and for a brisk view change (`<= 400 ms`), update the headline total cleanly at the settled state instead of rolling unreadable mid-flight digits.

8. **Firing every change simultaneously in one `2.2 s` sweep (unstaged and sluggish)**
   - **Why it breaks tracking:** Simultaneous exits, entries, axis rescaling, form change, counter rolls, and badge swaps exceed working memory—viewers cannot separate what was filtered out from what changed scale. At `2.2 s`, the transition also exceeds the `600–1,500 ms` budget for staged interactive analysis.
   - **Fix:** Split into `2–3` brisk sequential stages totaling roughly `600–850 ms` (starting points), and make controls interruptible mid-flight so rapid clicks cancel pending timers and retarget from the live visual state.

---

### Recommended Replacement Spec (Starting Points)

If the bar → pie view switch must stay alongside filtering, separate **filter/exits** from the **form cross-fade** (total `~650–800 ms`; if staying in a bar chart instead of switching to a pie, replace Stage 2 with a `220 ms` `ease-out` y-axis rescale `$0–$640 → $0–$210` followed by `200 ms` `ease-out` entries):

| Stage | Target & Key | Change (`from → to`) | Duration (start) | Easing | Interruption | Reduced Motion |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Exit removed | 4 removed bars (`region_id`) | `opacity 1 → 0`, slight collapse | `180 ms` | `ease-in` | Cancel & retarget from current opacity | Instant remove |
| 2. Form switch + enter | Bar view → Pie view (`region_id` color/label match; 2 new regions included) | Cross-fade bar plot out, pie plot in (no shape morph); swap axis/legend labels cleanly | `250 ms` | `ease-out` | Cancel & retarget from live state | Instant final pie |
| 3. Settle readouts | Headline totals (`tabular-nums`, source precision) & risk badges | Snap totals to final rounded values; switch discrete risk badges cleanly on settle | `0 ms` (or `120 ms` opacity settle) | `ease-out` | Update immediately to latest target | Instant final values & badges |

**Interaction & accessibility parity:**
- Keep filter and view toggles active during every stage; on rapid repeat clicks (`< 300 ms`), collapse stages directly to the newest target.
- Announce the settled state once via a debounced `aria-live="polite"` region (e.g., `"Pie view, [N] regions shown, total $[X]"`), and provide a concise text takeaway plus underlying data table.
