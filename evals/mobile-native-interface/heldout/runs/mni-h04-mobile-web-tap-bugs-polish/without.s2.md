Here is the updated CSS with targeted fixes for all four mobile issues:

```css
.page {
  min-height: 100vh;  /* fallback */
  min-height: 100dvh; /* tracks dynamic mobile browser toolbars */
  display: flex;
  flex-direction: column;
}

.chip {
  padding: 6px 10px;
  font-size: 13px;
  border: 1px solid #cbd5e1;
}

/* Only apply hover on devices with a real pointer (prevents sticky hover on touch) */
@media (hover: hover) and (pointer: fine) {
  .chip:hover {
    background: #1e293b;
    color: #fff;
  }
}

/* Optional: brief tap feedback on touch without sticking */
.chip:active {
  background: #1e293b;
  color: #fff;
}

.carousel {
  display: flex;
  overflow-x: auto;
  gap: 12px;
  overscroll-behavior-x: contain; /* blocks horizontal scroll chaining / back-swipe */
  scroll-snap-type: x proximity;  /* smooth, controlled card snapping */
  -webkit-overflow-scrolling: touch;
}

.carousel > * {
  scroll-snap-align: start;
  flex-shrink: 0;
}

.phone-input {
  font-size: 16px; /* >= 16px prevents iOS Safari auto-zoom on focus */
  padding: 8px 10px;
  width: 100%;
}

.checkout-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  min-height: 56px;
  box-sizing: border-box;
  padding: 8px 16px calc(8px + env(safe-area-inset-bottom));
}
```

### Why each fix works

1. **Sticky dark hover on `.chip` → `@media (hover: hover) and (pointer: fine)`**  
   Touch browsers emulate `:hover` on tap and leave it active until the user taps somewhere else. Scoping `:hover` to devices with true hover capability keeps desktop behavior intact while preventing stuck states on phones; `:active` gives transient tap feedback instead.

2. **Safari zooming in on `.phone-input` → `font-size: 16px`**  
   iOS Safari automatically zooms the viewport whenever an `<input>` has a computed `font-size` below `16px` (yours was `14px`) and doesn't always zoom back out on blur. Raising it to `16px` stops the auto-zoom without breaking accessibility (unlike disabling pinch-zoom in the viewport meta tag).

3. **Clipped / jumping `.checkout-bar` → `100dvh` + `env(safe-area-inset-bottom)`**  
   - `100vh` on mobile ignores the collapsible address/toolbar, causing jumps when browser chrome hides or shows. `100dvh` (dynamic viewport height) adjusts smoothly with the visible viewport.
   - `padding-bottom: calc(8px + env(safe-area-inset-bottom))` paired with `min-height: 56px` (instead of a rigid `height: 56px`) extends the bar below the iPhone home indicator so controls aren't clipped.
   - **Note:** Make sure your HTML includes `viewport-fit=cover` in the viewport tag so iOS populates `env(safe-area-inset-bottom)`:
     ```html
     <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
     ```

4. **Accidental back-swipe & awkward scrolling on `.carousel` → `overscroll-behavior-x: contain` + `scroll-snap-type`**  
   - `overscroll-behavior-x: contain` stops horizontal scroll chaining at the edges of the strip, preventing overscrolling past the left/right edge from triggering browser back/forward gestures.
   - `scroll-snap-type: x proximity` (with `scroll-snap-align: start` and `flex-shrink: 0` on child items) makes horizontal swiping land cleanly on product cards instead of drifting awkwardly.
