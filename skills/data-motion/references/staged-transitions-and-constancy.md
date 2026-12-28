# Staged transitions and constancy

Viewers can track a surprising amount of change across an animated chart when two conditions hold: the same mark always stands for the same underlying entity, and only one major change happens per beat. When both break at once, animation turns into visual noise and hides real shifts in the data.

All durations and thresholds below are **starting points**; tune slightly faster for expert, repeated-use tools and slightly slower for first-time or narrated presentations.

## The seven transition classes

Classify what changed before choosing a transition:

| Transition class | Example | Default motion | Main honesty or tracking trap |
| --- | --- | --- | --- |
| **View** | Panning or zooming inside the same coordinates | Smooth continuous move (`250–500 ms`) | Losing context or clipping axis ticks without showing zoom scope |
| **Substrate (scale)** | Rescaling axis bounds; toggling linear ↔ log | Smooth scale + mark adjustment (`250–500 ms`), clearly labeled | Tighter axis range masquerading as data growth; zero values on log scale |
| **Filtering** | Removing or adding records | Fade/collapse exiting marks; fade/grow entering marks (`150–300 ms`) | Reusing removed DOM nodes by array index for surviving records |
| **Ordering** | Sorting bars alphabetically → descending | Smooth reorder along the category axis (`250–500 ms`) | Dozens of long crossing paths obscuring which bar landed where |
| **Timestep** | Advancing from one period to the next | Smooth move on matched entities (`300–700 ms`), discrete period label | Implying smooth continuous values between sparse or irregular snapshots |
| **Visualization form** | Grouped bars ↔ stacked bars; dots ↔ bars | Stage only if marks map 1:1; otherwise short cross-fade (`150–300 ms`) | Meaningless intermediate shapes (e.g., morphing bars directly into pie wedges) |
| **Data schema / aggregation** | Raw observations → category averages; adding a breakdown | Clean cut or cross-fade (`150–300 ms`); optionally a separate grouped-then-fade narrative step | Pretending one summary bar is literally one of the individual dots |

## Staging recipes

When a single action combines multiple classes, split them into sequential phases—typically **2 to 3 stages**, totaling roughly **0.6 to 1.5 seconds** for interactive analysis (longer in narrated video). Keep zero gap or a tiny `40–80 ms` breathing beat between stages so the eye registers the separation without feeling sluggish.

- **Filter out + shrink axis max + sort** (e.g., dropping two seasonal coffee-roast lines that used to dominate the peak):
  1. *Exit removed marks* (`150–220 ms`, `ease-in`): fade out and gently collapse the removed marks so the user sees what left.
  2. *Rescale axis* (`200–300 ms`, `ease-out`): update ticks and adjust surviving marks' heights together on the new scale (keeping zero baseline on bars) so the taller bars clearly read as a zoomed scale, not higher sales.
  3. *Reorder surviving marks* (`250–400 ms`, `ease-in-out`): slide remaining bars into their new sorted slots with direct labels attached.
- **Filter in + expand axis max** (reverse the axis-and-enter order so new items never fly off-screen or squash existing items mid-entry):
  1. *Rescale axis* (`200–300 ms`, `ease-out`): expand the axis and shrink surviving marks first to make visible room.
  2. *Shift surviving marks / reorder* (`200–350 ms`, `ease-in-out`): open slots for incoming items.
  3. *Enter new marks* (`180–280 ms`, `ease-out`): fade/grow incoming marks into place.
- **Grouped bars ↔ stacked bars** (same 1:1 segments, zero-based total axis):
  1. *Rescale axis* (`200–300 ms`, `ease-out`): if stacking raises the maximum, expand the y-axis first (if unstacking lowers it, unstack first and then shrink the axis).
  2. *Slide vertically to stacked/baseline y* (`250–350 ms`, `ease-in-out`): move each series segment onto its stacked offset while keeping its x-lane steady.
  3. *Slide horizontally and widen/narrow* (`200–300 ms`, `ease-in-out`): merge side-by-side grouped segments into the single category column (or split apart when going back to grouped).
  - *Tip:* If the user also filtered *and* re-sorted, combine into 3 crisp stages (exit + rescale, or exit → rescale → stack/sort) rather than 5 tiny stages that drag past `1.5 s`.
- **Linear ↔ logarithmic scale toggle** (dot plots or lines only):
  1. Update axis title/badge (`Log scale`) and tick grid to clean round powers (`1, 10, 100, 1,000`) visibly right at the start of or slightly ahead of the transition (`100 ms` lead, or synchronized with clean fading ticks).
  2. Move the keyed marks smoothly to their new log-mapped positions (`300–550 ms`, `ease-in-out`, zero bounce).
  - *Critical edge case:* Zero, negative, and below-detection values cannot sit on a true log scale. **Never** silently drop them or clamp them onto `1`. Separate them visually onto a clearly labeled bottom baseline/gutter (e.g., `0 or below detection`) or refuse the log toggle with a clear inline explanation when non-positive values dominate.
  - *Never* toggle a bar chart to a log scale: a bar encodes value by length from zero, which breaks on a log axis.
