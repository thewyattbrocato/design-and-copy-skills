Here is the updated CSS with targeted fixes for all four issues:

```css
.page {
  min-height: 100vh;  /* Fallback */
  min-height: 100dvh; /* Adapts as mobile browser toolbars show/hide */
  display: flex;
  flex-direction: column;
  /* Keeps bottom page content from hiding behind the fixed checkout bar */
  padding-bottom: calc(56px + env(safe-area-inset-bottom, 0px));
}

.chip {
  padding: 6px 10px;
  font-size: 13px;
  border: 1px solid #cbd5e1;
  touch-action: manipulation; /* Avoids double-tap zoom delay */
}

/* Only apply hover styles on devices with a real hover pointer */
@media (hover: hover) and (pointer: fine) {
  .chip:hover {
    background: #1e293b;
    color: #fff;
  }
}

/* Immediate tap feedback on touch screens; use a class/ARIA state for selected chips */
.chip:active,
.chip[aria-pressed="true"] {
  background: #1e293b;
  color: #fff;
}

.carousel {
  display: flex;
  overflow-x: auto;
  gap: 12px;
  overscroll-behavior-x: contain; /* Stops edge swipes from triggering browser back/forward */
  scroll-snap-type: x proximity;  /* Smooth, controlled horizontal snapping */
  -webkit-overflow-scrolling: touch;
}

.carousel > * {
  flex: 0 0 auto;
  scroll-snap-align: start;
}

.phone-input {
  font-size: 16px; /* >= 16px prevents iOS Safari auto-zoom on focus */
  padding: 8px 10px;
  width: 100%;
  box-sizing: border-box;
}

.checkout-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  min-height: 56px; /* Replaces fixed height so safe-area padding doesn't clip content */
  padding: 8px 16px calc(8px + env(safe-area-inset-bottom, 0px));
  box-sizing: border-box;
}
```

> **HTML prerequisite for #3:** Make sure your `<meta name="viewport">` tag includes `viewport-fit=cover` so `env(safe-area-inset-bottom)` resolves to a non-zero value on iPhones with a home bar:
> ```html
> <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
> ```

---

### Why Each Fix Works

1. **Sticky hover on chips → `@media (hover: hover) and (pointer: fine)`**
   Mobile browsers emulate `:hover` on tap and keep it stuck until the user taps somewhere else. Scoping `:hover` to hover-capable pointers prevents touch taps from triggering it, while `:active` (and an explicit selected state like `[aria-pressed="true"]`) handles touch feedback cleanly.

2. **Safari auto-zooming the phone input → `font-size: 16px`**
   iOS Safari automatically zooms in when focusing any form control whose computed `font-size` is under `16px` (yours was `14px`), and doesn't zoom back out on blur. Setting `font-size: 16px` disables the auto-zoom without hurting accessibility by disabling pinch-to-zoom.

3. **Clipped / jumping checkout bar → `100dvh` + `min-height` + `env(safe-area-inset-bottom)`**
   - `100vh` ignores the expanding/collapsing mobile URL bar, which causes layout jumps when the toolbar hides. `100dvh` dynamically tracks the actual visible viewport height.
   - A fixed `height: 56px` at `bottom: 0` overlaps the iPhone home indicator. Switching to `min-height: 56px` and adding `env(safe-area-inset-bottom)` to `padding-bottom` expands the bar's background behind the home bar while pushing the buttons above it.

4. **Accidental back-swipe & awkward carousel scrolling → `overscroll-behavior-x: contain` + scroll snap**
   `overscroll-behavior-x: contain` stops horizontal scroll chaining at the left/right edges of `.carousel`, so swiping past the start or end won't trigger the browser's back/forward gesture. Pairing it with `scroll-snap-type: x proximity` and `scroll-snap-align: start` (with `flex: 0 0 auto` on items) gives touch swipes crisp, predictable stops without blocking vertical page scrolling.
