Delete the entire `window.addEventListener('scroll', ...)` script—this version needs **zero JavaScript**.

```css
/* Base state: readable without JS, in unsupported browsers, and under reduced motion */
.progress {
  position: fixed;
  inset: 0 0 auto 0;
  block-size: 4px;
  background: #b45309;
  transform-origin: 0 50%;
  transform: scaleX(0);
  display: none;
  pointer-events: none;
  z-index: 100;
}

.chapter-card {
  opacity: 1;
  transform: none;
}

/* Clip the hero container (not the whole page) so subtle parallax never bleeds over copy */
.hero {
  overflow: clip;
}

.hero-photo {
  display: block;
  transform: none;
}

/* Progressive enhancement: only run scroll-driven motion when supported AND motion is allowed */
@supports (animation-timeline: scroll()) {
  @media (prefers-reduced-motion: no-preference) {
    .progress {
      display: block;
      animation: progress-grow linear both;
      animation-timeline: scroll(root block);
    }
  }
}

@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .chapter-card {
      animation: chapter-reveal linear both;
      animation-timeline: view();
      animation-range: entry 0% cover 30%;
    }

    .hero-photo {
      animation: hero-drift linear both;
      animation-timeline: view();
      animation-range: exit 0% exit 100%;
    }
  }
}

@keyframes progress-grow {
  from { transform: scaleX(0); }
  to   { transform: scaleX(1); }
}

@keyframes chapter-reveal {
  from {
    opacity: 0.25;
    transform: translateY(1.25rem);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes hero-drift {
  from { transform: translateY(0); }
  to   { transform: translateY(15%); }
}
```

### What changed

- **Zero JS scroll listener:** Replaced `scroll` event math and per-frame `getBoundingClientRect()` layout reads with native `scroll(root block)` and `view()` timelines that run off the main thread on the compositor.
- **Compositor-only properties:** Switched `.progress` from `width` to `transform: scaleX()` (anchored at `0 50%`) and `.hero-photo` from `top` to `transform: translateY()`, eliminating layout thrashing.
- **Bounded, calmer parallax:** Scoped `.hero-photo` to `exit 0% exit 100%` with a modest `15%` single-direction shift inside `overflow: clip`, instead of shifting it across the entire document at `0.35×` scroll. (Using `overflow: clip` rather than `overflow: hidden` also avoids breaking any `position: sticky` chapter stages.)
- **Visible base content & `@supports`:** `.chapter-card` starts at `opacity: 1; transform: none;` and `.progress` stays hidden unless `@supports (animation-timeline: ...)` passes, so cards are never trapped invisible without JS or in older browsers. `animation-range: entry 0% cover 30%` ensures cards finish settling well before the middle of the viewport.
- **WCAG 2.3.3 reduced motion:** Wrapping every timeline in `@media (prefers-reduced-motion: no-preference)` ensures users with `prefers-reduced-motion: reduce` get static, fully visible chapters, no hero parallax, and no scrubbed progress bar.

*(If your sticky chapter wrapper is sized to the viewport, use `min-block-size: 100vh; min-block-size: 100svh;` and `overflow-x: clip` on ancestors so mobile browser bars don't cause jump or unstick the stage.)*
