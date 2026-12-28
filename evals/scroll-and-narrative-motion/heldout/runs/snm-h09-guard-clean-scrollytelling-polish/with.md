**Ready to ship as is.** Nothing here is broken, and the fundamentals are already in great shape:

- **Compositor-only & progressive:** `.reading-progress` animates `transform: scaleX()` inside `@supports (animation-timeline: scroll())` with `aria-hidden="true"`, leaving native scrolling untouched.
- **Sticky hygiene:** `.page` uses `overflow-x: clip` (not `hidden`), `.tour` sets `align-items: start`, and `svh` avoids mobile viewport-bar jump.
- **Navigation & fallbacks:** All beats are visible in base HTML with `scroll-margin-top` for the chapter links, mobile (`<= 48rem`) cleanly unpins and drops the runway, and `prefers-reduced-motion: reduce` disables the progress animation and collapses `.step` height.

Three optional edge checks before you deploy:

1. **Image fit inside `.tour-stage`:** Unless your global reset already handles it, ensure `.tour-stage img` has `max-height: calc(100svh - 6rem); width: 100%; height: auto; object-fit: contain;` so a short desktop viewport doesn't let the `960×640` image overflow the figure's `max-height`.
2. **Stacking order on `.reading-progress`:** If your site header or `.chapter-nav` is `fixed`/`sticky` at the top, give `.reading-progress` a `z-index` above it so the bar stays visible.
3. **`100vh` fallback (only if targeting older browsers):** If your browser floor includes pre-`svh` versions, declare a `vh` line immediately before the `svh` declarations on `.tour-stage` and `.step`.
