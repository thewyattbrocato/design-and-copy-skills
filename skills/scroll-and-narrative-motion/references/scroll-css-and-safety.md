# Scroll CSS, transitions, and safety

Load this when writing CSS scroll-driven animations, editorial view transitions, pointer-linked effects, native-scroll rules, or WCAG 2.3.3 reduced-motion fallbacks.

## Native CSS scroll-driven animations first

CSS scroll-driven animations run off the main thread on the compositor and reached cross-browser baseline support across Chromium, Safari, and Firefox. Prefer them over `window.addEventListener('scroll', ...)` for progress indicators, scroll-linked transforms, and sticky visual shifts.

### Document progress bar (`scroll()`)

Use `transform: scaleX()` instead of animating `width`:

```css
.progress-bar {
  position: fixed;
  inset: 0 0 auto 0;
  block-size: 3px;
  transform-origin: 0 50%;
  transform: scaleX(0);
  display: none;
}

@supports (animation-timeline: scroll()) {
  @media (prefers-reduced-motion: no-preference) {
    .progress-bar {
      display: block;
      animation: bar-grow linear both;
      animation-timeline: scroll(root block);
    }
  }
}

@keyframes bar-grow {
  from { transform: scaleX(0); }
  to { transform: scaleX(1); }
}
```

### Viewport-linked reveals and ranges (`view()` + `animation-range`)

Keep base elements fully visible (`opacity: 1; transform: none;`) so unsupported browsers, no-JS loads, and reduced-motion users never see blank space. Scope scroll animation strictly inside `@supports` and `prefers-reduced-motion: no-preference`, and bound it with `animation-range` so the reveal finishes well before the element reaches the middle of the screen:

```css
.story-card {
  opacity: 1;
  transform: none;
}

@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .story-card {
      animation: card-rise linear both;
      animation-timeline: view();
      animation-range: entry 0% cover 30%;
    }
  }
}

@keyframes card-rise {
  from { opacity: 0.25; transform: translateY(1.25rem); }
  to { opacity: 1; transform: translateY(0); }
}
```

### Driving a sticky sibling stage (`view-timeline-name` + `timeline-scope`)

By default, a named timeline is visible only to its own descendants. When a scrolling step must drive a sibling sticky visual inside a shared wrapper, hoist the timeline name on the common parent with `timeline-scope`:

```css
.feature-band {
  timeline-scope: --step-two;
}
.step-two {
  view-timeline-name: --step-two;
  view-timeline-axis: block;
}
.stage-layer-two {
  animation: layer-focus linear both;
  animation-timeline: --step-two;
  animation-range: entry 20% exit 80%;
}
```

### When a JS scroll engine earns its weight

Reach for JS (`IntersectionObserver` for discrete beat states, or a dedicated scroll timeline library) only when you must scrub `<canvas>`/`<video>` frames, synchronize multiple pinned panels with dynamic measurements, or trigger non-CSS state (such as updating an `aria-current` chapter nav link). Never load a scroll library just for a progress bar or fade-in.

## Native scroll honesty vs scroll-jacking

Default strictly to native OS scrolling:
- **Never intercept `wheel` or `touchmove` with `preventDefault()`** to substitute virtual scroll interpolation or sluggish lerp glides. Hijacked scrolling breaks trackpad inertia, scrollbar thumb dragging, accessibility switches, find-in-page jumps, and reader trust.
- If a design calls for discrete section alignment on a short gallery, use native CSS `scroll-snap-type: y proximity` (never `mandatory` on tall text sections that can clip or trap content).

## Editorial multi-page view transitions

Multi-page editorial stories (such as a cover index linking into individual chapter HTML documents) do not need an SPA framework to feel continuous:

```css
@view-transition {
  navigation: auto;
}

.lead-photo {
  view-transition-name: feature-cover;
  view-transition-class: editorial-media;
}

::view-transition-group(.editorial-media) {
  animation-duration: 280ms;
  animation-timing-function: ease-out;
}
```

Guardrails:
- **Unique names on screen:** two visible elements on the same page may never share the same `view-transition-name` at transition time, or the transition aborts. Assign the matching name only to the active card or uniquely per item (e.g., `chapter-1-cover` matching the chapter 1 hero).
- **Keep durations brief** (~200–350 ms as a starting point) and preserve standard browser back/forward history and deep links.
- **Fallback gracefully:** browsers without cross-document view transitions simply perform a clean standard navigation with zero broken state.

## Pointer-linked motion and parallax bounds

Parallax, 3D tilt, and magnetic cursor pull sit on the highest vestibular and usability risk tier:
- **Keep off reading surfaces.** Never place opposing-direction parallax layers behind prose, never tilt body text or pull quotes in 3D, and never pull clickable links or buttons away from the pointer someone is aiming at.
- **Cap speed and depth.** If a hero accent uses subtle parallax, keep speed differences modest (for example `<= 0.15–0.25×` scroll rate), move in a single coherent direction, and confine it to a bounded container (`overflow: clip`) rather than the whole document.
- **Gate strictly to fine hover pointers:** wrap pointer-driven effects in `@media (hover: hover) and (pointer: fine)` (and matching `window.matchMedia` checks in JS) so phones, tablets, and coarse pointers never trigger stuck hover states or wasted listeners.

## WCAG 2.3.3 reduced motion and no-JS resilience

Under **WCAG 2.3.3 (Animation from Interactions)**, motion triggered by scrolling, hovering, or moving a pointer is *not* exempt from reduced-motion settings—large scroll-scrubbed movements, zooms, and opposing parallax are primary triggers for vestibular discomfort.

When `@media (prefers-reduced-motion: reduce)` matches:
- **Disable scrubbed travel, parallax, 3D tilt, and magnetic pull completely.**
- **Collapse tall pinned runways** (`min-block-size: auto` or static stacked beats) or present clean stepped states with explicit chapter/Previous-Next buttons so readers inspect every state without movement.
- **Simplify view transitions** to a short opacity cross-fade (~120–150 ms) or instant swap, removing spatial morphs and slides:

```css
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*),
  ::view-transition-old(*),
  ::view-transition-new(*) {
    animation-duration: 120ms;
  }
  ::view-transition-group(.editorial-media) {
    animation: none;
  }
}
```

- **Keep an on-page toggle only as an extra** for unusually ambitious interactive pieces—never as a substitute for honoring the OS `prefers-reduced-motion` setting by default.
