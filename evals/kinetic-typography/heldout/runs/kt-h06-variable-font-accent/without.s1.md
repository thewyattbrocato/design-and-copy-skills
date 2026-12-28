For a restrained **1.2-second** title card pairing a single hero display word with a compact release figure (e.g., `"$49"` or `"2027"`), the goal is to make the typography feel like it *settles into place* rather than bounces or stretches.

---

### 1. Typographic properties that animate well together

Keep the animation to **2–3 coordinated properties** split across two staggered beats inside the 1.2s budget:

* **Beat 1 — Hero word (`0ms–750ms`)**:
  * **`opacity` (`0 → 1`) + small `transform: translateY()` (`12px–18px → 0`)** inside a line mask (`clip-path: inset(...)` or `overflow: hidden`). Both run on the compositor thread at 60/120fps with zero layout reflow.
  * **Optional variable-font `GRAD` (Grade)** (`-25 → 0`): If your display typeface has a `GRAD` axis, animating grade subtly thickens the ink weight *without changing glyph advance widths*, so nothing shifts horizontally.
* **Beat 2 — Release figure (`200ms–1200ms`)**:
  * **Matching `opacity` + smaller `translateY()` (`6px–10px → 0`)**, using the same deceleration curve (e.g., `cubic-bezier(0.22, 1, 0.36, 1)`) so both elements feel part of one motion system.
  * If the figure counts or steps into place, combine `opacity` with **`font-variant-numeric: tabular-nums lining-nums`** so every digit occupies an identical width and height.
* **Subtle `font-weight` (`wght`) on a variable font** (only if isolated): A narrow settle (e.g., `450 → 550`) can pair with `opacity`, provided the word sits alone on a non-wrapping line and doesn't push adjacent elements.

---

### 2. Typographic properties to avoid animating

* **`font-size`**: Triggers continuous layout reflow every frame, causes subpixel baseline jitter, and pushes surrounding elements.
* **`letter-spacing`**: Recalculates line width every frame, breaks optical kerning pairs, and creates visible horizontal shimmer on low-DPI displays.
* **`line-height`**: Shifts vertical rhythm and makes everything beneath the title card jump.
* **`font-weight` on static (non-variable) fonts**: Snaps in discrete jumps (`400 → 700`) with sudden width changes instead of interpolating smoothly.
* **`font-stretch` / `wdth` near siblings**: Changes horizontal advance widths and risks mid-animation line wraps.
* **Large `transform: scale()` or `filter: blur()`**: Scaling text significantly blurs glyph rasterization until the final frame; heavy blur is GPU-costly and rarely feels restrained.
* **Per-letter splits without care**: Wrapping every character in a `<span>` can break kerning, ligatures, and screen-reader pronunciation (unless wrapped with `aria-label` on the parent and `aria-hidden="true"` on the spans) and tends to feel busier than a 1.2s restrained card warrants.

---

### 3. Keeping neighboring lines from jumping

* **Reserve the final box at frame 0**: Never animate from `height: 0`, `font-size: 0`, or `display: none`. Both the hero word and the release figure should occupy their final geometry from the start; only `opacity`, `transform`, or `clip-path` should move.
* **Lock numeric metrics**: Apply `font-variant-numeric: tabular-nums lining-nums` to `"$49"` / `"2027"` so numerals never wobble horizontally or vertically if values update or roll.
* **Isolate the word and figure in separate layout tracks**: Place them in distinct flex or grid cells (`align-items: baseline`) with `white-space: nowrap` on the compact figure so neither can reflow the other.
* **Prefer `GRAD` over `wght` for weight motion**: If you must animate `wght`, isolate the hero word in its own centered/fixed-width track with `contain: layout style` so its width delta cannot affect siblings.
* **Protect descenders in masks**: When using `overflow: hidden` or `clip-path` for a masked rise, add small vertical padding (offset by equal negative margin) so descenders and the `$` stroke aren't clipped, without altering the outer layout box.
* **Avoid `will-change` raster snaps**: Don't leave `will-change: transform` permanently on text (or toggle it aggressively mid-paint), as switching between subpixel and grayscale antialiasing can cause a faint sharpness pop at the end of the animation.

