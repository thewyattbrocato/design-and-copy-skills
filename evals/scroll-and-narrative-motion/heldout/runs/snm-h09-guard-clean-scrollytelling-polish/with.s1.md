**Nothing is broken — this is ready to ship as is.**

### What is already working well
- **Compositor-only progress bar:** Animates `transform: scaleX()` inside `@supports (animation-timeline: scroll())`, with `animation-timeline: scroll(root)` correctly declared *after* the `animation` shorthand so it isn't reset, and collapses harmlessly in unsupported browsers.
- **Sticky layout hygiene:** Uses `overflow-x: clip` (not `hidden`) on `.page` and `align-items: start` on the `.tour` grid so `position: sticky` works reliably.
- **Stable pacing and navigation:** `svh` units prevent mobile toolbar resize jitter, `70svh` per beat is a sensible desktop runway, chapter links have `scroll-margin-top: 5rem`, and base HTML stays visible with zero JS.
- **Mobile & reduced-motion safety:** Unpins the sticky stage and collapses step runways under `48rem`, and disables the progress animation and tall runways under `prefers-reduced-motion: reduce`.

### Optional edge checks before shipping (up to 3)
1. **Stacking context on `.reading-progress`:** If your page has a sticky header or nav, give `.reading-progress` a `z-index` so later positioned elements don't paint over the 3px bar.
2. **Image constraint on short viewports:** `.tour-stage` caps its own `max-height: calc(100svh - 6rem)`. If your global stylesheet doesn't already constrain images inside figures, check that `.tour-stage img` stays within that height (e.g. `max-height: inherit; width: 100%; object-fit: cover;` or `contain`) on short landscape screens.
3. **Legacy `vh` fallback (only if needed):** Evergreen browsers all support `svh`, so you're fine for modern audiences; only add `vh` declarations before `svh` if you have an older browser support floor.
