---
name: scroll-and-narrative-motion
description: >-
  Use when designing, choosing, fixing or reviewing scroll-linked storytelling, pinned visual stages, scroll-scrubbed video or image sequences, parallax depth, pointer-linked tilt or magnetic effects, CSS scroll-driven animations, or editorial page transitions on the web, in any language - "scrollytelling section", "rotate a product on scroll", "scrubbed video stutters", "animation-timeline view()", "should we add scroll-jacking", "parallax makes readers dizzy", "sticky stage breaks on mobile". Covers motion-driver choice, sticky-stage pacing and runway, all-intra video versus canvas frame sequences, CSS scroll() and view(), editorial view transitions, native scroll honesty, coarse-pointer gating, and WCAG 2.3.3 reduced-motion fallbacks. Not for app UI controls or loading states (ui-motion), rendered video production (motion-graphics), static grids (layout-structure), general responsive breakpoints (responsive-layout), animated charts (data-motion), or library API docs.
---

# Scroll and narrative motion

Scroll-linked motion belongs to stories where scroll position *is* the scrubber—product teardowns, visual essays, and guided launches—not to every section of every site. Keep native scrolling intact, keep base content readable with zero JavaScript, default to compositor-friendly CSS timelines before shipping a runtime, and give readers who prefer reduced motion a calm stepped version of the exact same story.

## Do not produce

- Scroll-jacking (`preventDefault()` on `wheel` or `touchmove` with custom inertia or lerp lag) that fights trackpad momentum, scrollbar dragging, keyboard `Space`/`PageDown`, or `Ctrl+F`.
- Scroll-linked choreography, pinned chapters, or section fade-ins on reference docs, API portals, checkout flows, settings, or utility tables.
- Content trapped at `opacity: 0` in base CSS waiting for a scroll listener or `IntersectionObserver` to reveal it.
- Standard long-GOP H.264 MP4 files scrubbed via `video.currentTime` (they stall on backward and random seeks), or unthrottled desktop PNG sequences that crash phone memory.
- Scroll or pointer handlers that animate `width`, `height`, `top`, or `left`, or call `getBoundingClientRect()` on every `scroll` or `mousemove` event.
- Opposing-direction multi-layer parallax behind reading prose, tilted text blocks, or magnetic controls that pull away from the pointer someone is aiming to click.
- A claim that scroll-driven or pointer-driven motion is exempt from `prefers-reduced-motion: reduce` because "the user triggered it."
- Pinned stages sized with unstable `100vh` (jumping when mobile browser bars retract) or broken by `overflow: hidden` ancestors.

## When to use

- Planning or pacing a scrollytelling showcase with a sticky visual stage and scrolling narrative beats.
- Choosing between no scroll motion, threshold one-shots, CSS scroll-driven animations, `<canvas>` frame sequences, all-intra scrubbed video, and regular play-button video.
- Modernizing janky `window.addEventListener('scroll', ...)` code to CSS `scroll()`, `view()`, `animation-range`, and `timeline-scope`.
- Debugging scrubbed video stutter, mobile Safari memory crashes, broken `position: sticky`, `100vh` jump, or endless mobile scroll runways.
- Auditing parallax, pointer tilt, magnetic cursors, or smooth-scroll libraries for vestibular safety, touch hygiene, and performance.
- Adding editorial cross-document view transitions (`@view-transition`) and anchor-jump offsets (`scroll-margin-top`) to multi-page stories.

## When not to use

- Routine app UI transitions, modals, drawers, hover/press states, loaders, and error feedback: use `ui-motion` if installed.
- Non-interactive rendered MP4 promos, launch films, scene cuts, and video pacing: `motion-graphics`, if installed (or standard video craft outside this skill).
- Static page grids, measure caps, and section structure unrelated to scroll choreography: `layout-structure`. Responsive breakpoints, container queries, and general mobile reflow: `responsive-layout`. Writing the narrative copy itself: `landing-page-copy`. Animated statistical chart transitions: `data-motion` or `chart-design`. Presenting a finished clip in a case study: `showing-work`. All if installed.
- Framework or library API walkthroughs (GSAP, Motion, Lenis): keep decisions tool-agnostic and leave syntax specifics to vendor docs.
- Already-clean, accessible, compositor-only implementations: confirm what works and leave them alone rather than inventing rewrites or extra effects.

An explicit brief constraint, platform rule, or browser-support floor beats defaults here—except safety and scroll honesty (never trap content invisible or break reduced motion).

## Missing facts

Assume evergreen browsers with progressive enhancement, a mixed desktop-and-mobile audience, plain CSS first, and native scrolling unless told otherwise. State at most two short assumptions after the answer only if they materially change the advice.

Put the requested deliverable first—code for a polish task, ranked findings for a critique, committed choices for a decision, concrete pacing specs for a layout. Respect any stated word, sentence, or format cap strictly with no preamble or extra lists.

## Decisions, in order

Start at the step the request touches.

