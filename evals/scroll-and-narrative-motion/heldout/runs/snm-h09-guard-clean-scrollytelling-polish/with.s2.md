**Nothing is broken—this is ready to ship as is.**

### What’s already solid
- **Compositor-only progress bar:** Animating `transform: scaleX()` inside `@supports (animation-timeline: scroll())` stays off the main thread, degrades cleanly to hidden (`scaleX(0)`) in unsupported browsers, and is hidden from assistive tech (`aria-hidden="true"`).
- **Sticky layout hygiene:** `.page { overflow-x: clip; }` avoids breaking `position: sticky`, and `align-items: start` on `.tour` keeps `.tour-stage` from stretching to the full grid height.
- **Stable pacing & native scroll:** `70svh` beats and `100svh` stage sizing avoid mobile address-bar resize jitter, all content is visible in base HTML with zero JS, and `scroll-margin-top: 5rem` keeps `#step-*` anchor jumps clear of top chrome.
- **Mobile & reduced motion:** Unpinning `.tour-stage` and collapsing `.step` height at `max-width: 48rem`, plus disabling `.reading-progress` and collapsing runway height under `prefers-reduced-motion: reduce`, handle both cleanly.

### Optional edge checks before launch
1. **Image containment on short viewports:** `max-height: calc(100svh - 6rem)` is on `<figure class="tour-stage">`, so verify your base CSS constrains `.tour-stage img` (e.g., `max-width: 100%; max-height: 100%; width: auto; height: auto; object-fit: contain;`) if the image could otherwise overflow a short landscape screen.
2. **Stacking order and anchor clearance:** If the page has a fixed/sticky site header (or sticky `.chapter-nav`), confirm `.reading-progress` has a `z-index` above it and that `scroll-margin-top: 5rem` clears the total fixed chrome height.
3. **`vh` fallback (only if needed):** Evergreen browsers all support `svh`, so you only need `100vh`/`70vh` fallback declarations before the `svh` rules if your support matrix includes older browsers.
