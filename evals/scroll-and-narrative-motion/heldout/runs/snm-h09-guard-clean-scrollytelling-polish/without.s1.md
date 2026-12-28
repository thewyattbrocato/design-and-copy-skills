The foundation is solid, but **don’t ship as is**—there are a couple of real layout/stacking bugs to fix first, plus a few structural edge cases to verify.

### Fix before shipping

1. **`.reading-progress` will be painted over by sticky/fixed elements**
   - It’s first in the DOM with `z-index: auto`, so `.tour-stage` (`position: sticky`) and any fixed/sticky site header will stack on top of it.
   - Add a high `z-index` (above your header/sticky layers) and `pointer-events: none` so it never intercepts clicks along the top edge.

2. **`.tour-stage` has default `<figure>` margins and an unconstrained `<img>`**
   - Browsers give `<figure>` a default `margin: 1em 40px`, which will indent your left column and throw off alignment.
   - `max-height: calc(100svh - 6rem)` on `<figure>` does **not** constrain the `<img>` inside it. Without `img` rules, the 960×640 image can blow out the column or overflow out the bottom of `.tour-stage` on shorter viewports (e.g., 13" laptops or 200% zoom).
   - Reset `margin: 0` on `.tour-stage` and constrain `.tour-stage img` (`display: block; width: 100%; height: auto; max-height: calc(100svh - 6rem); object-fit: cover;` — or `contain` if cropping the vessel isn't acceptable).

3. **Check how the "3-beat" visuals behave on mobile and `prefers-reduced-motion`**
   - Right now there is a single `<img>` in `.tour-stage`. If you plan to swap visuals across beats 1–3 via JS or scroll timelines:
     - **Mobile (`<= 48rem`)**: `.tour-stage` becomes `position: static` above all three steps, so mobile readers will only ever see one image at the top and miss beats 2 and 3.
     - **Reduced motion**: Collapsing `.step { min-height: auto; }` makes `.tour-steps` much shorter, which can cause IntersectionObserver / scroll triggers for beat 3 to fire prematurely or never cross the threshold near the bottom of the page.
   - Also check the placeholder copy/asset: `glaze-stage.webp` has alt text `"Stoneware vessel on wheel"` (throwing, not glazing).

---

### Worth verifying before launch

- **Progress bar scope (`scroll(root)`)**: This tracks the entire document from top of hero to bottom of footer, not just the editorial article. If you have a tall footer or related-stories section, the bar won’t reach 100% when the reader finishes the piece.
- **Browser fallback**: In browsers without CSS scroll-driven animations (e.g., Firefox), `transform: scaleX(0)` cleanly hides the bar. That’s a safe progressive enhancement—just make sure the team is fine with no bar there.
- **Sticky clearance math**: `.tour-stage` uses `top: 4.5rem` and `.step` uses `scroll-margin-top: 5rem`. If `.chapter-nav` is sticky (or sits under a sticky site header), verify those values exceed the combined height of the header + `.chapter-nav` so headings and the top of the image aren't clipped on `#step-*` jumps.
- **Smooth scrolling**: If you add `scroll-behavior: smooth` for the `.chapter-nav` anchor links, wrap it in `@media (prefers-reduced-motion: no-preference)`.
- **Redundant reduced-motion rule**: Inside `@media (prefers-reduced-motion: reduce)`, `display: none` already hides `.reading-progress`; remove `transform: none` so that if someone later removes `display: none`, it doesn't render as a permanently 100%-wide bar.

---

### What you got right (keep these)
- `overflow-x: clip` on `.page` (avoids breaking `position: sticky`, unlike `overflow-x: hidden`).
- `align-items: start` and `minmax(0, 1fr)` on `.tour` (prevents sticky stretch and grid blowout).
- `animation-timeline: scroll(root)` declared **after** the `animation` shorthand (reversing them would reset the timeline).
- `rem` breakpoint (`48rem`) and `svh` units (handles zoom and mobile browser chrome cleanly).
- `aria-hidden="true"` on the decorative bar and explicit `width`/`height` on `<img>`.

---

### Patched CSS

```css
.page { overflow-x: clip; }

.reading-progress {
  position: fixed;
  inset: 0 0 auto 0;
  z-index: 1000;
  height: 3px;
  background: #0f766e;
  pointer-events: none;
  transform-origin: 0 50%;
  transform: scaleX(0);
}

@supports (animation-timeline: scroll()) {
  .reading-progress {
    animation: fill-bar linear both;
    animation-timeline: scroll(root);
  }
  @keyframes fill-bar {
    from { transform: scaleX(0); }
    to { transform: scaleX(1); }
  }
}

.tour {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  gap: 2rem;
  align-items: start;
}

.tour-stage {
  position: sticky;
  top: 4.5rem;
  margin: 0;
}

.tour-stage img {
  display: block;
  width: 100%;
  height: auto;
  max-height: calc(100svh - 6rem);
  object-fit: cover; /* or contain if cropping is unwanted */
}

.step {
  min-height: 70svh;
  scroll-margin-top: 5rem;
}

@media (max-width: 48rem) {
  .tour { grid-template-columns: 1fr; }
  .tour-stage { position: static; }
  .tour-stage img { max-height: none; }
  .step { min-height: auto; }
}

@media (prefers-reduced-motion: reduce) {
  .reading-progress { animation: none; display: none; }
  .step { min-height: auto; }
}
```
