Here are the targeted CSS fixes for all four issues:

```css
.page {
  min-height: 100vh;  /* fallback for older browsers */
  min-height: 100dvh;
  display: flex;
  flex-direction: column;
}

.chip {
  padding: 6px 10px;
  font-size: 13px;
  border: 1px solid #cbd5e1;
}

@media (hover: hover) and (pointer: fine) {
  .chip:hover {
    background: #1e293b;
    color: #fff;
  }
}

.chip:active {
  background: #1e293b;
  color: #fff;
}

.carousel {
  display: flex;
  overflow-x: auto;
  gap: 12px;
  overscroll-behavior-x: contain;
  scroll-snap-type: x proximity;
  touch-action: pan-x pan-y;
}

.carousel > * {
  flex-shrink: 0;
  scroll-snap-align: start;
}

.phone-input {
  font-size: 16px;
  padding: 8px 10px;
  width: 100%;
}

.checkout-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  min-height: 56px;
  padding: 8px 16px calc(8px + env(safe-area-inset-bottom, 0px));
  box-sizing: border-box;
}
```

### Why each fix works

1. **Sticky hover on filter chips → `@media (hover: hover) and (pointer: fine)` + `:active`**
   - Touch browsers emulate `:hover` on tap and keep it applied until the user taps elsewhere. Scoping `:hover` to devices with a true hover-capable pointer prevents touch taps from getting stuck, while `:active` gives brief press feedback only while a finger is down.

2. **Safari auto-zooming on the phone input → `font-size: 16px`**
   - iOS Safari automatically zooms the viewport whenever a focused input has a computed `font-size` below `16px` (your `14px` triggers this) and does not zoom back out on blur. Setting it to `16px` prevents the zoom without breaking accessibility (unlike disabling zoom in the viewport meta tag).

3. **Checkout bar clipped by home bar / jumping with browser chrome → `100dvh` + `env(safe-area-inset-bottom)`**
   - `100vh` uses the *large* viewport height (assuming the address bar is hidden), causing layout shifts and jumps when mobile browser toolbars expand or collapse. `100dvh` dynamically matches the actual visible viewport height.
   - Replacing fixed `height: 56px` with `min-height: 56px` and adding `env(safe-area-inset-bottom, 0px)` to `padding-bottom` pushes the bar's content above the iPhone home indicator instead of clipping it.
   - **One HTML requirement:** make sure your viewport meta tag includes `viewport-fit=cover` so iOS exposes non-zero `env(safe-area-inset-*)` values:
     ```html
     <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
     ```

4. **Accidental back navigation and awkward carousel swiping → `overscroll-behavior-x: contain` + scroll snap**
   - `overscroll-behavior-x: contain` stops horizontal scroll chaining at the left/right edges of `.carousel`, preventing edge swipes from triggering the browser's back/forward gesture.
   - `scroll-snap-type: x proximity` with `scroll-snap-align: start` and `flex-shrink: 0` on children keeps items from squishing and makes horizontal scrolling land cleanly on cards.
   - `touch-action: pan-x pan-y` allows both horizontal carousel swipes and vertical page scrolling while disabling double-tap/pinch interference inside the strip (avoid `pan-x` alone, which would block vertical scrolling when a user's finger starts on the carousel).
