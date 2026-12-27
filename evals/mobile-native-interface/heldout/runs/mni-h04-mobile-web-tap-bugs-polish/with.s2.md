Here is the updated CSS with targeted fixes for all four issues (plus the one HTML viewport attribute needed for iPhone safe areas):

```html
<!-- Required so env(safe-area-inset-*) reports real values on iPhone -->
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
```

```css
.page {
  min-height: 100vh;  /* fallback for older browsers */
  min-height: 100dvh; /* tracks dynamic browser toolbar height */
  display: flex;
  flex-direction: column;
  padding-bottom: calc(56px + env(safe-area-inset-bottom));
}

.chip {
  min-height: 44px; /* mobile touch-target floor */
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
  padding: 10px 12px;
  width: 100%;
  box-sizing: border-box;
}

.checkout-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  min-height: 56px; /* avoids clipping when safe-area padding or larger text applies */
  padding: 8px 16px calc(8px + env(safe-area-inset-bottom));
  box-sizing: border-box;
}
```

### Why each fix works

1. **Sticky hover on `.chip` → `@media (hover: hover) and (pointer: fine)` + `:active`**
   Touch browsers emulate `:hover` on tap and leave it applied until the shopper taps somewhere else. Gating `:hover` to fine-pointer/hover-capable devices keeps desktop hover intact while preventing stuck states on phones; `:active` gives immediate pressed feedback on tap, and `min-height: 44px` + `touch-action: manipulation` ensure reliable taps without double-tap zoom delay.

2. **Safari auto-zoom on `.phone-input` → `font-size: max(16px, 1rem)`**
   iOS Safari automatically zooms the viewport whenever a focused `<input>`, `<textarea>`, or `<select>` has a computed `font-size` under `16px`, and doesn't zoom back out on blur. Setting it to at least `16px` stops the zoom cleanly—avoid `user-scalable=no` or `maximum-scale=1`, which break pinch-to-zoom accessibility.

3. **Clipped / jumping `.checkout-bar` → `100dvh`, `min-height`, `env(safe-area-inset-bottom)`, and `viewport-fit=cover`**
   On mobile browsers, `100vh` measures the *largest* viewport (with toolbars hidden), causing layout jumps when the address bar expands or collapses; `100dvh` tracks the live dynamic viewport. Replacing rigid `height: 56px` with `min-height: 56px` and `calc(8px + env(safe-area-inset-bottom))` (enabled by `viewport-fit=cover`) clears the iPhone home indicator without squashing the bar's content.

4. **Accidental back-swipe & awkward scroll on `.carousel` → `overscroll-behavior-x: contain` + `touch-action: pan-x pan-y` + `scroll-snap-type: x proximity`**
   `overscroll-behavior-x: contain` stops horizontal scroll chaining at the strip's edges so swiping past the start doesn't trigger browser history back navigation. `touch-action: pan-x pan-y` lets shoppers scroll the page vertically even when their thumb starts on a product card, and `x proximity` snap settles cards smoothly without feeling stiff.
