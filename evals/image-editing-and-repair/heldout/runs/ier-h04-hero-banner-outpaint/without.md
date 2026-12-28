### 1. Master Canvas Geometry

Keep the original `1600×2000 px` studio photo at **1:1 native scale** (no stretching, no early upscaling) and build a **5600×2400 px** exact 21:9 master (`7:3`, divisible by 16 for clean model passes and encoding).

Because the source shot is described as *tight*, adding modest top/bottom padding prevents the pitcher rim and bowls from crowding the top navigation bar or bottom fold and provides crop headroom for slight ultrawide variance (e.g., `2560×1080`, 64:27).

| Spec | Recommended Master (tight source) | Minimal-Outpaint Alternative |
| :--- | :--- | :--- |
| **Canvas (exact 21:9)** | **5600 × 2400 px** | 4667 × 2000 px (`2.3335:1`) |
| **Left extension** | **3720 px** (`x: 0–3720`, 66.4%) | 2900 px (`x: 0–2900`, 62.1%) |
| **Original 4:5 photo** | **1600 × 2000 px** (`x: 3720–5320`, `y: 240–2240`, 28.6% W) | 1600 × 2000 px (`x: 2900–4500`, `y: 0–2000`, 34.3% W) |
| **Right extension** | **280 px** (`x: 5320–5600`, 5.0%) | 167 px (`x: 4500–4667`, 3.6%) |
| **Top / bottom extension** | **+240 px top / +160 px bottom** | 0 px / 0 px |
| **New pixels generated** | **76.2%** | 65.7% |

*Use **4667×2000** only if the studio shot already has generous top/bottom margin and you want the stoneware slightly larger in frame.*

```text
0 px                                    3720 px          5320 px 5600 px
+-----------------------------------------+----------------+-----+  0 px
|           Nav clearance (y: 0–312)      |   +240 top     |     |
|   +---------------------------------+   +----------------+     |  240 px
|   |   QUIET NEGATIVE SPACE          |   |                |     |
|   |   (warm plaster, soft falloff)  |   |  ORIGINAL 4:5  | +R  |
|   |   HTML headline + CTA live      |   |  1600 × 2000   | 280 |
|   |   within left ~50% of viewport  |   |  (LOCKED LAYER)|     |
|   |                                 |   |  pitcher +     |     |
|   |      ← shadow tail fades out    |   |  nesting bowls |     |
|===+---------------------------------+===+----------------+=====+  ← leveled wall/table horizon
|       relaxed linen / muted oak          |                |     |
|                                         +----------------+     |  2240 px
+-----------------------------------------+--- +160 btm ---+-----+  2400 px
      |<------ 16:10 crop starts ~1496 px        original center: x=4520 (80.7%)
         |<--- 16:9 crop starts ~1133 px
```

---

### 2. Staged Outpainting Plan (Never One-Shot 76%)

Generating 76% of the canvas in a single pass invites hallucinated props, seam banding, tiling blotches, and crushed resolution near the product. Expand in **overlapping local tiles** (~40–50% existing context per pass, 24–48 px inward feather only on flat wall/table borders—never touching the ceramics):

1. **Stage 0 — Prep, Level & Lock (non-destructive 16-bit stack)**
   - Work from RAW/16-bit TIFF if available.
   - **Straighten the horizon/wall-table line to 0.0° and correct lens distortion first.** Even a `0.5°` tilt drifts ~`32 px` across the `3720 px` left extension (`3720 × tan 0.5°`).
   - **Neutralize corner/edge vignetting** on the original photo before extending; otherwise edge darkening repeats as a vertical shadow band at `x = 3720`.
   - Keep the original `1600×2000` layer **locked at the top** with a hidden guide layer marking `x = 3720`, the horizon line, nav zone, copy zone, and `16:9` / `16:10` crop edges.

2. **Stage 1 — Perimeter Buffer & Shadow-Tail Bridge**
   - Work on a cropped tile around the original photo (~`2300–2400 × 2400 px`) extending **+240 top, +160 bottom, +280 right, and +350–400 left**.
   - **Critical goals:** complete any cropped cast-shadow tail falling down-left from the pitcher and nesting bowls; extend the bright upper-right wall smoothly without clipping to `#FFFFFF`; continue the linen drape curve and table plane with matching depth of field.
   - Generate 3–4 candidates, pick the cleanest seam, mask back to protect 100% of the stoneware.

3. **Stage 2 — Mid-Left Transition Pass (`+1100–1200 px` left)**
   - Slide the working window left with ~45% approved context overlap.
   - **Critical goals:** terminate the cast-shadow tail completely, let linen folds relax into lower-contrast horizontal drapes (or gently taper off to muted oak if natural), and keep plaster mottling broad and soft.

