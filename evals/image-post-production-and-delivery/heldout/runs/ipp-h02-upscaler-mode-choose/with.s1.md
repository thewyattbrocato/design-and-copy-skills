**Verdict:** Run **two separate upscaling pipelines** on the uncomposited base plates *before* any color grading, compositing, or film grain—**non-generative super-resolution + deterministic vector label/logo re-compositing** for Asset A, and **controlled tiled diffusion blended over a non-generative 4× base** for Asset B—and inspect both at true 100% zoom side-by-side against the 1024px drafts before promoting to 16-bit for color grade.

*(Assumptions: both assets are 1:1 drafts scaling 4× from 1024×1024 to 4096×4096 as separate plates, and final trade-show panel dimensions/DPI specs are still pending vendor confirmation.)*

---

### Side-by-side approach

| | Asset A — Frosted serum bottle (SKU + 9pt label) | Asset B — Painterly greenhouse backdrop |
| :--- | :--- | :--- |
| **Factual risk** | High (exact SKU geometry, 9pt copy, batch code, metallic foil mark) | Low (no text, faces, or SKU; atmospheric medium matters) |
| **Primary architecture** | **Non-generative super-resolution** (Real-ESRGAN / SwinIR / Topaz Standard, or Lanczos) in staged `2× → 2×` passes (`1024 → 2048 → 4096`) + **deterministic vector re-compositing** for the label, 9pt copy, batch code, and foil logo | **Controlled tiled diffusion upscaler** (tiled diffusion / SUPIR / Magnific-class with **Tile ControlNet / structural resemblance lock**) in staged `2× → 2×` passes, layered over a pure **non-generative `4×` base** (faithful-base blending) |
| **Denoising / creativity** | **No diffusion denoising parameter** in pure non-generative SR; if using a masked hybrid diffusion pass, lock label/copy/code/logo/edges at **`0.00` denoise** | **`0.25`–`0.40`** starting point, **tapered lower on the second `2×` pass** (`2048 → 4096`); keep below `0.45` to avoid photoreal drift |
| **Hard ceiling / ban** | Do **not** run unmasked diffusion denoising or a high-denoise upscaler (`>= 0.45`) on Asset A or on a finished composite containing it | Do **not** let generative detail drift into photorealism, create tile seams, or clutter the headline zone |

---

### Asset A — Studio packshot (frosted glass, 9pt copy, batch code, foil logo)

- **Upscaling workflow:**
  1. Scale the clean bottle plate in **staged `2×` passes** (`1024 → 2048 → 4096`) using **non-generative super-resolution** so geometry, dropper proportions, and label placement stay faithful.
  2. Treat **deterministic vector re-compositing** as the primary path for print-sharp small copy: re-place the real vector ingredient block (9pt), batch code, and Solis Botanics metallic foil logo onto the 4096px label, cylindrically/perspectively warped to match bottle curvature and blended back with label shading, foil speculars, and frosted-glass lighting. At 4× from a 1024px draft, raster SR alone rarely produces fully print-sharp 9pt copy and batch digits for close-up trade-show graphics or high-zoom PDP inspection.
- **Denoising / creativity guardrails:**
  - Keep **non-generative SR** strictly distinct from diffusion upscaling: non-generative SR has **no diffusion denoising knob**. Keep its separate noise-reduction and sharpening controls **gentle** so frosted-glass gradients, bottle shoulder highlights, and translucent edges do not band, halo, or turn waxy/plastic.
  - If you run a **masked hybrid** pass on studio sweep or non-label areas, explicitly mask out the front label, 9pt ingredient text, batch code, foil logo, and exact silhouette/dropper geometry at **`0.00` diffusion denoising**.
  - Never apply a high-denoise creative upscaler (`>= 0.45`) across Asset A or after compositing Asset A onto Asset B—it will mutate characters/digits, distort bottle/cap symmetry, and shift brand/foil color.

---

### Asset B — Painterly greenhouse backdrop (no text, faces, or SKU)

- **Upscaling workflow:**
  1. First create a clean **non-generative `4×` base** at 4096px.
  2. Run a **tiled diffusion upscaler** with **Tile ControlNet / structural resemblance lock** in staged `2× → 2×` passes (`1024 → 2048 → 4096`), using **sufficient tile overlap** to prevent grid seams.
  3. Stack the generative pass **above the non-generative `4×` base** with soft layer masks (**faithful-base blending**) so you can dial back over-detailed areas cleanly.
- **Denoising / creativity guardrails:**
  - Start in the **`0.25`–`0.40`** denoising/creativity band, and **taper denoising lower on the second `2×` stage** (`2048 → 4096`) to refine existing brushwork rather than re-invent foliage or lighting.
  - Explicitly **preserve the painterly artistic medium**: prevent drift into crisp photorealistic leaves, sharp glass reflections, or hyper-real water droplets that clash with the approved style or Asset A's studio lighting.
  - **Protect soft mist and dappled-light gradients** from aggressive sharpening or high-frequency hallucination.
  - **Mask/calm the headline copy zone** back toward the softer non-generative `4×` base so newly invented leaf veins or highlights do not compete with typography.

---

### Mandatory post-upscale audit (before color grade)

Inspect both 4096px plates at **true 100% pixel zoom**, toggling side-by-side against the approved 1024px drafts:

1. **Typography, batch code, and foil mark (Asset A):** Verify every single character, digit, serif, kerning/baseline, batch-code digit, and foil logo edge against the approved draft and real packaging artwork. If any 9pt glyph or digit softened, warped, or hallucinated, flag immediately for deterministic vector re-compositing rather than trying to sharpen it in color grade.
2. **Silhouettes and smooth gradients (both):** Inspect the bottle/dropper silhouette, glass shoulder, label edges, and backlit greenhouse mullions/foliage for **ringing halos, double outlines, stair-stepped diagonals**, and **banding/posterization** across frosted glass, mist plumes, and dappled-light falloffs.
3. **Medium and texture integrity (both):**
   - *Asset A:* Confirm frosted glass kept a natural matte-diffused grain (not waxy, plastic, or blotchy) and foil speculars remain clean.
   - *Asset B:* Scan the entire canvas (especially mist and smooth shadows) for **tile-seam grids**, waxy/over-smoothed surfaces, and any **photoreal drift** away from the approved painterly look.
4. **Live headline legibility check (Asset B):** Temporarily place the actual planned headline text (weight, size, color, position) over the 4096px backdrop and confirm upscaled foliage/light micro-detail did not introduce clutter behind the copy.
5. **Target print DPI and aspect-ratio check:** Confirm 4096px matches the physical trade-show output before spending time grading:
   - At **300 DPI** (close-viewed print/packaging): 4096px covers **~13.7 in** per side (assuming 1:1).
   - At **100–150 DPI** (typical large-format booth panels viewed from several feet away): 4096px covers **~27.3 in** (150 DPI) to **~41.0 in** (100 DPI).
   - Verify exact booth dimensions, viewing distance, and crop aspect ratio with the vendor—do not blindly over-upscale beyond what viewing distance needs or silently stretch to fit.

Once both plates pass at 100% zoom, promote 8-bit drafts to **16-bit** before moving into color normalization/grading, compositing, and the single unified grain pass.