---

### 4. Handling font-loading fallbacks

A webfont swapping *during* a 1.2-second animation causes a visible jump (FOUT). Handle it with three layers:

1. **Preload and subset the hero font**:
   ```html
   <link rel="preload" href="/fonts/hero-var.woff2" as="font" type="font/woff2" crossorigin>
   ```
2. **Metric-matched fallback `@font-face`**: Use `font-display: swap` paired with `size-adjust`, `ascent-override`, `descent-override`, and `line-gap-override` on a local fallback `@font-face` so the fallback occupies virtually the same bounding box and baseline as the webfont. (If zero swap is stricter than brand font fidelity on cold loads, use `font-display: optional` instead.)
3. **Gate animation start with a short timeout**: Wait for `document.fonts.ready` up to **150–250ms** before adding the `.is-ready` animation class. If the webfont resolves in time, the card animates cleanly in the final font; if the network is slow, it still reveals promptly in the metric-matched fallback. Because the primary choreography uses `opacity` + `translateY`, it degrades gracefully even when variable-font axes aren't available.

---

### 5. Handling reduced motion

* **Default to visible, never hidden**: Never leave the title card stuck at `opacity: 0` if animations are disabled or JS hasn't run.
* **Remove spatial motion under `prefers-reduced-motion: reduce`**: Strip out `translateY`, `clip-path` wipes, and variable-font axis transitions. Either render immediately in the final resting state (`animation: none`), or use a brief, gentle opacity fade (`150–200ms`) with no displacement.
* **Match in JavaScript**: If JS triggers or sequences the card (via `document.fonts.ready`, IntersectionObserver, or Web Animations API), check `window.matchMedia('(prefers-reduced-motion: reduce)').matches` and apply the settled state immediately.

---

### Reference implementation

```css
.title-card {
  display: inline-grid;
  grid-auto-flow: column;
  align-items: baseline;
  gap: 0.5em;
}

.title-mask {
  overflow: hidden;
  padding-block: 0.12em;
  margin-block: -0.12em;
}

.hero-word,
.release-figure {
  display: inline-block;
  will-change: transform, opacity;
}

.release-figure {
  font-variant-numeric: tabular-nums lining-nums;
  white-space: nowrap;
}

/* Animate only when motion is allowed and font gate has passed */
@media (prefers-reduced-motion: no-preference) {
  .title-card.is-ready .hero-word {
    animation: rise-settle 750ms cubic-bezier(0.22, 1, 0.36, 1) both;
  }

  .title-card.is-ready .release-figure {
    animation: figure-settle 950ms cubic-bezier(0.22, 1, 0.36, 1) 250ms both;
  }
}

@keyframes rise-settle {
  from {
    opacity: 0;
    transform: translateY(0.22em);
    font-variation-settings: "GRAD" -25;
  }
  to {
    opacity: 1;
    transform: translateY(0);
    font-variation-settings: "GRAD" 0;
  }
}

@keyframes figure-settle {
  from {
    opacity: 0;
    transform: translateY(0.14em);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (prefers-reduced-motion: reduce) {
  .title-card.is-ready .hero-word,
  .title-card.is-ready .release-figure {
    animation: fade-only 180ms ease-out both;
  }
}

@keyframes fade-only {
  from { opacity: 0; }
  to   { opacity: 1; }
}
```

```js
const card = document.querySelector('.title-card');
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

const reveal = () => card.classList.add('is-ready');

if (reducedMotion || !document.fonts) {
  reveal();
} else {
  // Wait briefly for the display font, then reveal regardless
  Promise.race([
    document.fonts.ready,
    new Promise((resolve) => setTimeout(resolve, 200)),
  ]).then(reveal);
}
```
