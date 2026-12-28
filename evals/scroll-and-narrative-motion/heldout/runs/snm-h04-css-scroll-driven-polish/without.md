Delete the `scroll` event listener completely—all three effects can run off the main thread in pure CSS:

```css
/* Base styles: content is visible and usable with zero JS */
.progress {
  position: fixed;
  inset-block-start: 0;
  inset-inline: 0;
  height: 4px;
  background: #b45309;
  transform-origin: left center;
  transform: scaleX(0);
  pointer-events: none;
  z-index: 100;
  /* Hidden unless native scroll-driven animations are supported */
  display: none;
}

/* Recommended on the hero's parent wrapper so parallax doesn't overlap content below */
.hero-wrapper {
  overflow: clip;
}

.hero-photo {
  display: block;
}

.chapter-card {
  /* Visible by default—never trapped at opacity: 0 if JS or CSS features are unavailable */
  opacity: 1;
  transform: none;
}

/* Compositor-only keyframes (transform and opacity only) */
@keyframes reading-progress {
  from {
    transform: scaleX(0);
  }
  to {
    transform: scaleX(1);
  }
}

@keyframes hero-parallax {
  from {
    transform: translateY(0);
  }
  to {
    transform: translateY(35%);
  }
}

@keyframes chapter-reveal {
  from {
    opacity: 0;
    transform: translateY(24px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 1. Reading progress bar (functional indicator, tied to root scroll) */
@supports (animation-timeline: scroll()) {
  .progress {
    display: block;
    animation: reading-progress linear both;
    animation-timeline: scroll(root block);
  }
}

/* 2. Hero parallax & chapter reveals (disabled for prefers-reduced-motion: reduce) */
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) and (animation-range: entry 0% cover 25%) {
    .hero-photo {
      animation: hero-parallax linear both;
      animation-timeline: view();
      animation-range: exit 0% exit 100%;
    }

    .chapter-card {
      animation: chapter-reveal ease-out both;
      animation-timeline: view();
      animation-range: entry 0% cover 25%;
    }
  }
}
```

### What changed

- **Removed the JS scroll listener:** Eliminates main-thread scroll jank and layout thrashing (`getBoundingClientRect()`, `scrollHeight`, and inline style writes on every scroll frame).
- **Compositor-only properties:** Replaced `width` on `.progress` with `transform: scaleX()` and `top` on `.hero-photo` with `transform: translateY()`, so animations run on the GPU without triggering layout or paint.
- **Native scroll timelines (`scroll()` & `view()`):**
  - `.progress` maps 1:1 to document scroll via `scroll(root block)` and `linear` easing.
  - `.hero-photo` translates smoothly as it leaves the viewport (`animation-range: exit 0% exit 100%`), matching the original `0.35` parallax ratio.
  - `.chapter-card` reveals as it enters the viewport (`animation-range: entry 0% cover 25%`), which works reliably for both short and tall cards.
  - `animation-timeline` is declared **after** the `animation` shorthand so the shorthand doesn't reset it to `auto`.
- **Safe progressive enhancement (`@supports`):** Cards are visible by default without JS, and `.progress` stays `display: none` in browsers that don't support `animation-timeline: scroll()` rather than sitting stuck at `0%`.
- **Reduced motion (`prefers-reduced-motion`):** Vestibular triggers (parallax and sliding card reveals) are gated behind `prefers-reduced-motion: no-preference`, so users with `reduce` enabled see static, immediately visible content. The 4px reading progress bar remains active as a non-vestibular functional indicator (move its `@supports` block inside the `no-preference` media query if you prefer to hide it too).
