```css
.quote-card {
  background: linear-gradient(135deg, #d7e3fc, #f5e6cc);
  padding: 24px 28px;
}

/* Optional mask wrapper around .quote-text for a clean baseline clip */
.quote-mask {
  overflow: hidden;
  padding-block: 0.15em 0.25em;
  margin-block: -0.15em -0.25em;
}

/* Visible and legible by default (before JS/animations run, if paused, or in print) */
.quote-text {
  margin: 0;
  font-size: 28px;
  line-height: 1.3;
  color: #1a1d24; /* >13:1 contrast against both gradient stops */
  opacity: 1;
  transform: none;
}

/* Progressive entrance: add .is-animating to .quote-card when triggering the reveal
   (or target .quote-text directly for a pure-CSS mount animation) */
@media (prefers-reduced-motion: no-preference) {
  .quote-card.is-animating .quote-text {
    animation: quote-rise 0.36s cubic-bezier(0.22, 1, 0.36, 1) both;
  }
}

@keyframes quote-rise {
  from {
    transform: translateY(0.45em);
    opacity: 0;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

@media (prefers-reduced-motion: reduce), print {
  .quote-card.is-animating .quote-text {
    animation: none;
    transform: none;
    opacity: 1;
  }
}
```

### What was fixed
- **Contrast:** Replaced `#f8f9fa` (~1.2:1 on the pastel gradient) with `#1a1d24` (>13:1 across `#d7e3fc` and `#f5e6cc`, well above WCAG AA).
- **Calm, editorial motion:** Replaced the stacked `rotate`, `scale(0)`, `blur(12px)`, reflow-heavy `letter-spacing` sweep, bouncy overshoot easing, and infinite `shimmer` opacity pulse with a single compositor-only `0.36s` ease-out vertical rise (`0.45em`) + opacity settle.
- **Readable resting state:** Removed `opacity: 0`, `scale(0)`, and `blur(12px)` from `.quote-text` so the quote renders at full contrast before animations trigger, if scripts fail, or when printed. Toggle `.is-animating` on `.quote-card` to play the reveal (or drop `.is-animating` from the selector if you want it to run on initial CSS paint without JS).
- **Clean clipping without sheared glyphs:** Raised `line-height` from `1.0` to `1.3` and moved `overflow: hidden` to a `.quote-mask` wrapper with `padding-block: 0.15em 0.25em` (offset by negative `margin-block`) so descenders (`g, j, p, q, y`) and diacritics (`É, Å`) clear the clip edge without shifting layout spacing.
- **Reduced motion:** Gated the animation inside `@media (prefers-reduced-motion: no-preference)` with an explicit `@media (prefers-reduced-motion: reduce)` reset to static, full-contrast text.

*Assumptions: adult web audience, Latin script, desktop/mobile CSS rendering, system `prefers-reduced-motion` honored.*
