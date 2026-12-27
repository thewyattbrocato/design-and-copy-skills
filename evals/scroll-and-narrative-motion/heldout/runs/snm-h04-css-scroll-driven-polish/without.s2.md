You can **delete the entire `scroll` event listener** and replace it with pure CSS.

### Modernized CSS

```css
/* 1. Safe, visible base styles (no JS required) */
.progress {
  display: none;
  position: fixed;
  inset-block-start: 0;
  inset-inline: 0;
  block-size: 4px;
  background: #b45309;
  transform-origin: left center;
  z-index: 100;
  pointer-events: none;
}

.chapter-card {
  /* Visible by default when scroll-driven animations aren't supported */
  opacity: 1;
}

/* Wrap .hero-photo in a container with overflow: clip so parallax
   never bleeds over the next section */
.hero-frame {
  overflow: clip;
}

.hero-photo {
  display: block;
}

/* 2. Reading progress bar (1:1 scroll indicator, compositor-only) */
@supports (animation-timeline: scroll()) {
  .progress {
    display: block;
    animation: reading-progress linear both;
    /* Must come after the `animation` shorthand */
    animation-timeline: scroll(root block);
  }
}

/* 3. View-driven reveal & parallax (only when motion is allowed) */
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) and (animation-range: entry 0% cover 25%) {
    .chapter-card {
      animation: chapter-reveal ease-out both;
      animation-timeline: view();
      animation-range: entry 0% cover 25%;
    }

    .hero-photo {
      animation: hero-parallax linear both;
      animation-timeline: view();
      animation-range: exit 0% exit 100%;
    }
  }
}

/* 4. Reduced motion: no parallax, no slide—optional gentle fade only
      (delete this block if you prefer cards to appear immediately) */
@media (prefers-reduced-motion: reduce) {
  @supports (animation-timeline: view()) and (animation-range: entry 0% cover 25%) {
    .chapter-card {
      animation: chapter-fade ease-out both;
      animation-timeline: view();
      animation-range: entry 0% cover 25%;
    }
  }
}

@keyframes reading-progress {
  from {
    transform: scaleX(0);
  }
  to {
    transform: scaleX(1);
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

@keyframes chapter-fade {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

@keyframes hero-parallax {
  from {
    transform: translateY(0);
  }
  to {
    transform: translateY(25%);
  }
}
```

### What changed

- **Zero JS scroll listener:** Removed `window.addEventListener('scroll', ...)` and all per-frame `getBoundingClientRect()` / `scrollHeight` layout reads. Everything runs off the main thread via native `scroll(root block)` and `view()` timelines.
- **Compositor-only properties:**
  - `.progress` animates `transform: scaleX(0 → 1)` instead of `width: 0% → 100%`.
  - `.hero-photo` animates `transform: translateY(0 → 25%)` instead of `top`.
  - `.chapter-card` animates `opacity` and a tighter `translateY(24px → 0)`.
- **Visible base content & `@supports` gating:** `.chapter-card` is no longer hidden in base CSS, and `.progress` stays `display: none` unless `@supports (animation-timeline: scroll())` passes—so unsupported browsers get readable content without a stuck progress bar.
- **Correct `animation-range` & shorthand ordering:** `animation-timeline` and `animation-range` are declared *after* the `animation` shorthand (which otherwise resets them). `entry 0% cover 25%` finishes the card reveal shortly after it enters the viewport, even for tall cards, and `exit 0% exit 100%` drives the hero parallax as the hero scrolls out.
- **`prefers-reduced-motion` support:** Parallax and vertical translation are gated behind `prefers-reduced-motion: no-preference`. Under `reduce`, the hero stays static, cards use a subtle opacity-only fade (or appear immediately if you drop block 4), and the 4px reading bar remains as a non-vestibular 1:1 scroll indicator.
