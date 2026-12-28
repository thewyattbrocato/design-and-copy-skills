---
name: data-motion
description: >-
  Use when planning, timing, fixing or reviewing animated chart transitions, chart videos, live-updating metric streams, or progressive animated mechanism and algorithm diagrams - "animate this chart filter", "axis rescale jumps", "pace a bar-chart race", "animate or stay static", "live graph keeps flickering", "step through a diagram", "KPI count-up on load". Covers when static views or small multiples win, stable keys and object constancy, staged transitions (exit, rescale, sort, regroup, form change), axis and number honesty, common-fate grouping, line-draw and rank-race pacing, live-feed updates and late corrections, progressive diagram choreography, interruption, reduced motion and QA. Not for static charts or styling (chart-design), tables (data-tables), routine UI controls or loaders (ui-motion), static onboarding diagrams or lessons (teaching-interfaces), slide decks (presentation-design), case-study clip framing (showing-work), or library API syntax.
---

# Data motion

Motion in data graphics and diagrams exists to preserve identity across changes, match a real change in time or structure, and guide attention one beat at a time. The default draft fires every change at once on a slow bouncy curve, shifts an axis silently so steady values appear to jump, morphs unrelated marks by array index, adds rolling count-ups to repeated-use dashboards, or ships a video where a static small-multiple grid answers the question faster.

## Do not produce

- Simultaneous exit, axis rescale, sort, regrouping, and mark-type morph in one cluttered sweep.
- Bounce, overshoot, or elastic easing on quantitative marks or axes (it briefly displays values that never occurred).
- Marks bound by array index instead of a stable entity key (making one item visually turn into a different item).
- Direct shape morphs between chart forms that share no one-to-one entity mapping (such as many raw observations morphing into a few summary bars or pie slices).
- A bar or area axis stripped of its zero baseline, or axis bounds shifting invisibly behind moving marks so a scale change disguises itself as growth.
- Rolling KPI count-ups from zero or grow-from-bottom chart entrances on initial load or tab switches of repeated-use dashboards.
- Animated counters in proportional fonts (causing horizontal digit jitter), cycling through invented decimal places beyond source precision, or cross-fading discrete categorical labels mid-transition before the displayed value matches.
- Live-updating charts that clear and redraw from zero on every poll, pulse continuously to prove they are connected, bounce-rescale on tiny noise, or silently rewrite earlier points when late corrections arrive.
- Data videos that race past a major anomaly without pausing, blend unfinished forecasts seamlessly into verified actuals, or cut away a fraction of a second after the final value lands.
- Unpausable autoplaying clips, essential numbers trapped only inside motion, or reduced-motion rules that leave charts blank, half-drawn, or still morphing.

## When to use

- Specifying or fixing animated transitions when users filter, sort, rescale, zoom, regroup, or switch views on a chart.
- Deciding whether a data story belongs in motion or in static small multiples, overlaid trails, a slope chart, or a table.
- Pacing, annotating, and checking data-driven videos such as progressive line draws and bar-chart races.
- Designing calm, honest update motion for live-updating or streaming metric feeds, including late telemetry corrections.
- Choreographing progressive animated diagrams that explain a system, pipeline, algorithm, or equation step by step.
- Reviewing KPI count-ups, chart entrances, reduced-motion behavior, or an existing transition specification.

## When not to use

- Static chart form selection, baselines, palettes, labels, and small-multiple layout: `chart-design`, if installed.
- Tabular layout, alignment, and formatting for exact lookup: `data-tables`, if installed.
- Routine interface transitions (buttons, menus, drawers, modals, route changes, spinners): `ui-motion`, if installed.
- Static explanatory diagrams, onboarding flows, or deciding how to segment lessons inside a product: `teaching-interfaces`, if installed.
- Slide builds and talk structure: `presentation-design`. Framing a finished clip inside a case study: `showing-work`. Both if installed.
- General video promos, scene-to-scene film cuts, logo reveals, kinetic typography, or character animation: outside this skill (only the reduced-motion and pause rules carry over).
- Library-specific API syntax (D3, Vega, Manim, Motion Canvas, Remotion, or charting SDKs): use library documentation alongside these craft rules.
- A narrow question (such as a short word-capped choice) needs only the direct answer, not a full specification.
- If an existing transition spec already stages cleanly, keeps stable keys, preserves honest baselines and tabular labels, handles interruption, and snaps cleanly under reduced motion, say so up front and limit feedback to at most a few clearly labeled optional checks.

## When facts are missing

