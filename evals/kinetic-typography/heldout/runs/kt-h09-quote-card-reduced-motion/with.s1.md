```css
.quote-card {
  background: linear-gradient(135deg, #d7e3fc, #f5e6cc);
  padding: 24px 28px;
  overflow: hidden;
}

.quote-text {
  font-size: 28px;
  line-height: 1.35;
  color: #18202c;
  letter-spacing: normal;
  opacity: 1;
  transform: none;
  filter: none;
  /* Vertical cushion so descenders (g, j, p, q, y) and accents never clip */
  padding-block: 0.12em 0.22em;
  margin-block: -0.12em -0.22em;
}

@media (prefers-reduced-motion: no-preference) {
  .quote-text {
    animation: quote-enter 0.36s cubic-bezier(0.22, 1, 0.36, 1) 1;
  }
}

@keyframes quote-enter {
  from {
    transform: translateY(0.45em);
    opacity: 0.65;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

@media (prefers-reduced-motion: reduce) {
  .quote-text {
    animation: none;
    transform: none;
    opacity: 1;
  }
}
```

### What changed and why
- **Readable at every moment:** Removed base `opacity: 0`, `scale(0)`, `rotate(-8deg)`, `blur(12px)`, and `letter-spacing: 0.4em` so the quote renders legibly before animations run, on print, or if animations fail. Keeping the `from` state at `opacity: 0.65` with a short `0.45em` rise keeps contrast above `4.5:1` even if paused at `t = 0`, and omitting `fill-mode: backwards` keeps the resting state visible during any future delay.
- **Editorial contrast:** Switched `#f8f9fa` (near-white on pale pastel, ~1.3:1) to `#18202c` (~12.7:1 across the gradient, ~4.6:1 even at the `0.65` starting keyframe).
- **Calm, single-beat motion:** Replaced the 1.4s bouncy overshoot (`cubic-bezier(.17,.89,.32,1.6)`), stacked transforms/blur/tracking reflow, and infinite `shimmer` pulse with one 360 ms ease-out compositor-only entrance (`transform` + `opacity`) that settles still.
- **Clean clipping without sheared letters:** Raised `line-height` from `1.0` to `1.35`, moved `overflow: hidden` to `.quote-card`, and added `padding-block` / negative `margin-block` clearance on `.quote-text` so descenders (`g, j, p, q, y`) and diacritics never get cut off.
- **Reduced motion:** Scoped the animation to `@media (prefers-reduced-motion: no-preference)` with an explicit `reduce` override that renders static, full-contrast text immediately.

*Assumptions: adult web audience, Latin script, CSS-only drop-in using the existing `.quote-card` and `.quote-text` classes, honoring system `prefers-reduced-motion`.*
