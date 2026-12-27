Remove the entire `window.addEventListener('scroll', ...)` block—none of this needs JavaScript. Replace the CSS with:

```css
/* Base state: visible, static, and safe without JS or scroll-timeline support */
.progress {
  position: fixed;
  inset: 0 0 auto 0;
  height: 4px;
  background: #b45309;
  transform-origin: 0 50%;
  transform: scaleX(0);
  display: none;
  pointer-events: none;
  z-index: 10;
}

/* Keep parallax clipped to the hero frame without breaking position: sticky */
.hero {
  overflow: clip;
}

.hero-photo {
  display: block;
  transform: none;
}

.chapter-card {
  opacity: 1;
  transform: none;
}

/* Document reading progress bar */
@supports (animation-timeline: scroll()) {
  @media (prefers-reduced-motion: no-preference) {
    .progress {
      display: block;
      animation: progress-grow linear both;
      animation-timeline: scroll(root block);
    }
  }
}

/* Viewport-driven hero parallax and chapter reveals */
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .hero-photo {
      animation: hero-parallax linear both;
      animation-timeline: view();
      animation-range: exit 0% exit 100%;
    }

    .chapter-card {
      animation: chapter-reveal linear both;
      animation-timeline: view();
      animation-range: entry 0% cover 30%;
    }
  }
}

@keyframes progress-grow {
  from { transform: scaleX(0); }
  to   { transform: scaleX(1); }
}

@keyframes hero-parallax {
  from { transform: translateY(0); }
  to   { transform: translateY(15%); }
}

@keyframes chapter-reveal {
  from {
    opacity: 0.25;
    transform: translateY(1.5rem);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

### What changed

- **Zero JS scroll listener:** Replaced the `scroll` handler and per-frame `getBoundingClientRect()` layout reads with native `animation-timeline: scroll(root block)` and `view()`, moving all work off the main thread onto the compositor.
- **Compositor-only properties:** Switched `.progress` from `width` to `transform: scaleX()` (anchored with `transform-origin: 0 50%`) and `.hero-photo` from `top` to a bounded `transform: translateY(15%)` inside an `overflow: clip` hero container (keeping parallax modest and preventing `overflow: hidden` from breaking any `position: sticky` chapters).
- **Visible base content + progressive enhancement:** `.chapter-card` now defaults to `opacity: 1; transform: none;` so cards are never trapped invisible if JS fails or a browser lacks scroll-timeline support. Each effect is gated behind `@supports (animation-timeline: scroll())` or `@supports (animation-timeline: view())`, and `.progress` stays hidden when unsupported instead of showing a stuck bar.
- **Proper `animation-range` pacing:** `.chapter-card` finishes revealing by `cover 30%` (well before reaching mid-screen) and `.hero-photo` only shifts across `exit 0% exit 100%` as the hero scrolls out of view.
- **WCAG 2.3.3 reduced motion:** Wrapping all scroll-driven animations in `@media (prefers-reduced-motion: no-preference)` automatically disables scrubbed progress, parallax, and travel under `prefers-reduced-motion: reduce`, leaving every chapter immediately readable and static.

*Assumptions: `.hero-photo` sits inside a `.hero` wrapper at the top of the page, and `.chapter-card` elements animate themselves on entry (if a scrolling chapter needs to drive a sibling sticky visual, hoist a named `view-timeline-name` on the chapter with `timeline-scope` on their shared parent).*
