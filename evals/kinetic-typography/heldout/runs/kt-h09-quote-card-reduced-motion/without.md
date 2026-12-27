Here is the fixed CSS:

```css
.quote-card {
  background: #f8f6f2;
  border-inline-start: 3px solid #b8aea0;
  padding: clamp(1.5rem, 4vw, 2.5rem);
  overflow: clip;
}

.quote-text {
  margin: 0;
  max-width: 42ch;
  font-size: clamp(1.375rem, 2.5vw, 1.75rem);
  line-height: 1.4;
  letter-spacing: -0.01em;
  color: #1b1f24;
  text-wrap: pretty;
}

@media (prefers-reduced-motion: no-preference) {
  .quote-text {
    animation: quote-settle 450ms cubic-bezier(0.22, 1, 0.36, 1);
  }
}

@keyframes quote-settle {
  from {
    opacity: 0.75;
    transform: translateY(6px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

### What changed and why
- **Readable at every moment:** Replaced `#f8f9fa` on the pastel gradient (~1.2:1 contrast) with dark ink (`#1b1f24`) on warm paper (`#f8f6f2`, ~15.5:1 contrast). Moved the entrance out of the base state so the default CSS is already fully visible (`opacity: 1`, `transform: none`) before the animation starts or if it never runs. Even if paused at frame `0%`, `opacity: 0.75` still holds ~7:1 contrast with no blur, rotation, or collapse.
- **Calm, editorial motion:** Removed the infinite `shimmer` pulse, `blur(12px)`, `rotate(-8deg) scale(0)`, animated `letter-spacing` (which causes layout reflow), and the overshoot easing. Replaced them with a single `450ms` ease-out settle using only compositor-friendly `opacity` and a `6px` vertical slide.
- **Clean clipping without cropped letters:** Raised `line-height` from `1.0` to `1.4` and removed `overflow: hidden` from `.quote-text` so ascenders, descenders, and italic overhangs are never sliced. Moved clipping to `.quote-card` with `overflow: clip` and generous padding so the card bounds the motion without creating a scroll container.
- **Reduced motion:** Gated the animation inside `@media (prefers-reduced-motion: no-preference)` so users with reduced motion enabled immediately see the static, readable quote.
