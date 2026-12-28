Don’t run that prompt. Every single step she asked the AI to do is a **deterministic** edit (rotation, color balance, aspect-ratio crop, and a brand UI badge) that standard tools do exactly and losslessly. Running a crisp 4000×3000 studio product photo through a generative image-editing model trades exactness for re-synthesis—and introduces avoidable risks across product accuracy, image quality, brand consistency, accessibility, and site maintenance.

---

### Why This Plan Breaks Down

**1. Product fidelity and sharpness loss (highest business risk)**
Even "edit" models re-render pixels rather than transforming them mathematically. On a **handheld barcode scanner**, that can subtly distort or hallucinate hardware details buyers and procurement teams actually inspect: logo/wordmark spelling, model labels, regulatory stickers, LED indicators, button icons, lens/aperture geometry, seam lines, and grip texture. It can also soften the sharp studio lighting/micro-contrast you paid to shoot, and many AI editing endpoints downscale inputs/outputs (often to ~1024–2048 px on the long edge), throwing away your 4000×3000 master.

**2. Her prompt gets the tilt direction ambiguous (and AI can't rotate exactly)**
The photo is tilted **1.5° clockwise**, so straightening requires **−1.5° (counter-clockwise)**. Saying only *"straighten the scanner 1.5 degrees"* doesn't specify direction—and generative models don't perform precise angular math anyway. They may over-/under-rotate, tilt it the wrong way (3°), or warp straight edges on the scanner and desk.

**3. "Warm up the white balance" is uncalibrated and unrepeatable**
With no target Kelvin/tint or neutral reference, the model guesses what "warm" means. That risks yellowing the white desk (so it no longer blends with a clean web background), shifting the scanner's actual housing/accent colors away from true-to-life, and breaking consistency across Beacon's product catalog.

**4. "Crop to 16:9" gives you no framing or exact-ratio control**
AI editors frequently return near-16:9 dimensions instead of an exact 16:9 frame, arbitrarily re-scale or reposition the product, or invent/outpaint desk edges instead of doing a pure crop—leaving you no precise control over negative space for the hero layout.

**5. Baking the `NEW 2026` pill into the photo violates your existing design system and breaks the web**
- **Off-brand styling:** Saying *"teal"* ignores your actual brand hex codes, corner radius, spacing tokens, and webfont.
- **Imperfect text rendering:** Small bold UI text rendered as pixels can suffer soft/aliased edges, subtle warping, uneven kerning, or typos—and lossy photo compression (JPEG/WebP) adds ringing artifacts around crisp flat-color edges.
- **Responsive breakage:** Under `object-fit: cover` across desktop, tablet, mobile, and ultrawide screens, a baked-in top-left badge can get clipped off, collide with navigation, or shrink to unreadability.
- **Accessibility & SEO:** Screen readers can't read baked-in text (unless awkwardly stuffed into product `alt` text), browser zoom/high-contrast modes don't work on it, users can't select/copy it, and contrast can't be audited programmatically against your design token.
- **Maintenance cost:** Removing *"NEW 2026"*, changing it to *"NEW 2027"*, localizing it, or updating brand teal becomes a photo re-edit instead of a one-line text/token change.

---

### Prompt Instruction vs. Right Tool

| Her AI Prompt | Why AI Fails | Use Instead |
| --- | --- | --- |
| "Straighten … 1.5 degrees" | Ambiguous direction; warps lines; approximate | Exact **−1.5°** rotation in a photo editor |
| "Warm up the white balance" | Subjective; shifts hardware colors & white backdrop | Neutral white-balance dropper on the white desk + minor Temp/Tint tweak |
| "Crop to 16:9" | Inexact aspect ratio; unpredictable framing/outpainting | Locked **16:9** crop tool constrained inside image bounds |
| "Draw a rounded teal pill … NEW 2026" | Wrong hex/font; soft text; unaccessible; clips on mobile; hard to update | Live **HTML/CSS pill** (or inline SVG) using Beacon's existing tokens |

---

### What She Should Do Instead

#### 1. Edit non-destructively (keep the 4000×3000 original untouched)
Open a copy in Lightroom, Capture One, Photoshop, Affinity Photo, Photopea, or GIMP:
1. **Rotate `-1.5°` (1.5° counter-clockwise)** — confirm visually with a straight grid guide against the scanner's flat edge or desk line rather than trusting the estimate blindly.
2. **Correct white balance** — click a neutral spot on the evenly lit white desk (avoid glare or shadows) to clear the cool cast, then add only subtle warmth if needed. Verify the scanner's real-world colors haven't drifted and the white desk stays even with unclipped highlights.
3. **Crop to exact `16:9`** (constrained inside the rotated image so no empty corners remain):
   - A `1.5°` rotation on `4000×3000` only costs ~57 px horizontally, giving you up to roughly **`3943×2218 px`** (only ~1.4% width loss vs. an unrotated `4000×2250` 16:9 crop).
   - You still have **~680 px of total vertical play** (~340 px above/below center) to position the scanner neatly and leave clean white space in the top-left corner for the badge.
   - If you need extra left/top margin, extend the canvas with matched solid white in the editor (never regenerate the scanner).

*(If she later has dozens of SKU photos needing the same adjustments, script the rotation, crop, and resize deterministically with ImageMagick or `sharp`.)*

#### 2. Export a clean, badge-free web hero asset
- Save a layered **badge-free master** (PSD/TIFF/PNG) for future crops and channels.
- Export web derivatives in **sRGB** (metadata stripped) as **AVIF / WebP** (plus JPEG fallback if needed).
- Generate responsive widths for `srcset` (e.g., `1280×720`, `1920×1080`, `2560×1440`—easily covered by the ~3943×2218 crop for sharp 2× Retina hero display).
- Add explicit `width`/`height` (or `aspect-ratio: 16 / 9`) to avoid layout shift, eager loading / `fetchpriority="high"` for the hero, and `alt` text describing the **scanner** (not the badge).

#### 3. Overlay the `NEW 2026` pill with Beacon's existing HTML/CSS system
Example starting point using your existing tokens:

```html
<div class="hero-media">
  <img
    src="/images/scanner-hero-1920.avif"
    width="1920"
    height="1080"
    alt="Beacon Scan Systems handheld barcode scanner on a white surface"
    fetchpriority="high"
  />
  <span class="hero-badge">NEW 2026</span>
</div>
```

```css
.hero-media {
  position: relative;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  background: var(--surface-white);
}

.hero-media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.hero-badge {
  position: absolute;
  top: clamp(0.75rem, 2.5vw, 1.5rem);
  left: clamp(0.75rem, 2.5vw, 1.5rem);
  padding: 0.35em 0.85em;
  border-radius: 9999px;
  background: var(--brand-teal);
  color: var(--color-white);
  font-family: var(--font-sans);
  font-size: clamp(0.75rem, 1vw, 0.875rem);
  font-weight: 700;
  letter-spacing: 0.04em;
  line-height: 1.2;
}
```

- **Check contrast:** Verify Beacon's exact teal hex with `#FFFFFF` meets **WCAG AA `4.5:1`** for small bold badge text (`≥ 3:1` only applies to bold text ≥ ~18.67 px / 14 pt). Many mid-bright brand teals fail `4.5:1` with white—if yours does, use a darker brand teal shade or dark ink.
- **For non-web uses** (social/Open Graph cards, emails, slide decks): still start from the **same clean 16:9 photo master** and place your **real SVG/vector pill badge** as a separate layer in Figma, Illustrator, or Canva—not baked in by AI.

---

**When would AI actually fit?** Only if you later want a new *lifestyle background* behind an accurately masked studio cutout of the scanner—and even then, keep the scanner pixels untouched and do the rotation, white balance, cropping, and badge in standard tools and code.
