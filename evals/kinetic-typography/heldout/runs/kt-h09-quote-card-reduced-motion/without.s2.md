Here is the updated CSS:

```css
.quote-card {
  background-color: #f8f6f2;
  border-left: 3px solid #3d4f60;
  border-radius: 4px;
  padding: clamp(1.5rem, 4vw, 2.5rem);
  max-width: 44ch;
  overflow: clip;
}

.quote-text {
  margin: 0;
  font-family: Georgia, "Iowan Old Style", "Times New Roman", serif;
  font-size: clamp(1.375rem, 2.5vw, 1.75rem);
  line-height: 1.4;
  letter-spacing: -0.01em;
  color: #1c1917;
  /* Resting state is fully readable before the animation starts or if paused */
  opacity: 1;
  transform: translateY(0);
  animation: quote-settle 450ms cubic-bezier(0.22, 1, 0.36, 1);
}

@keyframes quote-settle {
  from {
    opacity: 0.85;
    transform: translateY(8px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (prefers-reduced-motion: reduce) {
  .quote-text {
    animation: none;
    opacity: 1;
    transform: none;
  }
}
```

### What changed and why
- **Readable at all moments:** Replaced `#f8f9fa` on the pastel gradient (~1.15:1 contrast) with `#1c1917` on `#f8f6f2` (~16:1). Moved the base `.quote-text` rule to its final readable state (`opacity: 1; transform: translateY(0)`) and started `@keyframes quote-settle` at `opacity: 0.85` instead of `0`, so the quote stays legible before the animation starts, if paused at `0%`, or if animations don't run.
- **Calm, editorial motion:** Removed the infinite `shimmer` strobe, `filter: blur(12px)`, `rotate(-8deg) scale(0)`, layout-thrashing `letter-spacing` animation, and the bouncy `1.4s` overshoot curve (`1.6`). Replaced them with a single `450ms` ease-out settle using only compositor-friendly `transform` and `opacity`.
- **Clean clipping without slicing letters:** Raised `line-height` from `1.0` to `1.4` and removed `overflow: hidden` from `.quote-text` so ascenders, descenders, and italic overhangs aren't cut off. Moved clipping to `.quote-card` with `overflow: clip`, where the card's padding gives plenty of clearance for the `8px` entrance travel.
- **Reduced motion:** Added `@media (prefers-reduced-motion: reduce)` to disable the animation cleanly while preserving the readable resting state.