Assume an interactive web view (or a silent-first standalone video when export is requested), frequent-use readers for operational screens, and system reduced-motion honoring; state assumptions in one line. Never invent data points, dates, or benchmark figures; mark missing facts with bracketed placeholders (`[source]`, `[unit]`, `[as of date]`).

## Procedure

Start at the step the request touches.

1. **Pass the congruence and apprehension test first.** Animate only when movement corresponds directly to a real change (time passing, flow along a path, filtering, ordering, rescaling, regrouping) and stays slow and simple enough for working memory to track. When viewers must read exact values, compare many items at their own pace, or use a printed/PDF handout, default to a static view (small multiples, overlaid trails, slope chart, or table).
2. **Charge by frequency and role.** Separate three contexts (all durations are starting points):
   - *Frequent analysis* (daily dashboards, repeated tab switches): zero entrance animation; render true values immediately; never count up from zero.
   - *User-triggered view changes*: brisk and interruptible—roughly `200–700 ms` for a single-axis or filter update, or `600–1,500 ms` total when staged across multiple changes.
   - *Guided narrative or teaching* (narrated talks, short videos, embedded explainers): slower pacing with explicit reading holds and visible playback controls.
3. **Verify object constancy and stable keys.** Identify the transition type (view zoom/pan, axis/scale, filter, sort/order, timestep, chart-form change, or schema/aggregation change). Bind every mark to its entity with a stable domain key—never array index. Where no one-to-one mapping exists (such as many individual records aggregating into a few summary bars), skip direct morphing and use a clean cut or short cross-fade. See [staged transitions and constancy](references/staged-transitions-and-constancy.md).
4. **Stage multi-dimensional changes.** When more than one dimension changes at once, separate them into sequential phases (typically `2–3` phases) instead of morphing position, scale, and shape simultaneously: **exit removed marks → rescale axis → move/sort/regroup surviving marks → enter new marks**. When newly entering items *expand* the axis range, rescale first to make room, then enter.
5. **Group only what shares fate.** Coordinated movement, velocity, dynamic size, or luminance signals that marks belong to the same group. Move or dim genuinely related cohorts together; mute background context and avoid firing dozens of unrelated crossing trajectories at once.
6. **Protect axis, baseline, and numeric honesty.** Keep bar and area baselines at zero. Update and label axis scales visibly and separately from (or cleanly coordinated with) mark resizing so a tighter scale never mimics growth. On linear-to-log toggles, switch ticks to round powers, label the logarithmic scale explicitly, avoid log scales on bars, and flag zero or negative readings instead of dropping or clamping them to `1`. Format animated numbers with `tabular-nums`, match the dataset's real rounding precision, and switch discrete period labels or categorical badges cleanly at the matching threshold or final state.
7. **Pace videos, live feeds, and diagrams for reading.**
   - *Chart videos:* open on a readable title and unit frame, cap competing series (mute context, spotlight `1–2`), throttle rank swaps, pause or slow at major inflection points with direct callouts, separate provisional or forecast segments visually and temporally from actuals, and hold on the complete final frame (`~2–4 s` starting point).
   - *Live feeds:* append or update in place rather than redrawing from zero, drop continuous "alive" pulsing for a quiet status label plus timestamp, batch updates, stabilize axis headroom with hysteresis, briefly highlight only values that crossed a meaningful threshold, and visibly mark late retrospective corrections. See [data videos and live feeds](references/data-videos-and-live-feeds.md).
   - *Progressive diagrams:* display stable scaffolding and plain labels first, highlight the active node or edge before moving a token, keep earlier context dimmed rather than erased, and pause between steps. See [mechanism diagrams and QA](references/mechanism-diagrams-and-qa.md).
8. **Make it interruptible, controllable, and accessible, then inspect frames.** Keep controls active during interactive transitions so rapid clicks cancel and retarget smoothly from the current visual state. Give any autoplaying or self-moving visual longer than `~5 s` visible pause/play, replay, and step or scrub controls. Under `prefers-reduced-motion: reduce`, snap immediately to the accurate final state (or static step states for diagrams) with zero morphing or blank frames, and keep a text takeaway plus underlying data table. Inspect start, inflection, and final exported frames against the source numbers.

## Judgment calls

