**No — do not re-run an image post-production pass.** Because your 800px, 1200px, and 1600px 16:9 exports are already clean and optimized, this is strictly a responsive HTML/CSS framing and delivery task.

Only revisit the source masters for a **dedicated mobile crop** if a specific photo (for example, a wide group shot) still clips essential faces after CSS framing inside a taller mobile container.

---

### 1. Decide whether you need to crop at all

On a 1-column mobile viewport (e.g., 390px wide), a `16:9` card renders at roughly `358 × 201px` — clean, compact, and **zero cropping**. Keeping `aspect-ratio: 16 / 9` across viewports eliminates distortion and face-clipping completely.

If your card design uses a different ratio than `16:9`, note **which axis `object-fit: cover` actually crops** — `object-position` only moves along the cropped axis:

| Card `aspect-ratio` vs `16:9` source | Cropped axis | `object-position` axis that works | Axis with no effect |
| --- | --- | --- | --- |
| **`16 / 9`** (exact match) | None | Neither (no crop occurs) | Both |
| **Narrower/taller** (`4 / 3`, `1 / 1`, `4 / 5`) | **Horizontal (X)** — trims left/right | **X value** (e.g., `25% 50%`, `left center`) | Y value (`top`/`bottom`) |
| **Wider/shorter** (`21 / 9`, hero strips) | **Vertical (Y)** — trims top/bottom | **Y value** (e.g., `50% 20%`, `center top`) | X value (`left`/`right`) |

A common trap is setting `object-position: center top` globally to protect faces in `4:3` or `4:5` mobile cards — with a `16:9` photo, `top` does nothing there because the crop happens left-to-right, not top-to-bottom.

---

### 2. Recommended CSS

Apply `aspect-ratio` to the wrapper, let the image fill it with `object-fit: cover`, and drive per-photo focal points with a CSS custom property so individual cards can keep off-center faces in frame:

```css
.card-media {
  /* Use 16 / 9 for zero crop; change only if your layout requires another ratio */
  aspect-ratio: 16 / 9;
  width: 100%;
  overflow: hidden;
  border-radius: 12px; /* optional, match your design */
}

.card-media > img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  /* Override per card via inline style="--obj-pos: 30% 50%;" */
  object-position: var(--obj-pos, 50% 50%);
}
```

- **Why this prevents distortion:** `width: 100%` + `height: 100%` inside an `aspect-ratio` box paired with `object-fit: cover` always scales uniformly; pixels are never stretched.
- **Keep intrinsic `width` and `height` attributes** on `<img>` so the browser reserves layout space before CSS/images load (preventing CLS).

---

### 3. HTML: plain `<img>` with `srcset` / `sizes` (not `<picture>`)

When every breakpoint uses the **same 16:9 files** (resolution switching only), `<picture>` adds unnecessary markup. Use a plain `<img>` with `srcset` and `sizes` — adjusting the example breakpoints and slot widths to match your actual CSS grid tracks, container max-width, and gaps:

```html
<figure class="card-media">
  <img
    src="/images/cedar-ridge-800.jpg"
    srcset="
      /images/cedar-ridge-800.jpg 800w,
      /images/cedar-ridge-1200.jpg 1200w,
      /images/cedar-ridge-1600.jpg 1600w
    "
    sizes="(min-width: 1024px) 380px, (min-width: 640px) calc(50vw - 2rem), calc(100vw - 2rem)"
    width="1600"
    height="900"
    alt="Descriptive alt text for the destination"
    loading="lazy"
    decoding="async"
    style="--obj-pos: 50% 50%;"
  />
</figure>
```

Two small details to get right:
- **Above-the-fold cards:** Omit `loading="lazy"` on visible first-row cards (and add `fetchpriority="high"` on the hero/LCP image if one of these cards is the LCP element).
- **If you crop a `16:9` photo into a much taller container** (e.g., `4:5` on mobile), `object-fit: cover` zooms the image to fill the height — roughly `2.2×` wider than the card slot for `16:9` inside `4:5`. Either bump the mobile `sizes` hint accordingly so high-DPI phones don't pick the `800w` file and look soft, or use `<picture>` art direction below.

---

### 4. When to actually reach for `<picture>`

Use `<picture>` only in these two cases:

1. **Art direction for a failing photo:** A `16:9` shot cannot keep faces in frame inside a portrait/square mobile card even after adjusting `--obj-pos` (e.g., two people at opposite edges). Export a dedicated crop (such as `4:5` or `1:1`) **from the original master** — not by re-compressing the `16:9` exports — and swap it at your breakpoint:

```html
<picture class="card-media">
  <source
    media="(max-width: 639px)"
    srcset="/images/cedar-ridge-mobile-4x5-800.jpg 800w, /images/cedar-ridge-mobile-4x5-1200.jpg 1200w"
    sizes="calc(100vw - 2rem)"
    width="1200"
    height="1500"
  />
  <img
    src="/images/cedar-ridge-800.jpg"
    srcset="/images/cedar-ridge-800.jpg 800w, /images/cedar-ridge-1200.jpg 1200w, /images/cedar-ridge-1600.jpg 1600w"
    sizes="(min-width: 1024px) 380px, calc(50vw - 2rem)"
    width="1600"
    height="900"
    alt="Descriptive alt text for the destination"
    loading="lazy"
    decoding="async"
  />
</picture>
```
*(Match the wrapper's CSS `aspect-ratio` to the active source at the same breakpoint, e.g., `4 / 5` below `640px` and `16 / 9` at `min-width: 640px`.)*

2. **Format switching (optional, later):** If you ever add AVIF or WebP alongside your JPEGs, wrap `<img>` in `<picture>` with `<source type="image/avif" ...>` and `<source type="image/webp" ...>`. No need to do that now if the existing exports already meet your speed and quality bar.

*(Note: if you want a sanity check on the exact `sizes` expression, share your grid breakpoints, max container width, gap, and target card aspect ratio per breakpoint.)*
