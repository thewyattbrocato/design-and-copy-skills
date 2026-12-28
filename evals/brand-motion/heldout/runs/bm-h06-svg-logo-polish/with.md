**Assumptions:** Flat monoline vector mark used as a non-blocking inline web reveal (light and dark grounds, silent/sound-off readable).
**Movement thesis:** A cartographer’s pen drawing the ridge left-to-right at a brisk start that settles firmly onto the baseline (`cubic-bezier(0.33, 1, 0.68, 1)`, zero overshoot), followed on a second beat by the wordmark sliding 8 px into lock along the same axis. **Trade-off:** Restrained and durable for repeated editorial viewing, at the cost of blending into loud, high-bounce social feeds.

### Cleaned-up SVG and CSS

```html
<svg
  class="rp-logo"
  viewBox="0 0 320 96"
  width="320"
  height="96"
  role="img"
  aria-labelledby="rp-logo-title"
  xmlns="http://www.w3.org/2000/svg"
>
  <title id="rp-logo-title">Ridgeline Press</title>
  <g class="rp-logo__mark" aria-hidden="true">
    <path
      class="rp-logo__ridge"
      d="M12 72 L48 22 L70 50 L92 18 L128 72"
      pathLength="1"
      fill="none"
      stroke="currentColor"
      stroke-width="3"
      stroke-linecap="butt"
      stroke-linejoin="miter"
      stroke-miterlimit="3"
    />
  </g>
  <g class="rp-logo__wordmark-group" aria-hidden="true">
    <text
      class="rp-logo__wordmark"
      x="144"
      y="56"
      fill="currentColor"
      font-family="'Helvetica Neue', Arial, sans-serif"
      font-size="26"
      font-weight="600"
      letter-spacing="0.01em"
    >Ridgeline</text>
  </g>
</svg>

<style>
  .rp-logo {
    --rp-ease-settle: cubic-bezier(0.33, 1, 0.68, 1);
    display: block;
    width: 100%;
    max-width: 320px;
    height: auto;
    color: var(--rp-logo-fg, inherit);
  }

  .rp-logo__ridge,
  .rp-logo__wordmark {
    transform-box: fill-box;
    transform-origin: left center;
  }

  /* Base state stays complete and visible (safe for print, fallback, and t=0 snapshots). */
  @media screen and (prefers-reduced-motion: no-preference) {
    .rp-logo__ridge {
      stroke-dasharray: 1;
      stroke-dashoffset: 0;
      animation: rp-ridge-draw 560ms var(--rp-ease-settle) both;
    }

    .rp-logo__wordmark {
      animation: rp-wordmark-settle 360ms var(--rp-ease-settle) 420ms both;
    }
  }

  @media (prefers-reduced-motion: reduce) {
    .rp-logo__ridge,
    .rp-logo__wordmark {
      animation: none;
      opacity: 1;
      stroke-dasharray: none;
      stroke-dashoffset: 0;
      transform: none;
    }
  }

  @keyframes rp-ridge-draw {
    0% {
      stroke-dashoffset: 1;
      opacity: 0;
    }
    2% {
      opacity: 1;
    }
    100% {
      stroke-dashoffset: 0;
      opacity: 1;
    }
  }

  @keyframes rp-wordmark-settle {
    0% {
      opacity: 0;
      transform: translateX(-8px);
    }
    100% {
      opacity: 1;
      transform: translateX(0);
    }
  }
</style>
```

---

### What was kept & bugs fixed (worst first)

**Kept:** The exact folded-ridge polyline geometry (`M12 72 L48 22 L70 50 L92 18 L128 72`), the `320×96` proportion, the `"Ridgeline"` lockup placement (`x="144" y="56"`), and the stroke-draw archetype—which fits a contour/ridge mark directly.

