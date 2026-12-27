Delete the entire `scroll` event listener—none of this needs JavaScript anymore. Replace the CSS with the following:

```css
/* 1. Safe, visible base styles (no JS required) */
.progress {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 4px;
  background: #b45309;
  transform-origin: left center;
  transform: scaleX(0);
  pointer-events: none;
  z-index: 100;
}

.hero {
  overflow: clip; /* Keeps the parallaxed image inside the hero frame without breaking sticky elements */
}

.hero-photo {
  display: block;
}

.chapter-card {
  opacity: 1;
  transform: none;
}

/* 2. Compositor-only keyframes (transform & opacity only) */
@keyframes reading-progress {
  from { transform: scaleX(0); }
  to   { transform: scaleX(1); }
}

@keyframes hero-parallax {
  from { transform: translateY(0); }
  to   { transform: translateY(35%); }
}

@keyframes card-reveal {
  from {
    opacity: 0;
    transform: translateY(24px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 3. Reading progress bar — kept active as a functional 1:1 scroll indicator */
@supports (animation-timeline: scroll()) {
  .progress {
    animation: reading-progress linear both;
    animation-timeline: scroll(root block);
  }
}

/* 4. Parallax & card reveals — gated on browser support + motion preference */
@supports (animation-timeline: view()) and (animation-range: entry 0% cover 30%) {
  @media (prefers-reduced-motion: no-preference) {
    .hero-photo {
      animation: hero-parallax linear both;
      animation-timeline: view();
      animation-range: exit 0% exit 100%;
    }

    .chapter-card {
      animation: card-reveal ease-out both;
      animation-timeline: view();
      animation-range: entry 0% cover 30%;
    }
  }
}
```

### What changed
- **Zero JS scroll listener:** Removed the main-thread `scroll` handler and `getBoundingClientRect()` layout reads. `scroll(root block)` drives `.progress` directly from document scroll, and `view()` drives `.hero-photo` and `.chapter-card` from their viewport visibility.
- **Compositor-only animation:** Replaced `width` on `.progress` with `transform: scaleX()` (from `transform-origin: left center`) and `top` on `.hero-photo` with `transform: translateY()`. Both now run on the GPU compositor with zero layout thrashing.
- **Bounded parallax & reveal ranges:**
  - `.hero-photo` uses `animation-range: exit 0% exit 100%` so the `35%` shift only runs while the hero exits the viewport instead of growing unbounded down the page.
  - `.chapter-card` uses `animation-range: entry 0% cover 30%` so cards start revealing as they enter the bottom edge and finish by 30% up the viewport (even on tall cards).
  - `animation-timeline` is declared **after** the `animation` shorthand (the shorthand resets `animation-timeline` to `auto`).
- **Visible by default + safe `@supports` fallback:** `.chapter-card` starts at `opacity: 1; transform: none`, and `.progress` starts at `scaleX(0)`. Browsers without scroll-driven animation support get immediately readable cards and no stuck progress bar.
- **`prefers-reduced-motion` handling:** Parallax and card translation are wrapped in `@media (prefers-reduced-motion: no-preference)`, so users with `reduce` enabled see all content immediately with no vestibular movement, while the thin `.progress` bar remains as a non-decorative 1:1 reading indicator. (Move the `.progress` rule inside the `no-preference` block too if you want it hidden under reduced motion.)
