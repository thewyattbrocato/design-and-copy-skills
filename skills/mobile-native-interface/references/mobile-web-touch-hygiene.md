# Mobile-web touch hygiene

Mobile browsers carry desktop defaults that make web apps feel clumsy on phones: sticky hover highlights after a tap, surprise page zoom on form inputs, fixed bars trapped under shifting browser toolbars, and horizontal carousels that accidentally trigger browser back navigation. Fix these directly in CSS and HTML.

## 1. Gate hover styles and give real pressed feedback

Touch screens emulate `:hover` after a tap, leaving buttons or filter chips stuck in their hover color until the user taps elsewhere.

- Wrap hover-only styling inside `@media (hover: hover) and (pointer: fine)` (or `@media (hover: hover)`).
- Always provide an explicit `:active` state (such as a brief background shift or subtle `transform: scale(0.98)`) so taps feel immediate.
- Remove the clunky default gray/blue tap flash with `-webkit-tap-highlight-color: transparent` **only** when a visible `:active` and `:focus-visible` style replaces it.
- Prevent accidental text selection on pressable UI controls (chips, tabs, icon buttons) with `user-select: none` while leaving readable body text selectable.

```css
.chip {
  min-height: 44px;
  padding: 10px 14px;
  user-select: none;
  -webkit-tap-highlight-color: transparent;
}
@media (hover: hover) and (pointer: fine) {
  .chip:hover { background: #f1f5f9; }
}
.chip:active { background: #e2e8f0; transform: scale(0.98); }
```

## 2. Prevent iOS Safari input focus zoom without breaking accessibility

iOS Safari automatically zooms the viewport whenever a user focuses an `<input>`, `<textarea>`, or `<select>` whose computed `font-size` is smaller than `16px`.

- **The clean fix:** set `font-size: 16px` (or `max(16px, 1rem)`) on form controls on mobile viewports.
- **Never** add `user-scalable=no` or `maximum-scale=1` to `<meta name="viewport">`. Disabling pinch-to-zoom violates accessibility requirements and still fails to stop zoom in modern Safari when accessibility zoom is enabled.

## 3. Handle dynamic browser chrome and safe-area insets

`100vh` on mobile browsers measures the *largest* possible viewport (with address and bottom bars hidden), causing fixed footers and full-height layouts to clip or jump when browser chrome is visible.

- Use `100dvh` (dynamic viewport height) with a `100vh` fallback right before it for older browsers:
  ```css
  .app-shell { min-height: 100vh; min-height: 100dvh; }
  ```
- Add `viewport-fit=cover` to the viewport meta tag when rendering edge-to-edge bars or sheets, then pad fixed headers, bottom tab bars, and sticky footers with `env(safe-area-inset-*)`:
  ```css
  .bottom-bar {
    min-height: 56px;
    padding: 10px 16px calc(10px + env(safe-area-inset-bottom));
  }
  ```
- Avoid rigid `height` on fixed bottom bars so adding safe-area padding or larger text never pushes buttons out of bounds.

## 4. Tame overscroll, horizontal strips, and tap delay

- **Contain scroll chaining:** set `overscroll-behavior-x: contain` on horizontal carousels or chip strips so swiping to the start edge does not trigger browser back-navigation, and `overscroll-behavior: contain` inside scrollable bottom sheets/drawers so reaching the end of the sheet does not scroll the page behind it.
- **Clarify gesture axes with `touch-action`:** use `touch-action: manipulation` on interactive buttons/steppers to eliminate double-tap-to-zoom delay on rapid taps; use `touch-action: pan-x pan-y` on horizontal strips (or `pan-x` only on dedicated drag sliders) so vertical page scrolling isn't blocked when a finger lands on a card.
- **Add gentle snap only when helpful:** `scroll-snap-type: x proximity` with `scroll-padding-inline` helps horizontal card rows settle cleanly without feeling sticky.

## 5. Meet touch target floors cleanly

- Keep tap targets at least `44×44px` on mobile web (either via `min-height`/`min-width` and padding, or an expanded invisible hit pseudo-element for compact icon controls), with roughly `8px` spacing between neighboring targets so thumbs do not hit adjacent controls.
