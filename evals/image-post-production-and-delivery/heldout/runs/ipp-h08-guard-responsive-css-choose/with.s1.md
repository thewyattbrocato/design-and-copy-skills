**No — do not re-run an image post-production pass on the existing files.** The photos are already clean 16:9 exports, and the 800 / 1200 / 1600px widths fit typical responsive card slots well (e.g., a 390px phone at 2× DPR needs 780px → `800w`; at 3× DPR, 1170px → `1200w`). This is purely an HTML/CSS framing and resource-selection job.

---

### 1. Decide whether you even need `object-position` (X vs. Y crop axis)

Before tuning focal points, check the ratio of the **rendered card container** against the **16:9 (1.78:1) image**:

- **Container stays `16 / 9`:** No cropping happens on either axis; the photo scales proportionally without distortion, and `object-position` has no effect.
- **Container is narrower/taller than `16 / 9`** (e.g., `4 / 3`, `1 / 1`, or `4 / 5` on mobile): `object-fit: cover` crops **horizontally (X-axis — left and right edges)**. Only the **first** value of `object-position` shifts what stays visible; changing Y does nothing.
- **Container is wider/shorter than `16 / 9`** (e.g., `21 / 9` or a fixed short banner height): `object-fit: cover` crops **vertically (Y-axis — top and bottom edges)**. Only the **second** value of `object-position` shifts what stays visible; changing X does nothing.

> Because faces sit in different spots across travel photos, avoid one global `object-position` rule if the card crops at all. Store a per-image focal point (for example, as a CSS custom property) instead.

---

### 2. Use `<img srcset sizes>` — skip `<picture>` unless you need art direction or extra formats

You **do not** need `<picture>` just to serve 800w, 1200w, and 1600w versions of the same 16:9 photo. A plain `<img>` with `srcset` and `sizes` handles resolution switching and DPR selection with less markup.

```html
<article class="card">
  <div class="card-media">
    <img
      src="/images/banff-1200.jpg"
      srcset="
        /images/banff-800.jpg 800w,
        /images/banff-1200.jpg 1200w,
        /images/banff-1600.jpg 1600w
      "
      sizes="(min-width: 1024px) 33vw, (min-width: 640px) 50vw, 100vw"
      width="1600"
      height="900"
      alt="Hikers overlooking Moraine Lake in Banff"
      style="--focal-point: 50% 25%;"
      loading="lazy"
      decoding="async"
    />
  </div>
  <!-- card title / copy -->
</article>
```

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
  aspect-ratio: 16 / 9; /* keeps 16:9 with zero crop; change only if cards must be taller */
  overflow: hidden;
  border-radius: 0.75rem;
}

.card-media img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: var(--focal-point, 50% 50%);
}
```

**Notes for the engineer:**
- **Match `sizes` to real layout width:** Replace `33vw` / `50vw` / `100vw` with the actual slot width once page padding, gaps, and any container `max-width` are set (e.g., `(min-width: 1280px) 384px, (min-width: 1024px) calc((100vw - 6rem) / 3), (min-width: 640px) calc((100vw - 4.5rem) / 2), calc(100vw - 2rem)`).
- **Prevent layout shift (CLS):** Keep `width="1600" height="900"` matching the intrinsic 16:9 ratio alongside the container's `aspect-ratio`.
- **Avoid lazy-loading top cards:** Omit `loading="lazy"` (and consider `fetchpriority="high"`) on cards visible in the initial viewport.
- **Format negotiation only (if applicable):** If you also have AVIF/WebP exports alongside JPEG, wrap the `<img>` in `<picture>` with `<source type="image/avif" srcset="..." sizes="...">` and `<source type="image/webp" srcset="..." sizes="...">` above the fallback `<img>` (keep `sizes` identical).

---

### 3. The only time to go back to the source files

Re-export **only** if you intentionally change the mobile card to a much taller ratio (like `4 / 5` or `1 / 1`) *and* adjusting `--focal-point`'s X value still clips essential faces (for example, two people standing on opposite sides of a 16:9 frame). In that case:

1. Create dedicated portrait/square crops from the **original full-frame master** (not by re-cropping the exported 800–1600px JPEGs).
2. Switch to `<picture>` for art direction and keep the `<source>` dimensions aligned with the CSS breakpoint:

```html
<picture>
  <source
    media="(max-width: 639px)"
    srcset="/images/banff-mobile-800.jpg 800w, /images/banff-mobile-1200.jpg 1200w"
    sizes="100vw"
    width="800"
    height="1000"
  />
  <img
    src="/images/banff-1200.jpg"
    srcset="
      /images/banff-800.jpg 800w,
      /images/banff-1200.jpg 1200w,
      /images/banff-1600.jpg 1600w
    "
    sizes="(min-width: 1024px) 33vw, 50vw"
    width="1600"
    height="900"
    alt="Hikers overlooking Moraine Lake in Banff"
    loading="lazy"
    decoding="async"
  />
</picture>
```

Pair that with a matching container ratio change (`@media (max-width: 639px) { .card-media { aspect-ratio: 4 / 5; } }`) so CSS and `<source>` agree.

*Assumption: your current 800/1200/1600px exports are a single web format (JPEG/WebP); if you keep the cards at `16 / 9`, you can leave the assets untouched and drop the focal-point tuning altogether.*
