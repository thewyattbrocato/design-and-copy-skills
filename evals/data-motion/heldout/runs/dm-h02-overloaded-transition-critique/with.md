*Assumptions: interactive web telemetry view for frequent analysis, whole-dollar source precision (`$0–$640`), and system `prefers-reduced-motion` support.*

---

### Defects Ranked Worst-First

#### 1. Dropping the `$0` baseline on bars (`$0–$640` → `$120–$210`)
- **Why it misleads:** Bars encode magnitude by length from zero. Truncating the bottom `$120` distorts visual ratios (e.g., `$180` looks twice as tall as `$150` instead of `1.2×`). Rescaling silently behind moving marks also disguises a tighter axis range as real value growth.
- **Concrete fix:** Keep the bar y-axis anchored at `$0` (e.g., `$0–$220` or `$0–$250`). If zoomed inspection of `$120–$210` is genuinely necessary, switch to a dot plot (position-encoded, not length-encoded) and visibly badge/label the non-zero zoom range.

#### 2. Reusing DOM elements by array index instead of `region_id`
- **Why it breaks tracking & misleads:** When four regions drop out and two enter, index binding forces a surviving or entering region to hijack a departing region's DOM node, position, and color. Viewers watch one region visually turn into a completely different region and misread a filter replacement as a sharp change in the same series.
- **Concrete fix:** Key every bar, slice, direct label, color, and risk badge by a stable domain key (`region_id`), never array index. Give the four departing regions an explicit exit treatment and the two arriving regions an explicit enter treatment so surviving regions stay unmistakably continuous.

#### 3. Morphing bars directly into pie slices
- **Why it misleads & breaks tracking:** Bars encode absolute values by linear length; pie slices encode part-to-whole shares by angle/area. Warping rectangles into circular wedges creates meaningless intermediate geometries whose areas do not correspond to real values, and forces viewers to compare incompatible visual encodings mid-flight.
- **Concrete fix:** First confirm whether the pie view is needed at all (a sorted bar chart or 100% stacked bar usually supports more accurate comparison). If both views are required, never morph rectangles into wedges: cross-fade cleanly between the bar chart and pie chart (`180–280 ms`, `ease-out` starting point) while preserving identical `region_id` colors and direct labels across both views.

#### 4. Bounce easing on quantitative marks and axes
- **Why it misleads:** Bounce/overshoot easing briefly drives bar lengths, slice angles, or axis bounds past their true targets, displaying dollar values that never existed in the data.
- **Concrete fix:** Remove bounce/overshoot from all data marks and axes. Use `ease-in` for exits, `ease-out` for entries/rescales/cross-fades, and `ease-in-out` for on-screen reorders or moves.

#### 5. Cross-fading categorical risk badges (`Low` → `High`) mid-transition
- **Why it misleads:** Discrete risk categories have no halfway state. Cross-fading the badge while the bar is only halfway through moving produces a blurry, contradictory frame where the badge claims `High` while the bar still reads `Low` (or vice versa).
- **Concrete fix:** Do not cross-fade discrete categorical badges during motion. Switch the badge atomically at the exact threshold crossing or—cleaner for a short transition—snap it to the new state when the target view settles so the badge and visual value always agree.

#### 6. Broken `prefers-reduced-motion: reduce` handling
- **Why it fails:** Keeping the bar-to-pie morph while only removing the axis fade leaves the largest spatial motion intact, violating the user's explicit accessibility setting and risking vestibular discomfort.
- **Concrete fix:** Under `prefers-reduced-motion: reduce`, skip all morphs, slides, and staged sequences: snap immediately to the accurate final filtered view (final marks, labels, settled risk badges, and headline totals) with zero blank or half-drawn frames. Keep a plain-language summary and an accessible underlying data table available without motion.

#### 7. Firing all changes at once in a single `2.2 s` sweep
- **Why it breaks tracking:** Combining filter exit, filter enter, axis rescale, and form change simultaneously overloads working memory—viewers cannot tell what left, what entered, what rescaled, or why shapes changed. At `2.2 s`, the transition is also sluggish for interactive analysis (starting target: `600–1,500 ms` total when staged).
- **Concrete fix:** Stage into `2–3` crisp sequential beats totaling `~400–850 ms` (starting points). Note: if the filter immediately switches to a pie chart (which has no y-axis), **skip the y-axis rescale** rather than animating an axis you are about to discard. Keep all controls active during the transition so a rapid second click cancels remaining timers and retargets cleanly from the current visual state.

#### 8. Rolling headline totals through four decimal places in a proportional font
- **Why it misleads & breaks tracking:** Animating through `142.3817` invents four decimal places of false precision beyond the dataset's whole-dollar granularity. Proportional sans-serif digits vary in width as they change, causing horizontal jitter that makes the readout hard to scan and distracts from the chart.
- **Concrete fix:** Set `font-variant-numeric: tabular-nums` on all numeric readouts and axis ticks. Match the source rounding precision (e.g., whole dollars `$142`). Because interactive transitions are brief (`<= 400 ms` per beat), snap the headline totals cleanly to the final filtered value at the settled beat rather than rolling unreadable intermediate digits.

---

### Concrete Replacement Spec (Starting Points)

*Assumes the pie view is kept; if staying in bars, replace Stage 2 with a `$0–$220` axis rescale (`220 ms`, `ease-out`) followed by entering the 2 new bars (`200 ms`, `ease-out`).*

| Stage | Trigger | Target & Key | Change (`from → to`) | Duration (start) | Easing | Hold | Interruption | Reduced motion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1. Exit removed | Filter + view click | 4 removed bars (`region_id`) | `opacity 1 → 0`, gentle collapse | `180 ms` | `ease-in` | `40 ms` | Cancel & retarget from live state | Instant remove |
| 2. Form switch + enter | After stage 1 | Surviving + 2 entering regions (`region_id`, matching colors/labels) | Cross-fade bars → pie (`opacity`), no shape morph, no y-axis rescale | `240 ms` | `ease-out` | `—` | Retarget directly to newest filter/view | Instant final pie |
| 3. Readouts & badges | On Stage 2 settle | Headline totals + risk badges (`region_id`) | Snap totals (`tabular-nums`, whole dollars) and categorical badges (`Low`/`High`) cleanly | `0 ms` (snap) | — | `—` | Always match latest settled data | Instant final values |

- **Total interactive duration:** `~460 ms` (`~650 ms` if staying in bars with a 3-stage exit → zero-based rescale → enter).
- **Accessible parity:** Announce the settled state once via a debounced `aria-live="polite"` region (e.g., `"Showing [N] regions in pie view, total $[X]"`), and pair the chart with a concise text takeaway and accessible data table.
