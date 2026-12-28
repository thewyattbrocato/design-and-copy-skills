**No—you generally shouldn't re-run post-production.** Your existing 16:9 exports (`800w`, `1200w`, `1600w`) are already well suited for a responsive card grid as long as the card frame stays at (or close to) **16:9** across viewports. Handle sizing, aspect locking, and focal framing in HTML/CSS first.

Only go back to post-production in the specific cases listed at the end.

---

### 1. HTML: Default to `<img>` with `srcset` and `sizes`

If every viewport uses the same 16:9 crop, you **do not need `<picture>`** just for resolution switching—`srcset` + `sizes` on `<img>` handles that. Only wrap it in `<picture>` if you are also serving multiple formats (AVIF/WebP) or a different crop on mobile.

```html
<!-- Card image: keep width/height matching the 16:9 intrinsic ratio to prevent CLS -->
<div class="card-media">
  <img
    src="/images/amalfi-1200.jpg"
    srcset="
      /images/amalfi-800.jpg   800w,
      /images/amalfi-1200.jpg 1200w,
      /images/amalfi-1600.jpg 1600w
    "
    sizes="
      (min-width: 1280px) 400px,
      (min-width: 1024px) calc((100vw - 80px) / 3),
      (min-width: 640px)  calc((100vw - 56px) / 2),
      calc(100vw - 32px)
    "
    width="1600"
    height="900"
    alt="Travelers overlooking the Amalfi Coast at sunset"
    style="--focal-point: 50% 25%"
    loading="lazy"
    decoding="async"
  />
</div>
```

- **Match `sizes` to your actual grid math.** The example above matches the CSS below (`box-sizing: border-box`, `1280px` max width, `16px` horizontal padding per side, `24px` gap):
  - `≥ 1280px` (3 cols, capped): `(1280 - 32 - 48) / 3 = 400px`
  - `1024–1279px` (3 cols): `(100vw - 32 - 48) / 3`
  - `640–1023px` (2 cols): `(100vw - 32 - 24) / 2`
  - `< 640px` (1 col): `100vw - 32px`
- **Omit `loading="lazy"`** on cards visible above the fold so you don't delay LCP; keep it on below-the-fold cards.
- **If you have AVIF/WebP exports too**, wrap the `<img>` in `<picture>` with `<source type="image/avif" ...>` and `<source type="image/webp" ...>` carrying the same `srcset` and `sizes`, leaving JPEG `<img>` last as fallback.

---

### 2. CSS: Lock the ratio and expose a per-card focal point

```css
.card-grid {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 1.5rem;          /* 24px */
  max-width: 80rem;     /* 1280px */
  margin-inline: auto;
  padding-inline: 1rem; /* 16px */
}

@media (min-width: 40rem) { /* 640px */
  .card-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (min-width: 64rem) { /* 1024px */
  .card-grid {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}

.card-media {
  aspect-ratio: 16 / 9;
  overflow: hidden;
  border-radius: 0.75rem;
}

.card-media img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: var(--focal-point, 50% 25%);
}
```

*(Ensure `box-sizing: border-box` is set globally so `padding-inline` is included inside `max-width: 80rem`.)*

---

### 3. Avoiding distortion and clipped faces

- **Zero distortion, zero crop:** Because the container uses `aspect-ratio: 16 / 9` and the assets are 16:9, `object-fit: cover` neither stretches the image nor discards pixels on mobile. Never fix a pixel `height` alongside `width: 100%` unless you intentionally want a crop.
- **Use `minmax(0, 1fr)`** on grid tracks so wide content can't push cards past their column width.
- **Watch the X vs. Y axis when `object-position` actually kicks in:**
  - If a frame is **narrower/taller** than 16:9 (e.g., `4:3`, `1:1`, `4:5`), `object-fit: cover` crops the **left and right** edges. The **X coordinate** (`--focal-point: 25% 50%` or `75% 50%`) keeps off-center faces in frame.
  - If a frame is **wider/shorter** than 16:9 (e.g., a `21:9` banner), `object-fit: cover` crops the **top and bottom** edges. The **Y coordinate** (`20%`–`30%` instead of the default `50%`) protects headroom.
  - Storing `--focal-point` per destination in your card data lets you nudge individual photos without touching CSS rules or re-exporting files.

---

### 4. When to actually re-run post-production

Re-export from the **master originals** (not by re-cropping the 1600px files) only if one of these applies:

1. **Art direction on mobile:** If the design forces a markedly different ratio on mobile—a `1:1` frame drops **~44%** of a 16:9 photo's width, and a `4:5` frame drops **55%**—CSS `object-position` can't save wide scenes or two-person shots. Export dedicated mobile crops and serve them via `<picture>` (keeping the `media` query in sync with CSS `aspect-ratio`):
   ```html
   <picture>
     <source
       media="(max-width: 639px)"
       srcset="/images/amalfi-4x5-600.jpg 600w, /images/amalfi-4x5-900.jpg 900w"
       sizes="calc(100vw - 32px)"
       width="600"
       height="750"
     />
     <img
       src="/images/amalfi-1200.jpg"
       srcset="/images/amalfi-800.jpg 800w, /images/amalfi-1200.jpg 1200w, /images/amalfi-1600.jpg 1600w"
       sizes="(min-width: 1280px) 400px, (min-width: 1024px) calc((100vw - 80px) / 3), (min-width: 640px) calc((100vw - 56px) / 2), calc(100vw - 32px)"
       width="1600"
       height="900"
       alt="Travelers overlooking the Amalfi Coast at sunset"
     />
   </picture>
   ```
   ```css
   @media (max-width: 39.999rem) {
     .card-media { aspect-ratio: 4 / 5; }
   }
   ```
2. **Subjects pinned flush to edges:** If a face is already touching the frame border in the original 16:9 export, reframe that specific asset from the uncropped master.
3. **Optional payload tuning (not a clipping fix):** On a 1x phone (`~390px` card) or a `400px` desktop card at 1x, `800w` is oversized—adding a `480w`/`600w` variant (or AVIF/WebP if these are JPEG-only) can trim transfer size, though it's unnecessary unless performance audits flag image weight.

**Practical check:** Build the grid with `16/9` cards and the markup above first, then inspect real cards at `375px`, `768px`, and `1440px`. Only swap `--focal-point` values for edge cases—and only re-export if design locks mobile into a square or portrait ratio.
