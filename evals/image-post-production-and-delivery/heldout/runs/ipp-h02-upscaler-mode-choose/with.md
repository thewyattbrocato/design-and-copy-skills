**Verdict:** Upscale both approved `1024px` plates to `4096px` (`4×`) as **separate base assets *before* any color grading, compositing, or film grain**, using opposite upscaler architectures for each asset. Never run a single shared diffusion pass across both.

*(Assumptions: full-frame geometry is locked before upscaling, no narrow PDP crop has been taken yet, and both assets will enter a 16-bit Adobe RGB (1998) master for combined trade-show print + web PDP output.)*

---

### 1. Upscaling Approach by Asset

| Aspect | Asset A — Serum Dropper Bottle (`1024px → 4096px`) | Asset B — Greenhouse Backdrop (`1024px → 4096px`) |
| --- | --- | --- |
| **Risk Profile** | Factual/SKU-critical: 9pt copy, batch code, metallic foil logo, exact bottle silhouette | Non-factual atmospheric/painterly backdrop with planned headline overlay |
| **Primary Architecture** | **Non-generative super-resolution** (e.g., Real-ESRGAN, SwinIR, Topaz Standard, or deterministic Lanczos) — **not** a diffusion upscaler | **Controlled tiled diffusion upscaler** (SUPIR / Magnific-class / tiled diffusion with **Tile ControlNet / structural resemblance lock**) |
| **Scaling Strategy** | **Staged `2× → 2×` passes** (`1024 → 2048 → 4096`) to avoid smearing micro-edges or blowing out soft frosted gradients | **Staged `2× → 2×` passes** with **sufficient tile overlap** to prevent grid seams |
| **Key Production Safeguard** | **Deterministic vector re-compositing** is the primary standard for print-sharp small copy: overlay real vector artwork for the label, 9pt ingredients, batch code, and foil logo, cylindrically/perspectively warped to the curved bottle and blended with the glass/foil lighting and specular reflections | **Faithful-base blending:** generate a pure non-generative `4×` base layer underneath, put the tiled diffusion pass above it, and blend with **soft masks** so you can dial back over-detailed areas and calm the headline zone without regenerating |

> **Keep these technologies strictly separate:** Non-generative super-resolution has **no diffusion denoising slider**. Do not treat noise-reduction (NR) sliders in a non-generative upscaler as interchangeable with denoising/creativity strength in a diffusion upscaler.

---

### 2. Denoising, Creativity & Medium Guardrails

#### Asset A (Bottle Packshot)
- **Diffusion denoising / creativity:** **`0.00` (off)** across the entire front label, 9pt ingredient copy, batch code, metallic foil logo, and exact SKU/dropper silhouette.
  - Even if you test a masked hybrid diffusion pass on non-critical background areas outside the bottle, lock the entire bottle/label mask at **`0.00`**—never run an unmasked diffusion upscaler over packaging text or geometry.
  - **Hard ban:** Never apply a high-denoising creative pass (`>= 0.45`) to any composite containing this SKU; it mutates characters, warps glass proportions, and shifts brand colors.
- **Non-generative NR & sharpening:** Keep **both gentle and separated from diffusion**. Aggressive noise reduction erases fine frosted-glass tooth (turning etched glass into waxy plastic) and induces tonal banding across smooth backlit highlights; aggressive sharpening creates ringing halos around the foil logo and label borders.

#### Asset B (Painterly Greenhouse Backdrop)
- **Starting diffusion denoising / creativity:** **`0.25`–`0.40`** with **Tile ControlNet / structural resemblance lock** enabled so the dappled sunlight beams, mist layers, and greenhouse framing stay anchored to the approved `1024px` plate.
- **Second-stage taper:** Lower denoising on the `2048px → 4096px` pass relative to the first `2×` pass so stage 2 refines acuity rather than inventing noisy micro-foliage or altering brushstrokes.
- **Medium preservation (no photoreal drift):** Explicitly guide/constrain the upscaler to **keep the original painterly brushwork and soft atmospheric transitions**. Watch carefully for leaves or mist turning hyper-photographic, which breaks visual cohesion with the approved mood.
- **Atmospheric & copy-zone restraint:** Keep sharpening light on mist and bloom highlights so soft gradients do not band or halo, and **mask back diffusion detail over the planned headline zone** using your non-generative `4×` base layer so crisp foliage doesn't compete with type.
- **Upper limit:** Avoid high-denoise settings (`>= 0.45`) that drift composition, shift lighting mood, or turn calm negative space into busy texture.

---

### 3. Mandatory Post-Upscale Inspection (Before Moving to Color Grade)

Open both `4096px` plates at **true 100% pixel zoom** (never fit-to-screen) and **toggle side-by-side against the approved `1024px` draft**. Do not enter color grading until every check passes:

1. **Micro-typography, batch code & foil logo (Asset A):**
   - Read every character, digit, serif/stroke weight, kerning pair, baseline, batch-code numeral, and foil-edge contour.
   - Check that no letter melted, swapped, doubled, or thickened unevenly. If the `9pt` copy or batch code is even slightly soft or drifted at `4096px`, **flag it immediately for deterministic vector re-compositing** rather than trying to sharpen it later.
2. **High-contrast silhouettes & material transitions (Assets A & B):**
   - Scan bottle shoulders, dropper glass edges, foil highlights, label boundaries, and backlit greenhouse mullions for **ringing halos, double outlines, or stair-stepped diagonals**.
   - Check smooth gradients—**frosted glass falloff (A)** and **mist / dappled light blooms (B)**—for **posterization or tonal banding** before any color moves amplify them.
3. **Medium, surface & tile-seam integrity (Assets A & B):**
   - **Asset A:** Verify frosted glass still shows natural matte/etched scatter (not waxy, smeared, or plastic) and the metallic foil logo reads cleanly without speckle or muddy reflections.
   - **Asset B:** Pan slowly across expected tile boundaries checking for **grid seams, exposure shifts, or repeating hallucinated patterns**. Verify foliage stayed **painterly** (no mismatched photoreal patches) and mist stayed soft.
4. **Live headline legibility check (Asset B):**
   - Drop the **actual planned headline (or live placeholder text)** at trade-show and web-PDP scale directly over the `4096px` backdrop to verify newly generated detail did not introduce clutter or drop contrast behind copy.
5. **Physical print DPI & aspect-ratio check (before locking the master):**
   - Verify `4096px` against the **actual booth print dimensions and viewing distance** instead of blindly over-upscaling:
     - **300 DPI** (close-viewed print/packaging): `4096px` ≈ **13.65 in**
     - **150 DPI** (large-format viewing): `4096px` ≈ **27.31 in**
     - **100 DPI** (large-format booth/banner viewed from several feet away): `4096px` ≈ **40.96 in**
   - **Confirm the vendor's booth DPI target (`100`–`150 DPI` is typical from several feet away)** and check that the physical booth panel matches your aspect ratio. If the printed panel exceeds `4096px` at the vendor's required DPI or has a different ratio, resolve the exact pixel/framing gap now rather than silently stretching or upscaling again after grading.

**Next stage gate:** Once both `4096px` plates pass 100% zoom inspection, **promote to 16-bit before any color transforms or grading** (to preserve smooth frosted-glass and mist gradients), then run cast neutralization, grading, compositing, unified grain, and archive the lossless 16-bit master before deriving booth and PDP exports.
