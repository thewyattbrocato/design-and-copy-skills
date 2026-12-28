Treat these two assets with opposite upscaling strategies: **Asset A must be pixel-faithful (with vector label replacement if you have the source artwork), while Asset B can use tightly constrained, style-locked generative upscaling blended back to a faithful base.** Lock both as clean, ungraded **16-bit 4096px masters** before color grading so the grade never amplifies upscaling defects.

---

### Quick Strategy Matrix

| Dimension | Asset A — Serum Packshot | Asset B — Greenhouse Backdrop |
| :--- | :--- | :--- |
| **Primary risk** | Corrupted regulatory text/batch code, warped logo/glass, fake reflections | Style drift (painterly → photoreal), tile seams, busy detail behind headline, banding in mist |
| **Recommended approach** | **Deterministic / faithful SR** on bottle & glass + **vector label composite** (fallback: faithful-only SR, no generative pass) | **Controlled tiled diffusion SR** (or faithful SR + low-creativity polish), **blended back with a faithful 4× base** |
| **Creativity / hallucination** | `0` (off); max resemblance (`1.0` eq.) | Low (`~0.15–0.30`); high resemblance (`~0.75–0.90`) |
| **Diffusion denoise** | `0.00` on label/logo/edges (`0.05–0.15` max if ever touching glass only) | `~0.15–0.30` (sweet spot `0.20–0.25`) |
| **Sharpening / HDR / micro-detail** | Minimal (`~0.10–0.25` max); defer output sharpening until after grade | Very low (`0.00–0.15`); avoid HDR crunch |
| **Key safeguard** | Character-by-character INCI & batch verification + blink diff | Headline-zone detail masking + high-contrast curves QC check for banding/seams |

---

### 1. Upscaling Approach

