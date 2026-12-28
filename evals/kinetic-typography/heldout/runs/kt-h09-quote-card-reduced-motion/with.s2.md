```css
.quote-card {
  background: linear-gradient(135deg, #d7e3fc, #f5e6cc);
  padding: 28px 32px;
  overflow: hidden;
}

.quote-text {
  margin: 0;
  font-size: 28px;
  line-height: 1.3;
  color: #1a2233;
  letter-spacing: normal;
  /* Vertical cushion so ascenders, descenders (g, j, p, q, y), and diacritics
     never shear if clipped by a mask or tight wrapper */
  padding-block: 0.12em 0.22em;
  margin-block: -0.12em -0.22em;
  /* Fully readable resting state before animations run, when paused, or in print */
  opacity: 1;
  transform: none;
}

@media (prefers-reduced-motion: no-preference) {
  .quote-text {
    animation: quote-enter 0.36s cubic-bezier(0.22, 1, 0.36, 1);
  }
}

@keyframes quote-enter {
  from {
    /* Short vertical rise + readable opacity floor so text stays legible even if paused at t=0 */
    transform: translateY(0.4em);
    opacity: 0.6;
  }
  to {
    transform: translateY(0);
    opacity: 1;
  }
}

@media (prefers-reduced-motion: reduce), print {
  .quote-text {
    animation: none;
    transform: none;
    opacity: 1;
  }
}
```

*Assumptions: adult audience, Latin script, web/CSS output, system `prefers-reduced-motion` honored.*

### What changed and why
- **Contrast:** Replaced `#f8f9fa` (~1.2:1 on the pastel gradient) with `#1a2233` (>11:1 against both `#d7e3fc` and `#f5e6cc`, and still >5.5:1 at the `0.6` starting opacity).
- **Readable at all moments:** Removed the hidden base state (`opacity: 0`, `scale(0)`, `blur(12px)`, `letter-spacing: 0.4em`). The resting rule is fully visible, and the `from` keyframe keeps an `opacity: 0.6` floor so even a paused animation at `t=0` remains legible.
- **Clean clipping without sheared glyphs:** Raised `line-height` from `1.0` to `1.3`, moved `overflow: hidden` to `.quote-card`, and added balanced vertical padding/negative margin (`padding-block: 0.12em 0.22em; margin-block: -0.12em -0.22em;`) to clear descenders and diacritics.
- **Calm editorial motion:** Replaced the stacked spin/scale/blur/tracking bounce (`1.4s` overshoot) and infinite `shimmer` loop with a single compositor-friendly `0.36s` ease-out rise (`transform` + `opacity`) that settles cleanly and stops.
- **Reduced motion & print:** Scoped the entrance to `@media (prefers-reduced-motion: no-preference)` and explicitly disabled animation under `prefers-reduced-motion: reduce` and `print`.