- **Raw scatter → summary bars (no 1:1 mapping):**
  - Default: short cross-fade (`150–250 ms`) or clean instant cut while swapping axis titles, units, and resetting the bar axis cleanly to zero.
  - Only in a guided storytelling view where showing *how* the summary was built matters: (1) tint/group raw dots by category and move them lightly into category columns (`300–400 ms`), then (2) cross-fade the dots out while fading in the summary bars on a zero-based axis (`200–300 ms`). Never morph a single dot into a mean bar.
- **Bar chart → pie chart (or incompatible forms):**
  - First question whether the pie is justified at all (see `chart-design`). If both views are required, cross-fade cleanly (`150–300 ms`) with matching entity colors and direct labels instead of warping rectangles into circular wedges, which produces unreadable intermediate areas.

## Timing, easing, and stagger

| Element / action | Starting duration | Easing | Notes |
| --- | --- | --- | --- |
| Exiting mark (fade / collapse) | `150–220 ms` | `ease-in` | Faster than enter; get departing marks out of the way cleanly |
| Entering mark (fade / grow) | `180–280 ms` | `ease-out` | Arrive crisply; zero overshoot on data values |
| Axis rescale & tick swap | `200–300 ms` | `ease-out` | Cross-fade replaced ticks cleanly so labels never pile up |
| On-screen move / reorder / regroup | `250–450 ms` | `ease-in-out` | Smooth acceleration and deceleration between two visible positions |
| Pure cross-fade (non-1:1 form change) | `150–300 ms` | `ease-out` | Swap axis labels and units at the same beat |
| Linear ↔ log scale switch | `300–550 ms` | `ease-in-out` | Slightly longer so viewers track large compression/expansion |
| Continuous time playback (timestep) | Varies by clip | `linear` (between holds) | Use `ease-in-out` only on discrete step-to-step transitions |

- **Stagger:** Default is **no stagger** inside a quantitative comparison so all marks share one honest instant. Add a tiny stagger (`10–30 ms` per item, total stagger capped around `120–150 ms`) only for small sets (`<= 10` items) when a brief wave helps untangle crossing paths during a sort.

## Object constancy and key binding

- **Bind by stable domain key:** Use `entity_id` (or composite `(entity_id, series_id)` for grouped/stacked marks, `(entity_id, period)` for small-multiple snapshots). Never bind by array index—when row 2 exits, index binding makes row 3's value abruptly morph into row 2's bar with the wrong label and color.
- **Keep identity cues attached:** Color, direct label, and pattern travel with the mark throughout the transition rather than snapping to a different neighbor.
- **Explicit partial overlap:** When switching two periods where some entities drop out and others join, give exits a clear departing treatment (fade down/out) and entries a clear arriving treatment (fade in) separate from surviving entities so viewers never mistake a replacement for a jump.

## Common-fate grouping

Perceptually, marks that change together are read as belonging to one group—**motion (direction and velocity)** is the strongest grouping cue, followed closely by **coordinated size change** and then **coordinated luminance/opacity change**. Dynamic grouping easily overrides static color or shape cues when they conflict.

- **Use intentionally:** Coordinate velocity or dimming only for marks that share a real analytical relationship (same category, same direction of change, same cohort being filtered).
- **Avoid false grouping:** Do not pulse, tilt, or shift unrelated metrics in lockstep just to look lively.
- **Limit simultaneously tracked trajectories:** People reliably track only about `3–5` independently moving targets at once. When dozens of marks move, dim the non-focal set to quiet gray and spotlight the `1–3` targets the viewer cares about (or skip animation and use a static comparison).

## Numeric and label honesty

- **Tabular figures:** Apply `font-variant-numeric: tabular-nums` (or equivalent monospace numerals) to every animated label, tick, and KPI readout so digits hold fixed horizontal columns and never jitter sideways.
- **Match source precision:** Never animate `12` to `15` through `13.4829`. Round intermediate displays to the dataset's real precision—or snap the text label cleanly at the start/end of a short transition (`<= 400 ms`) where mid-flight digits are unreadable anyway.
- **No interpolated categories or non-additive values:** Discrete badges (`Low`, `Medium`, `High`), ordinal ranks, and categorical labels have no halfway state. Switch them cleanly at the exact threshold crossing or once the value settles—never leave a badge claiming `High` while the bar still looks `Low`.
- **Be careful interpolating rates and ratios:** If animating between two discrete summaries (e.g., an average or median), ensure intermediate labels are not treated as measured facts; keep the transition brief or update the readout on discrete settled states.

## Interruption and rapid toggling

- **Never lock the control:** Filters, sort toggles, and view switches stay clickable throughout every stage.
- **Cancel and retarget:** On a new input mid-flight, cancel remaining staged timers, sample each mark's current visual position/scale (and the current axis domain), and transition smoothly to the newest target—never queue stale animations back-to-back or snap awkwardly back to the old starting state before reversing.
- **Collapse stages under rapid clicks:** If a user flips a toggle twice in quick succession (e.g., within `~300 ms`), shorten durations or collapse directly to the new target so the interface feels responsive rather than laggy.
- **Accessible status updates:** Announce the settled outcome once via a polite, debounced live region (e.g., `"Showing 6 categories, sorted descending, stacked, axis 0 to 3 million"`) instead of announcing every intermediate stage or tick.
