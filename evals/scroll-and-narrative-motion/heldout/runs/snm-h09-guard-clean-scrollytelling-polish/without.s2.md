Not quite ready to ship as-is. The overall architecture is solid, but there are **two real bugs** and a few **structural caveats** to address first.

### Fix before shipping

1. **`.reading-progress` will be painted behind sticky/positioned elements**
   - It's first in the DOM with `position: fixed` and no `z-index`, so any later stacking context (`.tour-stage`, a sticky header, or `.chapter-nav`) will cover it.
   - **Fix:** Add a high `z-index` (e.g., `z-index: 100`) and `pointer-events: none`.

2. **`.tour-stage` `max-height` doesn't constrain the `<img>` (and `<figure>` has default margins)**
   - `max-height: calc(100svh - 6rem)` on `<figure>` does not resize the `960×640` `<img>` inside it—on narrower columns or shorter viewports, the image will overflow the stage box (horizontally and/or vertically).
   - Browsers also apply default `margin: 1em 40px` to `<figure>` unless your reset strips it.
   - **Fix:** Reset `margin: 0` on `.tour-stage` and constrain `.tour-stage img` directly (`display: block; width: 100%; height: auto; max-height: calc(100svh - 6rem); object-fit: contain;`—or `object-fit: cover` if cropping is intentional).

---

### Verify before shipping

- **Mobile 3-beat disconnect (`max-width: 48rem`):** Making `.tour-stage` `position: static` strands the image above `#step-1`. If the stage is meant to update across beats 1–3, users on mobile won't see it change while reading steps 2 and 3. Either render per-step images inline below `48rem` or keep `.tour-stage` sticky at a compact height.
- **Stage updates & `alt` text:** There's only one `<img>` (`glaze-stage.webp`, `alt="Stoneware vessel on wheel"`) for 3 different steps. If JS swaps the image per beat, make sure it also updates `alt` (or keeps visuals paired with each `<article>`).
- **Cross-browser progress bar:** Wrapping `animation-timeline: scroll(root)` in `@supports` is clean progressive enhancement, so Safari/Firefox (where support is still missing or partial) will simply show nothing (`scaleX(0)`). Confirm that's acceptable, or add a small scroll-listener fallback.
- **Sticky offsets & `.chapter-nav`:** `.chapter-nav` isn't styled here, while `.tour-stage` (`top: 4.5rem`) and `.step` (`scroll-margin-top: 5rem`) hardcode offsets. Tie both to a shared custom property (e.g., `--sticky-offset`) and double-check if `.chapter-nav` wraps to two lines on narrower screens.
- **Smooth scrolling + reduced motion:** If `html { scroll-behavior: smooth; }` is set anywhere else for the `#step-*` anchor links, reset `scroll-behavior: auto` inside `@media (prefers-reduced-motion: reduce)`.
- **No `overflow: hidden` on `html`/`body`:** `.page { overflow-x: clip; }` is the right choice for `position: sticky`, just verify no parent (`html`, `body`) sets `overflow-x: hidden`, which would break both sticky positioning and `scroll(root)`.

---

### What's already solid (keep these)
- `overflow-x: clip` on `.page`, `align-items: start` + `minmax(0, 1fr)` on `.tour`, compositor-only `scaleX()` animation, explicit `width`/`height` on `<img>`, and collapsing `.step` `min-height: auto` under `prefers-reduced-motion: reduce`.

### Patched CSS

```css
:root {
  --sticky-offset: 4.5rem;
}

.page { overflow-x: clip; }

.reading-progress {
  position: fixed;
  inset: 0 0 auto 0;
  z-index: 100;
  height: 3px;
  background: #0f766e;
  transform-origin: 0 50%;
  transform: scaleX(0);
  pointer-events: none;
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
  margin: 0;
  position: sticky;
  top: var(--sticky-offset);
}

.tour-stage img {
  display: block;
  width: 100%;
  height: auto;
  max-height: calc(100svh - var(--sticky-offset) - 1.5rem);
  object-fit: contain; /* or cover if cropping is okay */
}

.step {
  min-height: 70svh;
  scroll-margin-top: calc(var(--sticky-offset) + 0.5rem);
}

@media (max-width: 48rem) {
  .tour { grid-template-columns: 1fr; }
  .tour-stage { position: static; }
  .tour-stage img { max-height: none; }
  .step { min-height: auto; }
}

@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  .reading-progress { display: none; }
  .step { min-height: auto; }
}
```