4. **Stage 3 — Far-Left Copy Zone (`x → 0`, 2 overlapping passes or hybrid plate)**
   - Slide left twice more (~`1100–1200 px` each) **or—recommended for cleanest UI output—hybridize** once the shadow tail ends: extend the plaster wall and quiet table edge using sampled texture plates / Healing & Patch / frequency separation plus a subtle directional exposure ramp. This eliminates AI tiling artifacts and stray specks right behind typography.

5. **Stage 4 — Global Unification**
   - **Pixel-lock audit:** toggle `Difference` blend mode on the locked stoneware mask to verify zero pixels changed on the pitcher or bowls.
   - **Horizon audit:** inspect the wall-table junction at **25% zoom** (catches waving lines and broad blotches) and **100% zoom** (catches grain and DOF mismatches). Fix subtle bows with warped/masked strips.
   - **Unified lighting ramp:** apply a wide, masked Curves/Gradient adjustment across the left 60% plaster so the top-right → bottom-left falloff is continuous and hits dark-ink contrast floors (below).
   - **Single global grain layer:** outpainting outputs smoother noise than real camera sensors. Match blur/DOF on the distant wall and lay **one subtle film/sensor grain pass** across the merged canvas so photo and extension fuse invisibly. Convert final exports to **sRGB** (16-bit working → 8-bit dithered output to prevent gradient banding).

---

### 3. Direction, Surface & Prompting Rules

- **Light physics (top-right key):** Keep the upper-right plaster brightest (no blown whites), falling off smoothly down and left into a *luminous, mid-high warm plaster* — not moody shadow. Soft cast shadows project down-left from the ceramics and fade out cleanly before reaching the copy column.
- **Prompting guardrails (Stages 1–3):** Generate tiles at native working scale (never feed the whole `5600 px` strip resized down). **Crucial:** do *not* mention "pitcher", "bowls", or "ceramics" in Stage 2–3 prompts—naming objects makes diffusion models draw extras on the left.

> **Positive template (Stages 2–3):** *"Seamless photographic studio continuation of a matte warm limewash plaster wall and a flat oak table draped in soft natural unbleached linen, gentle diffused daylight coming from off-camera upper right with subtle gradual falloff toward the left, wide open calm negative space, shallow depth of field matching existing background blur, subtle organic plaster texture, soft relaxed linen folds, natural studio grain, zero clutter."*
>
> **Negative / exclude list:** *"objects, ceramics, pottery, bowls, pitchers, vases, cups, cutlery, dried flowers, plants, branches, food, crumbs, props, shadows from unseen objects, window frames, sunlight shafts, dappled light, molding, wainscoting, baseboards, picture frames, cracks, stains, high-contrast wood knots, dark vignette, banding, repeating patterns, text, watermark."*

---

### 4. Dark-Ink Contrast & Scrim Rules

- **Keep text live HTML/CSS** — never rasterize headlines or CTA buttons into the banner.
- **Pair dark ink to the darkest pixel behind the copy box** (not the average wall color), checking across *all* desktop crops (`21:9`, `16:9`, `16:10`).
- **Illustrative target values** *(re-sample exact plaster swatches from your studio photo)*:
  - Warm espresso/charcoal ink (e.g., `#1E1B18`, more cohesive than pure `#000000` for handmade ceramics) on warm plaster `#D8CFC2` yields **~11.2:1**; even if the left falloff dips to `#B8ACA0`, contrast holds at **~7.7:1 (WCAG AAA)**.
  - If a linen fold/shadow beneath the lower CTA dips near `#9E9184`, contrast drops to **~5.6:1** (passes AA `4.5:1`, tighter than AAA). Keep headline + subhead + CTA cleanly **above the wall-table horizon** or brighten the left table shadow slightly.
- **Optional subtle scrim (only if needed):** Avoid heavy opaque cards. If any spot falls below `7:1` body / `4.5:1` minimum, add a plaster-tinted directional veil fading out before the ceramics (`linear-gradient(90deg, rgba(216,207,194,0.28) 0%, rgba(216,207,194,0.14) 48%, rgba(216,207,194,0) 68%)`).
- **Primary CTA:** Solid dark-ink fill (e.g., `#1E1B18`) with warm off-white label (`#F6F2EC`) guarantees crisp affordance even near soft linen texture.

---

### 5. Responsive Cropping & UI Handoff

Because CSS `object-fit: cover` crops horizontally on narrower desktop screens (`16:9` / `16:10`), **do not use `object-position: center`**—it slices off `667 px` from the right on `16:9` and clips into the original studio photo.

Anchor the focal crop at **`object-position: 85% 50%`**:

| Viewport | Visible Slice of `5600×2400` | Pixels Cropped (L / R) | Original Photo (`3720–5320`) Status | Left Quiet Space Remaining |
| :--- | :--- | :--- | :--- | :--- |
| **21:9** (`2520×1080`, `1920×823`) | `0–5600` (100%) | 0 / 0 px | Fully intact (`66.4%–95.0%`) | `66.4%` |
| **16:9** (`1440×810`, `1920×1080`) | `1133–5400` (`4267 px`) | 1133 / 200 px | Fully intact (`60.6%–98.1%`) | `60.6%` |
| **16:10** (`1440×900`) | `1496–5336` (`3840 px`) | 1496 / 264 px | Fully intact (`57.9%–99.6%`) | `57.9%` |
| **Mobile (`<768 px`)** | Use **original 4:5 photo** | — | Uncropped, stacked above/below copy | Solid CSS plaster bg |

