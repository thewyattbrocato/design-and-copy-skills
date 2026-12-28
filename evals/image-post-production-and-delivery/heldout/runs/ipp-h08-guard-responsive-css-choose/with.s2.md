**No—do not re-run an image post-production pass.** Because your 16:9 exports at 800px, 1200px, and 1600px already look good, this is purely a frontend HTML/CSS framing task.

### 1. CSS: `aspect-ratio`, `object-fit: cover`, and `object-position`

If the card image slot stays **`16 / 9`** at every breakpoint, there is zero distortion and zero cropping on any viewport. Distortion only happens when both `width` and `height` are forced to non-16:9 values without `object-fit: cover`.

```css
.card-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.5rem;
}

@media (min-width: 640px) {
  .card-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (min-width: 1024px) {
  .card-grid {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}

.card-media {
  /* Keeps the exact 16:9 ratio (no crop). Change only if the design requires a different slot shape. */
  aspect-ratio: 16 / 9;
  overflow: hidden;
}

.card-media picture {
  display: block;
  width: 100%;
  height: 100%;
}

.card-media img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  /* Override per card via inline style or class when cropping is active */
  object-position: var(--focal-point, 50% 50%);
}
```

**Watch which axis `object-fit: cover` actually crops** (this is the most common bug with faces):
- **Slot matches `16 / 9`:** No crop on either axis; `object-position` does nothing.
- **Slot is taller than `16 / 9`** (e.g., `4 / 3`, `1 / 1`, `4 / 5`): Crops **horizontally (X-axis, left/right)**. Only the **first** value in `object-position: X Y` matters (e.g., `25% 50%` shifts left to keep a face on the left inside the frame). Setting `top` (`50% 0%`) does **nothing** here because full height already fits.
- **Slot is wider than `16 / 9`** (e.g., `21 / 9` banner): Crops **vertically (Y-axis, top/bottom)**. Only the **second** value matters (e.g., `50% 20%` keeps heads from being sliced off the top).

Use a per-card focal point (`style="--focal-point: 25% 20%;"`) instead of one global `object-position`, since subjects sit in different parts of each photo.

---

### 2. HTML: `<img>` with `srcset` / `sizes` (default)

When all breakpoints use the same 16:9 photos, you **do not need `<picture>`**—a plain `<img>` with `w` descriptors lets the browser pick the best width for viewport size and DPR:

```html
<div class="card-media" style="--focal-point: 50% 25%;">
  <img
    src="kyoto-1200.jpg"
    srcset="kyoto-800.jpg 800w, kyoto-1200.jpg 1200w, kyoto-1600.jpg 1600w"
    sizes="(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw"
    width="1600"
    height="900"
    alt="Travelers walking past torii gates in Kyoto"
    loading="lazy"
    decoding="async"
  />
</div>
```

Three practical notes:
- **Match `sizes` to the real rendered width:** Adjust the breakpoints/values above if the grid sits inside a capped container (e.g., `(min-width: 1200px) 380px`) or has wide page padding (e.g., `calc(100vw - 2rem)`).
- **Watch the `sizes` crop trap:** If a 16:9 photo covers a much taller slot on mobile (say `4 / 5` at width `W`), the browser scales the image wider than the card to fill the height (`(16/9) ÷ (4/5) ≈ 2.22 × W`). If `sizes` only says `100vw`, it may download an image that is too small and soft.
- **LCP images:** Drop `loading="lazy"` on cards visible above the fold (and add `fetchpriority="high"` on the hero/lead card if applicable). Always keep `width` and `height` attributes so the browser reserves the 16:9 box before the image loads (preventing layout shift).

---

### 3. When to actually use `<picture>` (and touch raster files)

Only switch to `<picture>` art direction—and export new mobile crops—for specific cards where **even the best `object-position` still clips essential subject matter** (for example, two people standing at opposite edges of a 16:9 frame inside a `4 / 5` mobile card):

```html
<div class="card-media">
  <picture>
    <source
      media="(max-width: 639px)"
      srcset="kyoto-mobile-800.jpg 800w, kyoto-mobile-1200.jpg 1200w"
      sizes="calc(100vw - 2rem)"
      width="800"
      height="1000"
    />
    <img
      src="kyoto-1200.jpg"
      srcset="kyoto-800.jpg 800w, kyoto-1200.jpg 1200w, kyoto-1600.jpg 1600w"
      sizes="(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw"
      width="1600"
      height="900"
      alt="Travelers walking past torii gates in Kyoto"
    />
  </picture>
</div>
```

Pair that with a matching `@media (max-width: 639px) { .card-media { aspect-ratio: 4 / 5; } }`. If you do create those dedicated mobile crops, **export them from the original master file**—not by re-cropping and re-saving the compressed 800–1600px web exports.
