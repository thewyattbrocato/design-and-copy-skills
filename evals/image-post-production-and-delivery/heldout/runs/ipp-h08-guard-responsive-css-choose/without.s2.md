**Short answer: No—don’t re-run post-production if your cards stay 16:9 across breakpoints.** You can solve distortion, layout shift, and responsive delivery entirely in HTML and CSS using your existing `800px`, `1200px`, and `1600px` files.

The one exception is **art direction**: if mobile cards switch from 16:9 to a square (`1 / 1`) or portrait (`4 / 5`) container, CSS alone will crop a large chunk of the width:
- `4 / 3` crops **25%** of a 16:9 photo’s width
- `1 / 1` crops **44%**
- `4 / 5` crops **55%**

If faces sit near the left/right edges—or two people span the frame—no `object-position` value can save both. Only in that case should you re-export dedicated mobile crops (and serve them via `<picture>`).

---

### 1. HTML: skip `<picture>` unless you're swapping ratios or formats

Since all three files share the same 16:9 aspect ratio, you only need **resolution switching** with `<img srcset sizes>`. Do not wrap it in `<picture>` just to pick widths.

```html
<article class="card">
  <div class="card__media">
    <img
      src="kyoto-1200.jpg"
      srcset="
        kyoto-800.jpg   800w,
        kyoto-1200.jpg 1200w,
        kyoto-1600.jpg 1600w
      "
      sizes="
        (min-width: 1280px) 400px,
        (min-width: 1024px) calc((100vw - 5rem) / 3),
        (min-width: 640px) calc((100vw - 3.5rem) / 2),
        calc(100vw - 2rem)
      "
      width="1600"
      height="900"
      alt="Travelers walking past wooden lanterns in Kyoto"
      style="--focal-x: 50%; --focal-y: 25%;"
      loading="lazy"
      decoding="async"
    />
  </div>
  <div class="card__body">
    <h3>Kyoto</h3>
    <p>Four nights across temples, markets, and quiet backstreets.</p>
  </div>
</article>
```

Key details to get right:
- **`sizes` must match the rendered card width** (example assumes `max-width: 1280px`, `box-sizing: border-box`, `padding-inline: 1rem`, and `gap: 1.5rem`). Order conditions from most specific to fallback—the browser stops at the first match. Using `100vw` everywhere makes desktops download `1600w` files for ~400px cards.
- **`width="1600" height="900"`** lets the browser reserve the 16:9 space before the image loads (prevents CLS).
- **Above-the-fold cards:** omit `loading="lazy"` on the first visible row/card (and optionally add `fetchpriority="high"` on the hero/LCP card) so you don’t delay LCP.
- **When to use `<picture>`:** only for **format fallbacks** (e.g., AVIF/WebP `<source type="image/avif">`) or **art direction** (e.g., a separate mobile crop with its own `media`, `srcset`, `width`, and `height` attributes so the ratio updates before load):

```html
<picture>
  <source
    media="(max-width: 639px)"
    srcset="kyoto-mobile-4x3-800.jpg 800w, kyoto-mobile-4x3-1200.jpg 1200w"
    sizes="calc(100vw - 2rem)"
    width="1200"
    height="900"
  />
  <img
    src="kyoto-1200.jpg"
    srcset="kyoto-800.jpg 800w, kyoto-1200.jpg 1200w, kyoto-1600.jpg 1600w"
    sizes="(min-width: 1280px) 400px, (min-width: 1024px) calc((100vw - 5rem) / 3), calc((100vw - 3.5rem) / 2)"
    width="1600"
    height="900"
    alt="Travelers walking past wooden lanterns in Kyoto"
  />
</picture>
```

---

### 2. CSS: lock the container ratio, protect flex cards, and support per-photo focal points

Distortion happens when both `width` and `height` are constrained to a mismatched ratio without `object-fit: cover`. Clipping happens when the rendered box diverges from `16 / 9`. If both photo and container stay `16 / 9`, `object-fit: cover` won't crop at all—it just acts as a guardrail against off-ratio uploads or sub-pixel rounding.

```css
.grid {
  box-sizing: border-box;
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.5rem;
  max-width: 1280px;
  margin-inline: auto;
  padding-inline: 1rem;
}

@media (min-width: 640px) {
  .grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (min-width: 1024px) {
  .grid {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}

.card {
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.card__media {
  aspect-ratio: 16 / 9;
  flex-shrink: 0; /* stops long card text from compressing image height */
  overflow: hidden;
  border-radius: 0.75rem;
}

.card__media img {
  display: block; /* removes inline descender gap */
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: var(--focal-x, 50%) var(--focal-y, 25%);
}
```

Practical notes:
- **Focal-point default (`50% 25%`):** If a container ever crops slightly taller than 16:9, centering at `50% 50%` cuts the top of heads first. Defaulting vertical position near `25%` (upper-middle) is safer for portraits/people, and `--focal-x` / `--focal-y` lets your CMS or data override individual photos cleanly.
- **Avoid hard pixel heights** (like `height: 220px`) on `.card__media` or `img`—that’s what causes cards to crop heavily on wide screens or stretch without `object-fit: cover`.
- **Beware `sizes` mismatch on tall mobile crops:** if you put a 16:9 file inside a `4 / 5` mobile slot, the browser chooses resolution from width alone (`sizes`), which can make the zoomed-in crop look soft on high-DPR phones. That's another reason to keep cards 16:9 or ship art-directed mobile exports.

---

### When you *would* re-run post-production

Re-export only if one of these applies:
1. **Design requires square (`1 / 1`) or portrait (`4 / 5`) cards on mobile** and subjects/faces aren't safely inside the center ~45–55% of the frame.
2. **You need AVIF/WebP variants** (you didn't mention formats) or a smaller **~480–600w** tier to trim mobile bandwidth for 1× devices—nice to have if LCP is tight, not strictly necessary since `800w` already fits 2× mobile screens (`~360–400 CSS px`) well.

Otherwise, keep the current assets and ship the HTML/CSS rules above.