- **Copy box constraint:** Set desktop overlay copy to **`max-width: 50%`** (left-aligned inside page container padding) so text never collides with the stoneware even on `16:10` laptops.
- **Image hygiene requirement:** Because `16:9`/`16:10` shift the image left, the zone **`x = 1133–3360 px` (`20%–60%`)** is what actually sits behind live HTML text—keep that band *extra* calm and free of folds/knots/blemishes.
- **Height cap:** Use `aspect-ratio: 21 / 9; max-height: 85svh;` so the full banner + headline + CTA stay comfortably above the fold (`1440×617 px` on 1440px laptops, `1920×823 px` on 1080p desktops).
- **Tablet (`768–1023 px`):** Either serve a right-anchored `16:9` crop from the master with `object-position: 85% 50%` or switch early to the stacked mobile layout if headline length pushes past ~45% width.

```html
<section class="hero">
  <picture>
    <source media="(max-width: 767px)" type="image/avif"
      srcset="hero-4x5-800.avif 800w, hero-4x5-1200.avif 1200w" sizes="100vw">
    <source media="(max-width: 767px)" type="image/webp"
      srcset="hero-4x5-800.webp 800w, hero-4x5-1200.webp 1200w" sizes="100vw">
    <source type="image/avif"
      srcset="hero-21x9-1260.avif 1260w, hero-21x9-1680.avif 1680w, hero-21x9-2520.avif 2520w, hero-21x9-3360.avif 3360w"
      sizes="100vw">
    <source type="image/webp"
      srcset="hero-21x9-1260.webp 1260w, hero-21x9-1680.webp 1680w, hero-21x9-2520.webp 2520w, hero-21x9-3360.webp 3360w"
      sizes="100vw">
    <img src="hero-21x9-2520.jpg" width="2520" height="1080"
      alt="Speckled stoneware pitcher and two nesting bowls on a linen-draped oak table"
      fetchpriority="high" decoding="sync" loading="eager">
  </picture>
  <div class="hero-copy"><!-- Live H1, subhead, primary CTA --></div>
</section>
```

```css
.hero {
  position: relative;
  aspect-ratio: 21 / 9;
  max-height: 85svh;
  width: 100%;
  overflow: hidden;
  background: var(--plaster-far-left); /* sampled hex for seamless load/mobile */
}
.hero img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: 85% 50%;
}
.hero-copy {
  position: absolute;
  inset-block: 0;
  inset-inline-start: clamp(1.5rem, 6vw, 6rem);
  max-width: min(46ch, 50%);
  display: grid;
  align-content: center;
}
```

*(Below `768px`, drop `aspect-ratio: 21/9`, switch `.hero` to a vertical flex/grid stack, give the `<img>` its natural `4/5` aspect ratio, and put `.hero-copy` cleanly on `--plaster-far-left`.)*

---

### 6. Export Ladder & Pre-Ship QA

- **Exact 21:9 desktop exports (sRGB, progressive JPEG fallback):**
  - `3360×1440` (2× Retina / large desktop) — AVIF ~q50–60, WebP ~q78–82, JPG ~q82–85
  - `2520×1080` (standard desktop) — same quality targets; preload this tier (or responsive `<link rel="preload" imagesrcset>`)
  - `1680×720` (1× compact desktop)
  - `1260×540` (small desktop fallback)
- **Mobile 4:5 exports (direct from untouched original):** `1200×1500` and `800×1000`.
- **Compression watch-out:** Smooth warm plaster gradients band easily in AVIF/WebP—inspect the left two-thirds specifically for posterization and apply `0.5–1%` fine luminance dither prior to encoding if contours appear.

**Final Sign-Off Checklist**
- [ ] `Difference` check confirms pitcher and bowls are pixel-identical to the `1600×2000` source.
- [ ] Wall-table horizon reads dead-straight across the full `5600 px` width at 25% and 100% zoom.
- [ ] Top-right key light decays smoothly toward the left; cast-shadow tail fades cleanly with no invented props.
- [ ] Grain, sharpness, and depth-of-field blur match uniformly across the seam and far-left wall.
- [ ] Live dark-ink headline, subhead, nav links, and CTA pass ≥ `4.5:1` (target `≥ 7:1`) over the darkest pixel behind them at `21:9`, `16:9`, and `16:10`.
- [ ] Zero ceramic clipping at `16:9`/`16:10`, cohesive 4:5 stacked mobile view, zero plaster banding in AVIF/WebP, `CLS = 0`.