1. **Disappearing end state (`fadeOut 0.4s 2.5s forwards`):** The ridge vanished at `2.9 s`, stranding the wordmark alone. Removed `fadeOut` so both elements hold cleanly at `opacity: 1`.
2. **Hidden base state & missing `prefers-reduced-motion`:** Setting `.ridge { stroke-dashoffset: 240 }` and `.wordmark { opacity: 0 }` globally hides the logo whenever motion is reduced, printed, or interrupted, and forces animation on motion-sensitive users. Animation now runs only inside `@media screen and (prefers-reduced-motion: no-preference)`, paired with an explicit `reduce` reset (instant resting frame; a `<= 150 ms` opacity fade is also fine if preferred).
3. **Broken transform origin on SVG `<text>`:** Without `transform-box: fill-box`, `transform: scale(0.2)` pivoted around `(0, 0)` of the `viewBox`, dragging the wordmark diagonally across the ridge. Added `transform-box: fill-box; transform-origin: left center;` and kept the `translateX(-8px)` entrance inside the `16 px` gutter (`x=136` to `144`), clear of the ridge end (`x=128`).
4. **Fighting beats, generic easing, and oversized timing:** Starting ridge (`2s linear`) and wordmark (`2s ease`, `scale(0.2)`) together made both compete at `t = 0`, ran `2.9 s` total, and failed the competitor-swap test (any logo looks identical under `scale(0.2)` pop). Now staged as a `0.78 s` non-blocking lockup: Beat 1 draws the ridge (`0–560 ms`); Beat 2 enters the wordmark (`420–780 ms`, when the ridge is ~98% settled).
5. **Unnormalized `stroke-dasharray: 240`:** The actual path length is **~200.95 units** (`61.61 + 35.61 + 38.83 + 64.90`), wasting the first `~16%` (`~325 ms` of the original `2 s` linear draw) on invisible dash gap. Replaced with `pathLength="1"` and `stroke-dasharray: 1` (`1 → 0`), plus a `0% → 2%` opacity lead-in to prevent sub-pixel start specks on `pathLength="1"`. Set `stroke-linecap="butt"`, `stroke-linejoin="miter"`, and `stroke-miterlimit="3"` intentionally (all three peak miter ratios are `1.66–1.78`, keeping sharp folds inside the `viewBox`).
6. **`transition: all 1.5s ease;`:** Animates unintended paint/layout properties (including theme flips and resizing) sluggishly. Removed.
7. **Missing accessibility & font specification:** Added `role="img"`, `aria-labelledby`, `<title>Ridgeline Press</title>`, and `aria-hidden="true"` on the child `<g>` layers so screen readers announce the brand once rather than duplicating text. Added explicit `font-family`, `font-weight`, and `letter-spacing` so fallback fonts do not unpredictably distort or clip the wordmark.
8. **Hardcoded `#111`, global collisions, and layout shift:** Switched to `currentColor` (`--rp-logo-fg` hook) for light/dark/one-color grounds, namespaced classes/keyframes (`.rp-logo*`, `rp-*`) to stop colliding with generic `draw`/`pop`/`fadeOut` names, and added `width="320" height="96"` with `height: auto` to reserve layout space before CSS loads.

---

### Delivery & scaling notes

- **Standalone `.svg` masters vs. inline HTML:** `currentColor` does not inherit across `<img src="...">` boundaries, and external fonts will not load inside `<img>`. For standalone exports, ship **light-ground, dark-ground, and flat one-color** SVG masters with the `<text>` wordmark outlined to `<path>` vectors and a transparent background or matched surface matte.
- **Multiple instances on one page:** Give each inline copy a unique `<title id="...">` / `aria-labelledby` pair (or drop the `id` and use `aria-label="Ridgeline Press"` with `aria-hidden="true"` on child groups). If wrapped inside an `<a href="/">` that already contains visible brand text, mark the `<svg>` `aria-hidden="true"` instead.
- **Format scaling:** Keep this mark **static** (ridge only or full lockup, zero choreography) at `16–32 px` header/favicon sizes; omit blocking splash screens on frequent tools. For a **video intro/outro ident**, expand the build to `~1.3–1.8 s` (e.g., ridge `900 ms`, wordmark `600 ms` delayed `700 ms`) plus a crisp `0.6–1.0 s` resting end-hold (`~2.0–2.8 s` total), exported with the resting frame as poster/thumbnail and designed mute-safe (an optional single soft audio tick can land at the end of the wordmark settle).
- **Name check:** `<title>` reads `Ridgeline Press` while the visible wordmark remains `Ridgeline` to preserve your original lockup; if `Press` should appear visually, widen the `viewBox` and add it as a secondary baseline layer.

Swap `'Helvetica Neue'` for your licensed brand face in inline web builds (matched-width fallback) and verify the light, dark, and `prefers-reduced-motion: reduce` frames visually before shipping.
