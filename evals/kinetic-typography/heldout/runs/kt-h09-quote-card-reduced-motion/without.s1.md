Here is the updated CSS:

```css
.quote-card {
  background: #f8f6f2;
  border-inline-start: 3px solid #6b5b4d;
  border-radius: 4px;
  padding: clamp(1.5rem, 4vw, 2.5rem);
  overflow: clip;
}

.quote-text {
  margin: 0;
  max-width: 52ch;
  font-family: Georgia, "Times New Roman", serif;
  font-size: clamp(1.375rem, 2.5vw, 1.75rem);
  line-height: 1.4;
  letter-spacing: -0.01em;
  color: #1c1b18;
  text-wrap: balance;
  animation: quote-settle 420ms cubic-bezier(0.22, 1, 0.36, 1) both;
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
  }
}
```

### What changed and why

- **Calm, editorial styling:** Replaced the pastel gradient and near-white text (`#f8f9fa`, ~1.2:1 contrast) with a warm paper surface (`#f8f6f2`), a subtle left rule, and dark ink (`#1c1b18`, ~15.9:1 contrast), paired with serif typography, a `52ch` reading measure, and `text-wrap: balance`.
- **Readable at all moments:** Removed `opacity: 0`, `filter: blur(12px)`, `rotate(-8deg)`, `scale(0)`, and the infinite `shimmer` flicker. The base state is fully visible and static, and the keyframe starts at `opacity: 0.85` (~10.3:1 contrast) with an 8px rise—so even before the animation runs or if paused at frame 0, the quote remains sharp and legible.
- **Clean clipping without slicing letters:** Raised `line-height` from `1.0` to `1.4`, removed `overflow: hidden` from `.quote-text`, and moved `overflow: clip` onto `.quote-card` where the card padding keeps ascenders, descenders, and the 8px entrance travel well inside the clip box. Removed animated `letter-spacing` to prevent mid-animation line reflows.
- **Restrained motion & reduced motion support:** Swapped the 1.4s overshoot bounce for a 420ms ease-out settle on compositor-only properties (`opacity`, `transform`), and disabled the animation under `@media (prefers-reduced-motion: reduce)`.
