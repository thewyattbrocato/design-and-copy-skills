Here is the updated CSS (plus one viewport meta attribute needed for the iPhone home-bar inset):

```html
<!-- Required so env(safe-area-inset-bottom) is populated on iOS -->
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
```

```css
.page {
  min-height: 100vh;  /* fallback for older browsers */
  min-height: 100dvh; /* tracks dynamic browser toolbar height */
  display: flex;
  flex-direction: column;
  padding-bottom: calc(64px + env(safe-area-inset-bottom)); /* prevents content hiding under fixed bar */
}

.chip {
  min-height: 44px;
  padding: 10px 14px;
  font-size: 13px;
  border: 1px solid #cbd5e1;
  user-select: none;
  touch-action: manipulation;
  -webkit-tap-highlight-color: transparent;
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
  transform: scale(0.98);
}
.chip:focus-visible {
  outline: 2px solid #1e293b;
  outline-offset: 2px;
}

.carousel {
  display: flex;
  overflow-x: auto;
  gap: 12px;
  overscroll-behavior-x: contain;
  touch-action: pan-x pan-y;
  scroll-snap-type: x proximity;
  scroll-padding-inline: 16px;
}
.carousel > * {
  scroll-snap-align: start;
}

.phone-input {
  font-size: max(16px, 1rem); /* >= 16px prevents iOS Safari auto-zoom */
  min-height: 44px;
  padding: 10px 12px;
  width: 100%;
}

.checkout-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  min-height: 56px; /* grows cleanly with safe-area padding or larger text */
  padding: 8px 16px calc(8px + env(safe-area-inset-bottom));
}
```

### Why each fix works

1. **Sticky filter chip hover (`.chip`)** — Touch browsers emulate `:hover` on tap and keep it applied until the user taps elsewhere. Gating `:hover` inside `@media (hover: hover) and (pointer: fine)` restricts it to mouse/trackpad devices, while `:active` provides immediate press feedback on touch. (`-webkit-tap-highlight-color: transparent` removes the default gray flash, paired with `:focus-visible` for keyboard focus, and `min-height: 44px` meets the mobile touch-target floor.)
2. **Safari auto-zooming the phone input (`.phone-input`)** — iOS Safari automatically zooms the viewport whenever a focused `<input>`, `<textarea>`, or `<select>` has a computed `font-size` below `16px`. Raising it to `max(16px, 1rem)` stops the auto-zoom cleanly without resorting to `user-scalable=no` or `maximum-scale=1`, which break accessibility pinch-zoom.
3. **Checkout bar clipped by home bar or jumping (`.page`, `.checkout-bar`)** — Mobile `100vh` measures the *largest* viewport (with toolbars collapsed), so layouts jump when the browser chrome appears or hides; `100dvh` dynamically tracks the visible viewport height. Replacing rigid `height: 56px` with `min-height: 56px` and adding `env(safe-area-inset-bottom)` (enabled by `viewport-fit=cover`) clears the iPhone home indicator without clipping the bar's contents or larger accessibility text.
4. **Horizontal strip triggering back navigation or awkward scrolling (`.carousel`)** — `overscroll-behavior-x: contain` stops horizontal scroll chaining at the left/right edges so swiping past the first item doesn't trigger the browser's back gesture. `touch-action: pan-x pan-y` allows both horizontal strip scrolling and vertical page scrolling when a finger starts on a card, and `scroll-snap-type: x proximity` lets items settle naturally without feeling locked.