1. **Decide whether scroll motion belongs here at all.** Default: **none** on reading-first reference docs, API references, data tables, forms, checkout flows, and utility tools. Use scroll-linked motion only on editorial features, visual explainers, and product launches where progressive visual state adds clarity. See [drivers and scrollytelling](references/drivers-and-scrollytelling.md).
2. **Pick the lightest driver that fits the content.** Prefer static layout or a gentle one-shot reveal when progress does not need scrubbing; CSS `scroll()` / `view()` for compositor-thread progress mapping; a JS timeline only for complex multi-beat pinning or scrubbed canvas/video; a standard play-button player with controls and captions for anything narrated or longer than a few seconds.
3. **Structure and pace the sticky stage.** Pair one sticky visual container with scrolling beats where each beat changes one clear thing. Size desktop runways around 70–120 `svh` per beat as a starting point, carve explicit `entry` / `dwell` / `exit` ranges so visuals settle while the reader reads, include chapter jump links with `scroll-margin-top`, and shorten or unpin into stacked beats on small phones.
4. **Preserve native scroll and sticky layout hygiene.** Never intercept `wheel` or `touchmove` for virtual smooth scrolling. Keep `overflow-x: clip` (not `overflow-x: hidden`) on ancestors of `position: sticky` elements, and size pinned stages with `100svh` (plus `100vh` fallback) so mobile address bars do not resize the stage mid-scroll. See [scroll CSS and safety](references/scroll-css-and-safety.md).
5. **Choose and budget scrubbed media honestly.** Avoid scrubbing normal long-GOP MP4 files. Use DOM/SVG/CSS first; use a compressed WebP/JPEG `<canvas>` frame sequence (poster-first, resolution-capped, memory-budgeted, stepped-still fallback on mobile) for frame-exact hardware rotations; use all-intra/short-GOP `<video>` (`muted`, `playsinline`, audio stripped) only when payload budgets permit. See [scrubbed media and performance](references/scrubbed-media-and-perf.md).
6. **Code CSS scroll-driven animations and editorial view transitions cleanly.** Animate `transform` and `opacity` only. Guard `animation-timeline: scroll()` and `view()` with `@supports (animation-timeline: scroll())`, hoist sibling timelines with `view-timeline-name` + `timeline-scope`, and keep base HTML visible (`opacity: 1`) without JS. For multi-page stories, use `@view-transition { navigation: auto; }` with unique `view-transition-name` per visible element and `view-transition-class` for shared group rules.
7. **Bound pointer effects and enforce WCAG 2.3.3 reduced motion.** Keep parallax mild, single-direction, and off body copy; never tilt reading prose or pull aiming targets under the cursor; gate all pointer effects inside `@media (hover: hover) and (pointer: fine)`. Under `@media (prefers-reduced-motion: reduce)`, turn off scrubbed movement, parallax, tilt, and spatial morphs, collapsing pinned stages into clean static or stepped states (and cross-fades for view transitions) while keeping every beat readable and navigable.

## Judgment calls

- **Native CSS timelines vs JS scroll runtime.** Default: CSS `scroll()` / `view()` for reading progress bars, sticky visual state shifts, and viewport-linked transforms—they run off the main thread and need zero library weight. Change to a JS runtime only when scrubbing `<canvas>`/`<video>` frames, coordinating complex multi-stage pinning across non-trivial layout math, or driving physics that CSS cannot express.
- **`100svh` vs `100dvh` on pinned stages.** Default: `100svh` (with `100vh` fallback) for sticky scrollytelling stages so mobile browser toolbar collapse does not shift stage height and trigger scroll-offset jitter mid-beat. Change to `100dvh` only for non-pinned full-viewport shells or bottom bars that must hug the live viewport edge.
- **Scrubbed `<canvas>` sequence vs all-intra `<video>`.** Default: `<canvas>` WebP/JPEG frame sequence (with immediate poster frame, capped resolution, and mobile fallback) when readers need instant bidirectional seeks and crisp paused frames across Safari and mobile. Change to short-GOP/all-intra `<video>` when frame count is high, hardware decoding beats RGBA bitmap memory, and you control encoding and CDN caching.
- **Working, clean implementation.** Default: if the code already uses compositor-only properties, `@supports`, `overflow-x: clip`, stable viewport units, visible base HTML, anchor offsets, and reduced motion, say plainly that it is ready to ship and limit comments to at most one to three optional edge checks.

## Quick checks

- Does this surface actually benefit from scroll-linked motion, or is it a reference, checkout, or utility flow that should stay static?
- Is native OS scrolling untouched (no `wheel` / `touchmove` hijacking), with working `Ctrl+F`, scrollbar thumb, keyboard scroll, and `scroll-margin-top` on chapter anchors?
- Are all beats visible and readable in base HTML/CSS with no `opacity: 0` lock and no broken `overflow: hidden` ancestor above `position: sticky`?
- Do scroll animations touch only `transform` and `opacity`, using CSS `scroll()`/`view()` inside `@supports` where possible and zero layout reads inside scroll or `mousemove` handlers?
- For scrubbed media: is long-GOP video avoided, decoded canvas memory budgeted for phones, audio stripped, and a poster + mobile fallback supplied?
- Are pointer effects gated by `(hover: hover) and (pointer: fine)` and kept off body prose and clickable targets?
- Does `@media (prefers-reduced-motion: reduce)` turn off scrubbed, parallax, pointer, and spatial transition movement while keeping every beat and control usable?
- Were any stated length caps, format rules, or already-clean implementations respected without bloat?

## References

- [drivers-and-scrollytelling.md](references/drivers-and-scrollytelling.md): load when deciding whether to animate on scroll, picking a motion driver, sizing sticky-stage runways and beat ranges, or adapting scrollytelling to mobile.
- [scrubbed-media-and-perf.md](references/scrubbed-media-and-perf.md): load when choosing between DOM/SVG, `<canvas>` frame sequences, all-intra `<video>`, and play-button video, or when fixing scrub stutter, mobile memory crashes, viewport jump, and scroll-handler jank.
- [scroll-css-and-safety.md](references/scroll-css-and-safety.md): load when writing CSS scroll-driven animations (`scroll()`, `view()`, `timeline-scope`), cross-document view transitions, pointer/parallax guardrails, native-scroll rules, or WCAG 2.3.3 reduced-motion fallbacks.
