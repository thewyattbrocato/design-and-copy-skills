### CSS (copy-ready)

```css
/* Base styles: visible, static, and readable with zero JS */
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

/* Optional wrapper around .hero-photo to contain parallax without breaking position: sticky */
.hero-media {
  overflow: clip;
}

.hero-photo {
  display: block;
  transform: none;
}

/* Progressive enhancement: compositor-only CSS scroll-driven animations */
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
      animation: hero-parallax linear both;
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

@keyframes hero-parallax {
  from { transform: translateY(0); }
  to   { transform: translateY(15%); }
}
```

### JavaScript

Delete the entire `window.addEventListener('scroll', ...)` block—no JS is needed.

---

### What changed

- **Removed the scroll listener and layout thrashing:** Replaced `scroll` events, `getBoundingClientRect()`, and DOM writes with native `scroll(root block)` (document progress) and `view()` with `animation-range` (viewport-linked chapter reveal and hero parallax), which run off the main thread on the compositor.
- **Compositor-only properties:** Swapped `width` for `transform: scaleX()` on `.progress` and `top` for `transform: translateY()` on `.hero-photo`, eliminating per-frame layout recalculations.
- **Modest, bounded parallax:** Reduced hero drift from `0.35×` scroll distance to a bounded `15%` single-direction shift over `exit 0% exit 100%`, clipped with `overflow: clip` (instead of `overflow: hidden`) so any `position: sticky` ancestors keep working.
- **Visible base content & feature detection:** `.chapter-card` defaults to `opacity: 1; transform: none;` and `.progress` stays hidden until `@supports (animation-timeline: ...)` matches, so older browsers and no-JS loads never see blank cards or a stuck bar.
- **WCAG 2.3.3 reduced-motion safety:** All scroll-driven animations are gated inside `@media (prefers-reduced-motion: no-preference)`. Users with `prefers-reduced-motion: reduce` get zero scrubbed movement or parallax while keeping every chapter immediately readable.

*Note: If a scrolling chapter card also needs to drive a sibling sticky visual, hoist a named `view-timeline-name` to their shared wrapper with `timeline-scope`.*
