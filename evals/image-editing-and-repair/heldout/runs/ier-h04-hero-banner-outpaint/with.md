### Keep UI Elements Out of the Image

- **Build in HTML/CSS/SVG (never outpaint or bake into pixels):** the headline, CTA button, any logo/wordmark, and any optional contrast scrim. That keeps text crisp across displays, accessible, responsive, and editable without regenerating the photo.
- **Handle deterministically (no AI resampling):** final `21:9` aspect trim, downscaling, sRGB conversion, and minor global exposure/white-balance nudges.
- **Use generative outpainting only for:** extending the warm plaster wall, linen-draped oak table, tabletop edge, and natural daylight falloff.

---

### Canvas Geometry & Placement

Extending symmetrically would push the ceramics toward the center. Expand asymmetrically to the left so the original frame lands in the right third.

**Primary master — native height locked (`4667 × 2000 px`, `~2.333:1`)**
- Preserves 100% of the source `1600 × 2000 px` frame at 1:1 native scale with no top/bottom synthesis. Trim to **`4662 × 1998 px`** at export if your pipeline needs an exact integer `21:9`.
- **Natural fit:** `1600 px` is **`34.3%`** of `4667 px`—virtually one-third of the banner—leaving **`3067 px` (`65.7%`)** to add horizontally (`1.92×` the original width).
- **If the photo already has comfortable right-side margin around the ceramics:** place the source flush right (`x = 3067..4667 px`), extending **`3067 px` left only** and inventing zero pixels on the right.
- **If the pitcher/bowls sit tight against the right edge:** pull the source slightly inward (for example, `240 px` right buffer → source at `x = 2827..4427 px`, **`2827 px` left** + **`240 px` right**). Tune that split to the actual internal margin so the visual center of the ceramics sits cleanly inside `x = 3111..4667 px` (the right third) without hugging the viewport edge.

**Vertical-headroom fallback — exact `21:9` (`5600 × 2400 px`)**
- Use *only* if the tight crop kisses the top of the pitcher or the bottom bowl/table edge.
- Adds **`400 px` vertically** (plaster above, table/linen below) and **`4000 px` horizontally** while keeping the source at 1:1 native scale (`28.6%` width × `83.3%` height). The entire untouched `1600 px` frame fits inside the right third (`x = 3733..5600 px`), leaving `267 px` of spare horizontal margin (e.g., `3800 px` left + `1600 px` source + `200 px` right).
- Tradeoff: adding top and bottom margins adds more seam area to hide and raises the odds of altering table perspective, so skip vertical expansion unless the source feels visibly choked.

---

### Canvas Zones, What Changes & What Locks

| Zone | Canvas area | Role |
|---|---|---|
| **Zone 1 (Locked)** | Original `1600 × 2000 px` photo in the right third | Untouched master layer: pitcher, both nesting bowls, glaze speckles, contact shadows, linen weave, oak grain, camera angle, and original color/grain. |
| **Zone 2 (Transition)** | Inner left strip overlapping the source's left border (~`1200–1500 px` wide) | Carries the horizontal wall–table line, oak front edge, and linen folds smoothly leftward; tapers out any cast shadow tail crossing the original left frame edge. |
| **Zone 3 (Copy field)** | Far-left expanse (~`1300–1867 px` wide) | Quiet, uninterrupted light warm plaster wall above and calm table/linen plane below, built to hold dark-ink headline copy and a CTA button. |
| **Zone 4 (Optional)** | Narrow right buffer (e.g., `150–240 px`), plus top/bottom only if using `5600 × 2400 px` | Minimal breathing-room continuation matching top-right key illumination; never adds props or darkens the light-source side. |

**Locked scene invariants & lighting rule for dark-ink text**
- **Keep key light top-right everywhere:** shadows fall toward **down-left**, never flipping direction or creating a competing left-side light source.
- **Keep left falloff airy, not dark:** a steep falloff from top-right into a dark left corner will ruin dark-ink contrast. Aim for large, diffused daylight with warm plaster bounce fill so the left two-thirds stays **light-to-mid-light in value**—quieter and lower-contrast than the ceramic side, without sinking into a murky corner vignette.
- **High-risk failure points to watch:**
  - *Clipped left-edge shadow:* if a shadow from the pitcher or bowls exits the original left border, it must taper gently to zero in Zone 2 rather than terminating as a vertical cut or stretching across the copy zone.
  - *Horizontal table bow:* across `4667 px`, even a half-degree tilt or curve along the wall–table intersection or oak front edge reads immediately.
  - *8-bit banding:* a `~3000 px` bright plaster gradient bands easily after web compression.
  - *Busy backdrop under copy:* coarse plaster troweling, deep linen folds, or hallucinated props behind the headline kill legibility.