- **Animated trend vs. static small multiples or trails.** Default: static small multiples, overlaid trails with labeled endpoints, or a slope chart plus table whenever readers explore on their own, compare exact numbers, or read a PDF. Change to animation only for a guided, narrated presentation spotlighting a single focal trajectory (or a very small group) with muted context, a persistent trail, fixed axes, inflection holds, and a static companion.
- **Smooth morph vs. cross-fade or cut.** Default: animate position, length, or size only when marks share true one-to-one entity constancy and a continuous intermediate state makes sense. Change to a short cross-fade (`~150–300 ms` starting point) or clean cut whenever the aggregation level changes (many points to a few averages) or the chart form lacks a meaningful in-between shape.
- **Staged vs. simultaneous transition.** Default: stage whenever two or more independent dimensions shift together (especially when an axis rescale accompanies filtering, sorting, or regrouping). Change to a single simultaneous move only when one dimension changes (such as a pure sort or a simple filter with unchanged axis bounds) or when rapid repeated toggling demands collapsing stages.
- **Entrance animation and KPI count-ups.** Default: render real values and chart marks immediately on load and tab switches. Change only for a rare, narrative or first-run showcase moment where delaying legibility by a beat is acceptable and no operational decision depends on the screen; even then, never start a critical alert metric at a misleading zero.
- **Easing on quantitative marks.** Default: `ease-out` for entering or settling, `ease-in` or quick fade for exiting, `ease-in-out` for moving or reordering between on-screen positions, and `linear` for constant-rate continuous time playback—with zero bounce or overshoot. Change only for purely decorative non-data accents outside the plot area.
- **Already-clean transition spec.** Default: if the spec already gets staging order, brisk timing, stable keys, zero baseline, tabular labels, interruption, reduced motion, and accessible parity right, approve it up front and list at most a few optional verification checks instead of inventing rework.

## Common failures

| Symptom | Fix |
| --- | --- |
| Axis rescales, bars reorder, and chart morphs all at once | Split into `2–3` sequential stages (exit → rescale → reorder/regroup → enter) |
| Elastic or bounce easing on bars or KPIs | Replace with `ease-out` or `ease-in-out`; zero overshoot on data marks |
| Marks swap identities on filter or sort | Bind every mark to a stable domain key, never array index |
| `0` baseline dropped during bar-axis rescale | Keep bars anchored at zero, or switch to dots and label the zoom visibly |
| Counters jitter sideways or flash extra decimals | Apply `font-variant-numeric: tabular-nums` and match source rounding |
| KPI count-ups from zero on a daily ops screen | Remove load animation; display true numbers immediately |
| Live chart redraws from zero or pulses every poll | Append new points, use one quiet status + timestamp, add axis hysteresis |
| Late telemetry silently alters past chart history | Mark revised points visibly (distinct marker/note); distinguish provisional from final |
| Video zooms past a spike or cuts to blank after finishing | Slow/hold at inflection with a direct callout; hold `~2–4 s` on the final labeled frame |
| Reduced motion keeps morphing or hides the chart | Snap immediately to the accurate final state with labels and underlying table intact |

## Output

- Deliver what was asked first, with no filler preamble.
- Write interactive and video specs as concrete numbers marked as starting points (stage order, duration, easing, hold, key binding, interruption, reduced-motion variant, and accessible parity), not vague adjectives.
- For critiques, rank defects worst-first (data honesty and identity before pacing and polish) with concrete fixes.
- Strictly honor any stated word limit.

## Quick checks

- Does motion earn its keep over a static small-multiple grid, trail plot, slope chart, or table?
- Are all quantitative marks free of bounce/overshoot and bound by stable domain keys?
- Are multi-dimensional changes staged so axis rescaling never disguises itself as a data jump?
- Do bars and areas keep a zero baseline, and are linear-to-log zero/negative values explicitly handled?
- Do changing numbers use `tabular-nums` and honest precision, and do discrete labels switch cleanly?
- Are frequent-use dashboards free of load count-ups, redraw-from-zero polls, and continuous pulsing?
- Do videos open clearly, hold at inflections, separate forecasts from actuals, and hold on the final frame?
- Do diagrams establish stable scaffolding first, keep prior context dimmed, and offer step/pause controls?
- Are transitions interruptible, self-moving visuals pausable past `~5 s`, and reduced-motion states immediately accurate with a text takeaway and data table?

## References

- [staged-transitions-and-constancy.md](references/staged-transitions-and-constancy.md): load when planning or auditing interactive chart transitions—the seven transition types, staging recipes, timing/easing tables, key binding, common-fate grouping, linear-to-log edge cases, and interruption handling.
- [data-videos-and-live-feeds.md](references/data-videos-and-live-feeds.md): load when pacing chart videos (progressive line draws, bar-chart races, time budgets, inflection holds, forecasts) or polishing live-updating metric streams (batching, axis hysteresis, late corrections, pause controls).
- [mechanism-diagrams-and-qa.md](references/mechanism-diagrams-and-qa.md): load when choreographing progressive system, pipeline, algorithm, or equation diagrams, specifying reduced-motion and non-motion parity, or running pre-ship and export QA checks.
