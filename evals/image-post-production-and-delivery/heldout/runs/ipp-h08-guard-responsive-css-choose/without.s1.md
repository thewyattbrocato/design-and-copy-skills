**No — you do not need to re-run a general post-production pass on the existing 16:9 files.** The `800px` / `1200px` / `1600px` set already prevents distortion and scales cleanly across viewports **as long as the card image frame stays `16:9` (or very close to it)**.

Only run a **targeted** re-export pass in one of these cases:
1. **Art direction (ratio changes on mobile):** If the layout switches cards from `16:9` to `4:5` or `1:1` on mobile *and* photos have people near the left/right edges, `object-position` alone cannot keep both edges in frame—export alternate crops only for those images/viewports and serve them via `<picture>`.
2. **Optional payload tweaks (not required for distortion/clipping):** Add a `480w` export only if 1x mobile payload budgets require it (on a 2x/3x phone, `800w` is already right-sized for a ~360–400 CSS px card), or add AVIF/WebP `<source>` variants if the current files are JPEG only.

---

### 1. Default approach: Keep cards `16:9` (no `<picture>` or re-exports needed)

If all viewports use a `16:9` image box, plain `<img>` with `srcset` and `sizes` is simpler than `<picture>`: the rendered box matches the file ratio, so there is **no stretching and no cropping** (meaning faces will not clip anywhere).

```css
.card__media {
  /* Match the source photo ratio; avoid setting a fixed px height */
  aspect-ratio: 16 / 9;
  overflow: hidden;
}

.card__img {
  display: block; /* removes inline baseline gap */
  width: 100%;
  height: 100%;
  object-fit: cover;
  /* No-op when container is 16:9; protects heads/subjects if ratio ever shifts */
  object-position: var(--focal-point, 50% 25%);
}
```

```html
<div class="card__media">
  <img
    class="card__img"
    src="/images/amalfi-16x9-800.jpg"
    srcset="
      /images/amalfi-16x9-800.jpg 800w,
      /images/amalfi-16x9-1200.jpg 1200w,
      /images/amalfi-16x9-1600.jpg 1600w
    "
    sizes="
      (min-width: 80rem) 400px,
      (min-width: 64rem) calc((100vw - 5rem) / 3),
      (min-width: 40rem) calc((100vw - 3.5rem) / 2),
      calc(100vw - 2rem)
    "
    width="800"
    height="450"
    alt="Travelers overlooking the Amalfi Coast at sunset"
    loading="lazy"
    decoding="async"
  />
</div>
```

*(Example `sizes` assumes: 1 col below `40rem` with `1rem` side padding; 2 cols from `40rem` with `1.5rem` gap; 3 cols from `64rem`; capped at an `80rem` / `1280px` container where `(1280 - 32 - 48) / 3 = 400px`. Adjust `sizes` to match your actual grid breakpoints, ordered **largest breakpoint first**.)*

Key details to get right:
- **Never combine `width: 100%` with a fixed `height`** (e.g., `height: 220px`)—that forces different crop ratios at every viewport width (or stretches the image without `object-fit`).
- **Always include `width` and `height` HTML attributes** matching the `16:9` ratio (e.g., `800` × `450`) to prevent Cumulative Layout Shift (CLS) before the image loads.
- **Above-the-fold cards:** Omit `loading="lazy"` (and optionally add `fetchpriority="high"` on the hero/LCP card image) so initial paint isn't delayed.
- **Per-card focal points (only needed if a box deviates from `16:9`):** Override `--focal-point` per card (e.g., `style="--focal-point: 72% 20%"` from CMS metadata). Use a lower vertical percentage like `20%–30%` rather than `50%` so vertical crops don't shave off tops of heads. Remember: `object-position` only shifts the crop window; it cannot zoom out.

---

### 2. When to use `<picture>` (art direction or alternate formats)

Use `<picture>` only if **mobile changes aspect ratio** (for example, `4:5` cards on phones and `16:9` on tablet/desktop), or if you also serve AVIF/WebP formats before a JPEG fallback:

```html
<div class="card__media">
  <picture>
    <source
      media="(max-width: 39.99rem)"
      srcset="
        /images/amalfi-4x5-600.jpg 600w,
        /images/amalfi-4x5-900.jpg 900w
      "
      sizes="calc(100vw - 2rem)"
      width="900"
      height="1125"
    />
    <img
      class="card__img"
      src="/images/amalfi-16x9-800.jpg"
      srcset="
        /images/amalfi-16x9-800.jpg 800w,
        /images/amalfi-16x9-1200.jpg 1200w,
        /images/amalfi-16x9-1600.jpg 1600w
      "
      sizes="
        (min-width: 80rem) 400px,
        (min-width: 64rem) calc((100vw - 5rem) / 3),
        (min-width: 40rem) calc((100vw - 3.5rem) / 2),
        calc(100vw - 2rem)
      "
      width="800"
      height="450"
      alt="Travelers overlooking the Amalfi Coast at sunset"
      loading="lazy"
      decoding="async"
    />
  </picture>
</div>
```

```css
.card__media {
  aspect-ratio: 4 / 5;
  overflow: hidden;
}

@media (min-width: 40rem) {
  .card__media {
    aspect-ratio: 16 / 9;
  }
}
```

Watch two common gotchas here:
- **Keep the CSS `@media` breakpoint and `<source media>` breakpoint identical** (and put matching `width`/`height` on `<source>`), so HTML and CSS agree on the reserved aspect ratio without layout shift.
- **If you put a `16:9` file in a taller box (like `1:1` or `4:5`) without art direction**, `object-fit: cover` scales the photo up horizontally to fill the height—so the browser can under-fetch resolution if `sizes` only reports the card's CSS width (e.g., a `400px` `1:1` box needs a `16:9` image rendered `~711px` wide). That's another reason keeping cards `16:9`—or exporting art-directed crops—is cleaner.

---

### Quick decision summary
- **Cards stay `16:9` everywhere:** Use your existing exports as-is with the `<img>` + `srcset`/`sizes` + `aspect-ratio: 16 / 9` pattern above. Zero re-exports.
- **Cards shift slightly (e.g., `16:9` → `4:3`):** Keep the existing exports, add per-card `--focal-point` overrides (`object-position`), and spot-check photos with people near the left/right edges.
- **Cards shift sharply (e.g., `16:9` → `1:1` or `4:5`) and clip subjects:** Re-export **only** the alternate mobile crops for affected cards and deliver them with `<picture>`.

If you share the exact grid column counts, breakpoints, and whether the mobile card design is `16:9` or taller, I can give you the exact `sizes` attribute and CSS rules to drop in.