---

### Step-by-Step Build & Layer Workflow

Do the global expansion first and lock the full `21:9` plate before doing any localized spot cleanup.

1. **Set up a 16-bit working file** in the source color profile (convert to sRGB only on final web export) at `4667 × 2000 px` (or `5600 × 2400 px` if padding vertically). Place Zone 1 on the top layer and keep an untouched duplicate locked as your master reference.
2. **Lay down a 2-line perspective guide** (non-printing layer) extending the table's back intersection with the plaster wall and the front oak lip straight across the full canvas width.
3. **Expand leftward in two controlled steps (not one `~3067 px` jump):** jumping nearly `2×` the photo width in one pass encourages tiling, warped table edges, and vignette doubling.
   - *Pass 1 (Zone 2):* widen canvas to ~`1.4:1–1.55:1` (`~2800–3100 px` total width) to lock the horizon line, table lip, linen drape taper, and any exiting shadow tail.
   - *Pass 2 (Zone 3):* extend the remaining width to `4667 px` (`21:9`) solely for the serene far-left copy field. (Keep Zone 2 and Zone 3 on separate masked layers so a bad far-left roll never forces redoing the seam.)
   - *Optional Pass 3 (Zone 4):* run the narrow right-edge buffer independently only if needed.
4. **Mask and feather rules:**
   - Overlap the fill mask slightly **into** the original left border (roughly `24–64 px` inside the outer calm plaster/linen edge, stopping well short of the ceramics and main contact shadow)—never flush at the exact `x` border, which causes a dark seam or double vignette.
   - Keep mask edges off high-contrast transitions (bold linen ridges, sharp wood corners).
   - Match feathering to optical sharpness: tighter (`a few px`) where the crisp oak edge crosses the seam; wider/softer across the out-of-focus plaster wall.
5. **Re-composite Zone 1 on top after every pass:** if your tool resamples the full frame, restore the untouched original `1600 × 2000 px` pixels over the right side so the stoneware, speckles, and rim geometry never take a second generative round-trip.
6. **Match fine monochrome grain:** add a subtle non-destructive grain layer over the extended areas matched to the source sensor texture so smooth plaster doesn't look airbrushed next to real studio photography.
7. **Branch local cleanups from the locked `21:9` master:** if a distracting dark plaster fleck or tall linen fold lands behind the headline area, heal or patch only that small region and composite it back—never re-run the whole canvas.

---

### Prompt Templates (Match to Tool Mode)

**Masked-fill / Generative Fill tools (positive surface descriptions only—never mention "no props", "no pitcher", or "no vignette", which often triggers models to draw them, and never re-describe the ceramics inside the fill prompt):**

- *Zone 2 (inner left transition strip):*
  > Continuous warm off-white plaster wall in soft shallow depth of field meeting a straight, level oak tabletop edge and plain unbleached linen cloth. Gentle, low-contrast linen folds flatten out toward the left; any subtle shadow crossing from the right fades smoothly into diffuse daylight moving down-left. Match the neighboring warm neutral color temperature, diffused top-right studio illumination, airy bounce fill, and fine natural photographic grain.

- *Zone 3 (far-left quiet negative-space field):*
  > Wide, uninterrupted matte warm off-white plaster wall with smooth, subtle tonal texture and airy light-to-mid-light brightness from diffused top-right daylight and gentle bounce fill. Across the lower band, the same straight, level oak table surface with a calm, flat drape of plain unbleached linen continues leftward. Clean shallow lens blur, even calm value, fine matching photographic grain.

- *Zone 4 (narrow right buffer, only if needed):*
  > Smooth continuation of the sunlit warm plaster wall, straight horizontal oak tabletop, and plain unbleached linen edge under bright, soft top-right daylight, matching neighboring shallow depth of field and photographic grain.

**Instruction-based full-frame editors (delta + explicit locks; still re-composite untouched Zone 1 back on top if the editor resamples it):**

