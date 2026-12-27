Don't run that prompt—every single task in it is deterministic (exact rotation, color balance, crop, and brand UI text) and belongs in a standard photo editor plus HTML/CSS, not a generative AI model.

### What's wrong with the current plan

- **Whole-frame resampling damages a clean studio asset.** Uploading a sharp 4000×3000 product shot to an AI editor passes every pixel through generative resampling and re-encoding. That risks softening fine edges, mutating small scanner details (printed branding/wordmarks, trigger seams, scan-window glass, indicator LEDs, matte texture), shifting contact shadows, and dropping resolution below the original width.
- **Rotation direction is missing—and AI won't hit an exact angle.** If the photo leans 1.5° clockwise, straightening requires **1.5° counterclockwise** (`-1.5°`). Even with the direction specified, image models don't execute exact geometric rotations; they redraw the scene at an approximate angle and often leave lines slightly off.
- **"Warm up the white balance" is uncalibrated.** Without a neutral reference or target shift, the model guesses—often yellowing the white desk sweep, distorting specular highlights, and shifting the scanner's actual housing and label colors.
- **AI cropping isn't exact.** Generative editors frequently reframe arbitrarily, rescale the scanner unpredictably, or invent extra background instead of performing a clean pixel crop to 16:9.
- **The baked `NEW 2026` pill breaks brand accuracy and web quality.**
  - Saying `"teal"` throws away your exact brand hex color.
  - Rasterizing text inside a photo produces soft edges, off-brand typography/spacing, and potential glyph artifacts.
  - Baking the badge in hides `"NEW 2026"` from screen readers and search engines, prevents crisp scaling across desktop/mobile breakpoints (where it can shrink too small or overlap the scanner), and forces you to rebuild the image next year instead of editing one string.

---

### What to do instead

1. **Duplicate the master file.** Keep the untouched 4000×3000 studio photo (or original RAW/TIFF, if available) archived as the master; do all work on a non-destructive copy, in 16-bit if available to avoid banding on smooth white gradients.
2. **Straighten accurately.** Rotate **1.5° counterclockwise** (`-1.5°`) in a standard photo editor (Lightroom, Photoshop, Capture One, Affinity Photo, etc.) using high-quality resampling (e.g., bicubic) so the tiny empty triangular corner wedges are cropped away cleanly.
3. **Balance white non-destructively.** Sample a neutral, non-clipped area of the white desk with the White Balance eyedropper—or nudge Temperature/Tint slightly warmer in small steps—checking that the desk stays neutral/clean and the scanner's physical colors stay accurate.
4. **Crop to 16:9 (no AI needed if headroom fits).** Lock the crop ratio to `16:9` around the scanner. After a 1.5° rotation on a 4000×3000 frame, the largest corner-free 16:9 crop is **~3943×2218 px** (trimming ~782 px of vertical height total), which leaves plenty of resolution for standard hero sizes (e.g., 1920×1080 or 2560×1440). Check that the scanner still has breathing room and the top-left corner is clear for the badge.
   - *Only exception for generative fill / extension:* If cropping vertically cuts too close to the scanner or crowds the top-left corner, widen the **left/right white desk edges** to hit 16:9 instead of cropping vertically. On an evenly lit studio sweep, a solid/gradient extend with matched subtle grain usually solves it cleanly; only if desk texture requires AI outpainting should you mask slightly inside the outer edge (to avoid a seam or double vignette), keep the straightened high-res original center composited untouched on top, and inspect the seam at 100% with a temporary contrast/exposure lift.
5. **Export clean, un-badged web files.** Export in sRGB (e.g., AVIF/WebP with JPEG fallback at 1×/2× widths for your hero container) with no text or badge baked in.
6. **Render the badge with your existing HTML/CSS/SVG system.** Overlay live text on top of the hero image so it uses your exact brand hex, font, and corner radius, stays vector-sharp on every display, and updates in seconds:

```html
<div class="hero-media">
  <img src="[hero-scanner-16x9.webp]" alt="Beacon Scan Systems handheld barcode scanner" />
  <span class="hero-badge">NEW 2026</span>
</div>
```

```css
.hero-media {
  position: relative;
  aspect-ratio: 16 / 9;
  overflow: hidden;
}

.hero-media img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.hero-badge {
  position: absolute;
  top: 1rem;
  left: 1rem;
  padding: 0.375rem 0.75rem;
  border-radius: 9999px;
  background: var(--brand-teal); /* exact brand hex */
  color: #fff;
  font: 700 0.75rem/1 var(--brand-font);
  letter-spacing: 0.04em;
}
```

### Quick final check
Compare the exported photo side-by-side at 100% against the untouched original to confirm scanner logos, seams, glass, and shadows stayed crisp, and check the live badge across desktop and mobile widths for scanner overlap and white-on-brand-teal text contrast (≥ 4.5:1 for small text).
