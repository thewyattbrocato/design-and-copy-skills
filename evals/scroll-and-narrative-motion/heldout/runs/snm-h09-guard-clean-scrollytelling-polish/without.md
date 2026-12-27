Close, with a solid foundation—don't ship as-is, though. There are **3 real bugs** to fix first, plus a few edge cases worth tightening.

---

### Must-fix before shipping

1. **`.reading-progress` will be painted behind sticky/positioned elements**
   - It is first in DOM order and has no `z-index`. Any later positioned element—including `.tour-stage` (`position: sticky`) and any sticky header or `.chapter-nav`—will paint over it.
   - **Fix:** Add an explicit `z-index` above your sticky header/nav layer (e.g., `z-index: 100;`) and `pointer-events: none;`.

2. **`max-height` on `<figure class="tour-stage">` does not constrain the `<img>` inside it**
   - `<figure>` also has default browser margins (`1em 40px`) unless your reset clears them.
   - On shorter desktop/laptop viewports (e.g., 768px tall), the `960×640` image will overflow `.tour-stage` instead of scaling down to fit `calc(100svh - 6rem)`.
   - **Fix:** Reset `margin: 0` on `.tour-stage` and constrain the `<img>` directly (use `object-fit: contain` if the vessel must never crop, or `cover` if cropping is fine).

3. **Mobile layout breaks a 3-beat visual tour**
   - At `max-width: 48rem`, `.tour-stage` becomes `position: static` above all three `<article>` steps.
   - If JS swaps the stage image as the user scrolls through steps 1–3, mobile users will scroll past `.tour-stage` and **never see beats 2 and 3**.
   - Conversely, if `.tour-stage` is a single static image that never changes, `min-height: 70svh` per step creates artificial dead space on desktop for no visual payoff.
   - **Fix:** If each beat has its own image, include per-step media (shown on mobile / reduced-motion, hidden on desktop when the sticky stage is active) rather than relying solely on the top `<figure>`.

---

### Edge cases & pre-ship checks

- **Uncapped `70svh` on tall monitors:** On 1440p/4K or portrait displays, `70svh` creates huge blank gaps between beats. Cap it with `clamp()`, e.g., `min-height: clamp(24rem, 70svh, 44rem);`, and check whether `.step:last-child` leaves awkward trailing space below the last beat.
- **Hardcoded `4.5rem` / `5rem` offsets vs. `.chapter-nav` wrapping:** If `.chapter-nav` is sticky and wraps onto two lines at narrow widths or 200% zoom, `#step-1`–`#step-3` anchor jumps will land behind it. Drive both `top` and `scroll-margin-top` from a shared custom property (e.g., `--sticky-offset`) and verify wrapped nav height.
- **Check ancestors above `.page`:** `.page { overflow-x: clip; }` is the right choice, but make sure `html` and `body` don't have `overflow-x: hidden` in a global stylesheet—that still breaks `position: sticky` and can interfere with `scroll(root)`.
- **Browser support for `animation-timeline: scroll(root)`:** Unsupported browsers (e.g., Firefox without flags, older Safari) will keep the bar at `scaleX(0)` (hidden). That's a clean silent fallback—just confirm you're okay with no progress bar there rather than needing a tiny JS fallback.

---

### What's already good (keep as-is)

- `overflow-x: clip` on `.page` instead of `hidden`.
- `align-items: start` and `minmax(0, 1fr)` on `.tour` so sticky works and tracks don't blow out.
- `animation-timeline: scroll(root)` declared **after** the `animation` shorthand (putting it before would get reset by the shorthand).
- `transform: scaleX()` + `aria-hidden="true"` + explicit `width`/`height` on the `<img>`.

---

### Suggested CSS patch

```css
:root {
  --sticky-offset: 4.5rem;
}

.page {
  overflow-x: clip;
}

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
  object-fit: cover; /* or contain if the full vessel must stay visible */
}

.step {
  min-height: clamp(24rem, 70svh, 44rem);
  scroll-margin-top: calc(var(--sticky-offset) + 0.5rem);
}

@media (max-width: 48rem) {
  .tour { grid-template-columns: 1fr; }
  .tour-stage { position: static; }
  .step { min-height: auto; }
}

@media (prefers-reduced-motion: reduce) {
  .reading-progress { display: none; }
  .step { min-height: auto; }
}
```