#### Asset A: Frosted Glass Serum Dropper Bottle
- **Do not run a creative/generative diffusion upscaler on the full frame.** At a 1024px source, **9pt ingredient copy and a small batch code** only have a handful of pixels per glyph. Any generative upscaler—and even aggressive AI "text recovery" toggles—will fabricate plausible-looking but wrong glyphs (`l`/`1`/`I`, `c`/`e`, `rn`/`m`, altered batch digits) and drift the metallic foil logo contours.
- **Recommended pipeline:**
  1. **Bottle, frosted glass, dropper, and lighting:** Run a **non-generative, pixel-faithful super-resolution model** (e.g., Topaz Photo AI/Gigapixel *High Fidelity* or *Standard* with text-recovery disabled on the label, conservative Real-ESRGAN/HAT/SwinIR, or a cloud upscaler's strict *Precision* mode). A native 4× pass (or two gentle 2× passes with a mid-way check) avoids ringing.
  2. **Label, 9pt ingredients, batch code, and metallic foil logo (gold standard):** Replace the upscaled label pixels by compositing the **real print-ready vector artwork** (AI/SVG/PDF) onto the upscaled bottle using curvature warping/displacement, matching the bottle's soft ambient occlusion, frosted substrate falloff, and masked specular highlights on the metallic foil. That guarantees print-sharp, legally accurate copy on both the booth panel and PDP zoom.
  3. **If vector artwork does not exist:** Stay strictly on the faithful SR output (zero generative pass), compare two conservative models side by side over a Lanczos reference, and flag the label for manual re-typesetting against the approved regulatory spec sheet before going to print.

#### Asset B: Moody Painterly Botanical Greenhouse Backdrop
- Because there is **no SKU, text, face, or regulated copy**, controlled synthesis can cleanly rebuild atmospheric texture across the 4× jump—**as long as it preserves the painterly medium and quiet negative space.**
- **Recommended pipeline:**
  1. **Base layer (safety net):** Create a clean **4× faithful upscale** (conservative SR or Lanczos in 16-bit) first.
  2. **Controlled generative pass (optional-to-recommended):** Run a **style-locked, tiled upscaler** (e.g., two `2×` passes rather than one aggressive `4×` jump—such as Topaz *Art & CG* / restrained *Recover*, low-creativity SUPIR/Magnific *Precision*, or tiled FLUX/SDXL with strong Tile ControlNet at `~0.7–0.9`). Prompt strictly for the existing mood and medium (*"moody painterly botanical greenhouse, soft brushwork, mist, dappled sunlight"*)—**never** add buzzwords like *"photorealistic, 8k, intricate veins, razor sharp."*
  3. **Blend & mask back:** Composite the generative pass over the faithful 4× base (typically **50–80% generative opacity**, lower if brushwork looks over-cooked) and **mask more of the softer faithful base into the headline placement zone** and smooth misty gradients so foliage doesn't get noisy behind type.
  4. **Low-risk fallback:** If the booth graphic is viewed mostly at distance and the mist gradients are fragile, the **faithful 4× base + subtle, uniform canvas/film grain overlay** often beats generative upscaling without risking style drift.

---

### 2. Denoising & Creativity Guardrails

#### Asset A Guardrails
- **Creativity / Hallucination:** `0` (minimum slider floor). Keep **resemblance/fidelity pinned to maximum**.
- **Diffusion denoise (only if ever masking non-label areas):** `0.00` (pixel-locked) across the label, logo, dropper glass rims, and batch code; never exceed `0.05–0.15` even on isolated frosted glass.
- **Noise reduction / AI denoise:** Low (`~0.10–0.25`). Heavy denoising turns matte frosted glass waxy/plastic and smears subtle grain transitions.
- **Sharpening / Clarity / HDR / Fractality:** Keep `0` to low (`~0.10–0.25`). Over-sharpening frosted glass and metallic foil causes white/dark ringing halos and brittle sparkle noise. Apply separate output sharpening later for web PDP vs. large-format print.
- **No prompt additions & no auto-tone:** Disable any auto white balance, auto contrast, exposure recovery, or tone-mapping; keep the image flat and neutral for grading. Do not prompt glass descriptors that invite condensation droplets, flares, or extra reflections.

#### Asset B Guardrails
- **Diffusion denoise (tiled img2img / ControlNet Tile):** **`0.15–0.30`** (start at `0.20–0.25`). Above `~0.35`, greenhouse mullions, light-ray angles, and negative space behind the headline start shifting away from the approved layout.
- **Creativity vs. Resemblance:** Low creativity (`~0.15–0.30`, or 1–3 on a 10-point scale); high resemblance (`~0.75–0.90`).
- **HDR / Micro-contrast / Fractality:** **`0–0.15`**. High HDR/micro-contrast kills moody mist softness and creates crunchy leaf edges that fight headline legibility.
- **Denoise / Smoothing & bit depth:** Convert to **16-bit** before upscaling/blending and keep smoothing minimal so you preserve brush texture and don't trigger banding in misty shafts of light.
- **Tile overlap & color lock:** Use generous tile overlap (`128–256px`+) and lock global tone/palette so tiles don't create visible brightness seams or drift the moody green shadows toward neon or gray.

---

### 3. Pre-Grade Inspection Checklist (Inspect *Before* Color Grade)

Color grading exaggerates clipping, banding, halos, casts, and seams. Run these checks on the ungraded 4096px masters first.

#### Both Assets (Universal Technical Checks)
- **Dimensions, bit depth & color profile:** Confirm exact 4096px target dimension, zero unintended crop/aspect shift, **16-bit** working file (TIFF/PSD), and intact working color profile—no accidental sRGB crush, mystery LUT, or double-applied tone curve baked in by the upscaler.
- **A/B blink & Difference overlay:** Stack each 4096px result directly over a Lanczos-resized 1024px reference (toggle visibility + briefly check *Difference* mode) to immediately catch geometry drift, shifted light sources, lost micro-elements, or invented objects.
- **Histogram & dynamic range:** Verify no clipped highlights (foil glints, sunbeams), no crushed blacks (greenhouse shadows, bottle contact shadow), and no unintended green/magenta cast before grading starts.
- **Global artifact sweep (100% view, spot-check at 200%):** Check for edge halos/ringing, chroma speckling, carried-over compression blocks, grid/checkerboard textures, or plastic "AI oil-slick" patches.
- **Booth physical-size reality check:** Verify **effective PPI at final booth dimensions** *now*—4096px gives **~27–41 in** at typical trade-show distance (100–150 PPI), but only **~13.6 in** at close-read 300 PPI. If Asset A prints larger than ~14 in and attendees inspect the label up close, confirm the vector label is kept live so it can rasterize at full output resolution after grading.

#### Asset A–Specific Checks (Packshot)
- **Character-by-character copy & code audit (100–200%):** Read every glyph of the **9pt ingredient list** (INCI spelling, punctuation, capitalization, commas) and every character of the **batch code** directly against the approved spec sheet—never approve by glancing. Flag swapped lookalikes (`l`/`1`/`I`, `0`/`O`, `e`/`c`, `rn`/`m`) and wavy baselines.
- **Metallic foil logo fidelity:** Compare logo silhouette, fine hairlines, kerning, and corner sharpness against the master vector mark. Confirm the foil reads as clean metallic stamping—not liquid chrome, puffy bevels, or noisy glitter.
- **Bottle geometry & optics:** Check vertical wall straightness, neck/shoulder symmetry, centered dropper bulb, continuous inner pipette tube, clean cap-collar threads, believable serum meniscus, and zero bent/melted rims.
- **Frosted texture & shadow continuity:** Confirm uniform, realistic frosting (no blotchy patches, plastic smoothing, or phantom droplets) and clean, un-banded grounded contact shadow/reflection.
- **Cutout/alpha edge check (for PDP):** If placing on a solid/white PDP background, view the masked bottle against white, black, and 50% gray to catch light/dark fringing, halos, or stair-stepped edges.

#### Asset B–Specific Checks (Greenhouse Backdrop)
- **Tile seam scan (mandatory for tiled upscaling):** Sweep straight across regular tile intervals (e.g., 512/1024px) at 100%—especially through mist, light rays, and glass panes—for faint density, brightness, or sharpness steps.
- **Banding & blotch reveal test:** Temporarily put a steep S-curve adjustment layer on top (purely for inspection, then delete/hide) to expose hidden **8-bit posterization/banding** or chroma blobs in misty highlights and dark corners before grading amplifies them.
- **Style consistency ("still painterly?"):** Verify the image didn't split into mixed resolutions (crisp DSLR leaf veins in one quadrant, soft painted strokes in another) or drift out of the approved painterly feel.
- **Structural logic & hallucination scan:** Confirm greenhouse mullions/steel framing remain straight and unbroken, light shafts point consistently from one source, and foliage contains no accidental pareidolia faces, phantom critters, or squiggly fake lettering.
- **Live headline legibility check:** Temporarily place the real headline (final size, weight, and color) over the ungraded 4096px master to confirm upscaled micro-foliage hasn't raised local contrast or visual clutter behind the text.

---

### Handoff Order
Once both masters pass inspection, **archive the clean, ungraded, unsharpened 16-bit 4096px files**, run color grade as a non-destructive layer stack, and only then branch into **web PDP** (sRGB, responsive crops, light screen sharpening, WebP/AVIF + JPEG fallback) and **trade-show booth** (printer ICC/CMYK soft-proof, bleed, print-distance sharpening, and live vector label rasterization if applicable).
