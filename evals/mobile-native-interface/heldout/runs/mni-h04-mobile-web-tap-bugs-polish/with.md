Here is the updated CSS (plus the one required `<meta name="viewport">` attribute for safe areas):

```html
<!-- Required so env(safe-area-inset-*) works on iPhone home-bar devices -->
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
```

```css
.page {
  min-height: 100vh;
  min-height: 100dvh;
  display: flex;
  flex-direction: column;
  padding-bottom: calc(56px + env(safe-area-inset-bottom));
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
  background: #334155;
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
  font-size: max(16px, 1rem);
  min-height: 44px;
  padding: 10px 12px;
  width: 100%;
}

.checkout-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  min-height: 56px;
  padding: 8px 16px calc(8px + env(safe-area-inset-bottom));
}
```

### Why each fix solves the bug

1. **Sticky hover on `.chip`:** Touch browsers emulate `:hover` after a tap and leave it applied until the user taps elsewhere. Gating `:hover` inside `@media (hover: hover) and (pointer: fine)` restricts it to pointer devices, while `:active` (paired with `:focus-visible` and `-webkit-tap-highlight-color: transparent`) gives immediate, temporary pressed feedback on touch. `min-height: 44px` and `touch-action: manipulation` also bring chips up to the mobile touch-target floor and remove double-tap zoom delay.
2. **Safari auto-zoom on `.phone-input`:** iOS Safari automatically zooms the viewport whenever a focused form control has a computed `font-size` below `16px`. Setting `font-size: max(16px, 1rem)` stops the auto-zoom cleanly without breaking accessibility (avoid `user-scalable=no` or `maximum-scale=1`, which disable pinch-zoom for users who need it).
3. **Clipped/jumping `.checkout-bar` and `.page`:** On mobile browsers, `100vh` is based on the largest possible viewport (toolbars hidden), causing layout jumps when the address bar expands or collapses. Pairing `min-height: 100dvh` (with `100vh` as fallback) tracks the live visible viewport. Replacing the rigid `height: 56px` on `.checkout-bar` with `min-height: 56px` and `padding-bottom: calc(8px + env(safe-area-inset-bottom))` (enabled by `viewport-fit=cover`) clears the iPhone home indicator without clipping controls or scaled text.
4. **Accidental back-swipe and awkward scroll on `.carousel`:** `overscroll-behavior-x: contain` stops horizontal scroll chaining at the left/right edges so swiping the strip doesn't trigger browser history back/forward navigation. `touch-action: pan-x pan-y` allows horizontal swiping without blocking vertical page scrolling when a finger starts on a card, and `scroll-snap-type: x proximity` lets items settle cleanly without feeling sticky.
