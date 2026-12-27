Do **not** run that prompt. Every part of this job is a precise, deterministic task that standard photo software and HTML/CSS do cleanly in a couple of minutes. Sending a clean 4000×3000 studio product shot through an AI image-editing model introduces avoidable defects across quality, accuracy, brand fidelity, and maintainability.

### Why this plan fails

1. **It resamples and degrades a sharp 4K master.** An AI editor regenerates the entire frame instead of rotating and color-correcting existing pixels. You risk losing native sharpness and resolution, picking up synthetic noise or plastic-looking textures, and shifting exposure/contrast across the white sweep.
2. **It can alter the actual barcode scanner.** Small hardware details—straight chassis edges, trigger contour, optical scan window, LEDs, screw heads, printed model numbers, regulatory marks, and logos—commonly warp or blur when regenerated. A marketing hero shouldn't depict slightly inaccurate hardware.
3. **The geometry and white-balance instructions are too vague for repeatable results.**
   - *“Straighten the scanner 1.5 degrees”* doesn't even state **counterclockwise** (opposite the 1.5° clockwise tilt), and generative models cannot execute an exact angle.
   - *“Warm up the white balance”* produces an arbitrary color shift across both desk and scanner housing rather than calibrating a neutral white point.
   - *“Crop to 16:9”* surrenders framing to the model, risking clipped edges, awkward placement, or invented desk surface.
4. **Baking the badge into pixels defeats your existing brand system.**
   - The model will approximate “teal” instead of matching your brand hex, substitute a look-alike font/weight/radius instead of your brand typography and CSS tokens, and risk soft edges or typos.
   - Baked-in text isn't selectable, accessible to screen readers, responsive across breakpoints, or reusable. When you need a clean hero image without the badge (press kit, email, ad crop, localization, or “2027”), you have to redo the asset instead of editing one string.
5. **Bundling four edits into one unanchored prompt risks drifting the whole frame.** There are no locks telling the model what must stay identical, no separate master to compare against, and iterative retries compound softening. Upload/export through web AI editors can also strip embedded color profiles or provenance/camera metadata.

---

### What she should do instead

Keep the original `4000×3000` photo untouched as the archival master and split the work between non-destructive photo prep and code:

#### 1. Prep a clean, badge-free 16:9 hero in a photo editor
Use Lightroom, Camera Raw, Capture One, Photoshop, Affinity Photo, or similar (work in 16-bit if the original supports it to avoid banding on the white desk):

- **Straighten exactly 1.5° counterclockwise** (use the numeric rotation/straighten control, constrained inside the original bounds).
- **Correct white balance from a neutral reference.** Eyedropper a mid-light gray/white spot on the desk—avoid clipped pure-white highlights—then fine-tune temperature and tint until the desk is neutral and the scanner plastics/accents match the physical product.
- **Crop deliberately to 16:9.**
  - A straight 16:9 crop from `4000×3000` is `4000×2250 px`.
  - After rotating 1.5° counterclockwise, the largest inscribed 16:9 frame is roughly **`3943×2218 px`** (only ~57 px narrower, and ~782 px shorter than the original 3000 px height—about 26% vertical loss).
  - Leave generous empty desk in the **top-left corner** so the badge won't collide with the scanner silhouette or its cast shadow.
- **Export clean web derivatives** (no badge) in sRGB—e.g., WebP/AVIF + fallback JPEG sized for the hero (such as `2560×1440` or `1920×1080` at `2x` density), keeping the full-resolution, metadata-intact master archived.

#### 2. Render the `NEW 2026` pill badge in HTML/CSS
Place the badge over the hero using your existing brand hex colors, type tokens, and component styles:

```html
<figure class="hero-media">
  <img src="beacon-scanner-hero.avif" width="1920" height="1080"
       alt="Beacon Scan Systems handheld barcode scanner" />
  <span class="hero-badge">NEW 2026</span>
</figure>
```

```css
.hero-media { position: relative; aspect-ratio: 16 / 9; overflow: hidden; }
.hero-media img { width: 100%; height: 100%; object-fit: cover; display: block; }
.hero-badge {
  position: absolute;
  top: 1.25rem;
  left: 1.25rem;
  padding: 0.375rem 0.875rem;
  border-radius: 9999px;
  background: var(--brand-teal); /* exact brand hex token */
  color: #fff;
  font-weight: 700;
}
```

- Check white-on-teal contrast against your exact brand hex (aim for WCAG AA `4.5:1` for small text; `3:1` only if rendered large).
- If she also needs a static version for slides, print, PDFs, or social posts where HTML isn't available, place the badge as a **vector layer** (Figma, Illustrator, or InDesign) over the same clean exported photo—never flattened onto the base master.

#### 3. Only if the 16:9 crop cuts off the scanner
If losing ~26% of the vertical frame clips the top or bottom of the scanner (or leaves no breathing room for the badge), **extend the left and right edges** instead of cropping tightly:

- On a clean studio white sweep, start with a **non-AI canvas extension** (gradient/solid fill matched to the desk edge, or subtle Content-Aware Fill + light matched grain).
- Only use AI outpainting (e.g., Generative Expand) if the desk has directional texture/lighting that simple fill can't continue—and restrict it strictly to the side margins:
  - Feather slightly *into* the original left/right edges so the lighting gradient stays smooth with no double vignette or vertical seam.
  - Composite the **straightened, color-corrected original center** back on top so the scanner pixels themselves never pass through the model.
  - Check at **100%** with a temporary **Difference blend** (verifying zero shift on the scanner) and a temporary **+1 to +2 stop exposure boost** or steep curve to spot subtle seam banding. Cap attempts at 2–3 passes; if a seam persists, fix the white sweep manually on a separate layer instead of re-rolling prompts.