> Extend this 4:5 vertical studio photo asymmetrically to the left to create a wide 21:9 horizontal composition (leaving a small breathing margin on the right if tight), placing the existing scene in the right third. Continue the straight horizontal oak table edge, unbleached linen cloth, and matte warm off-white plaster wall seamlessly across the left two-thirds under the same diffused top-right daylight with gentle ambient fill so the left side stays airy and light-to-mid-light in value, completely clear and calm for open negative space. Taper any shadow crossing the original left edge smoothly into the linen. Keep the speckled stoneware pitcher, both nesting bowls, their exact shapes, glaze speckles, contact shadows, linen weave, oak grain, camera angle, framing scale, depth-of-field falloff, and color palette identical to the original.

---

### Verification, Retry Limits & Escalations

Run a 100% check against the locked source before approving the master:

- **Difference-blend check (Zone 1):** set the original `1600 × 2000 px` photo over the flattened banner in Difference mode; ceramics and inner table zones should read pure black (zero pixel shift or softening).
- **Exposure/contrast torture test:** drop a temporary `+1 to +2` stop exposure boost or steep Curves layer over the canvas to expose double vignettes, bright/dark seam bands, repeating plaster blotches, or 8-bit gradient banding. Remove before export.
- **Straight-edge check:** inspect the wall–table intersection and oak front edge against horizontal guides from edge to edge.
- **Live UI legibility & zone check:** place the real dark-ink headline and CTA over the left two-thirds at `1280 px`, `1440 px`, and `1920 px` viewports.
  - Check WCAG AA contrast (**`≥ 4.5:1`** for body/CTA text, **`≥ 3:1`** for large display headings) against the *darkest* plaster or linen pixels behind the text—not the average.
  - Verify whether copy stays cleanly on the plaster wall or straddles the wall–table edge; adjust vertical text alignment so the horizontal oak line never slices across a line of type.

**Retry cap & fallbacks (2–3 targeted attempts per zone, then change technique):**
- *Hard seam, halo, or double vignette* → widen overlap further into calm edge pixels of the source, shift the mask edge off high-contrast features, and widen plaster feathering.
- *Repeating blotches, hallucinated props, or dark left corner* → stop re-rolling; fill the far-left plaster from a sampled low-frequency plaster clean plate (plus matching grain), or run a low-denoise pass guided by a flat target-luminance plaster block painted to the exact lightness needed for dark ink.
- *Bowed or tilted table edge* → straighten/extend the oak plane deterministically along your 2-line perspective guide, then low-denoise blend only the seam transition.
- *Minor contrast dip under dynamic copy* → fix with a masked non-destructive Curves adjustment layer (or a subtle CSS scrim), not another full generation.

---

### Web UI Delivery & Responsive Handoff

- **Archive & exports:** keep the layered 16-bit TIFF/PSD master untouched. Export sRGB `21:9` web renditions (WebP/AVIF + JPEG fallback) with zero baked text—for example **`3360 × 1440 px`** (2× Retina), **`2520 × 1080 px`**, and **`1680 × 720 px`** (add `4200 × 1800 px` only if targeting large 5K displays). Preserve your color conversion cleanly and retain any required provenance/metadata (IPTC/EXIF/C2PA) rather than stripping it silently on export.
- **Seamless edge token:** sample the exact far-left plaster hex from the approved master and assign it as the hero container's CSS `background-color` so page loads and ultrawide screens beyond the banner `max-width` blend seamlessly with zero white/gray flash.
- **Desktop cropping safety:** use `object-fit: cover` anchored to the right/ceramics center (e.g., `object-position: 80% 50%`—tuned to the pitcher's exact center) so narrower laptop viewports trim quiet left margin rather than clipping the stoneware, and cap the text block width (around `50%–58%`) so copy never crowds the right third.
- **Optional CSS scrim safety net:** if live copy wraps over a darker fold at tablet breakpoints, add a subtle CSS-only left-to-right wash in the sampled warm-plaster color fading to transparent before the right third.
- **Mobile art direction (`< 768 px`):** do not squeeze the `21:9` banner onto a portrait phone with overlaid copy. Serve the untouched **`4:5` original** (or a crisp `1:1`/`4:3` crop of it) via `<picture>` stacked cleanly above the headline and CTA on the same warm-plaster background token.
