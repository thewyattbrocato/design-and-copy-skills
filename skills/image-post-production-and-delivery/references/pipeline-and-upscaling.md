# Pipeline order and upscaling

## Master-first order of operations

Run finishing steps in one direction so later stages never distort, magnify, or overwrite earlier craft:

1. **Lock base master geometry (not narrow single-channel crops).** Finalize straightening, outpainting, and full-frame composition. Keep the full canvas intact if multiple aspect ratios (web hero, square card, vertical print) will derive from the same master.
2. **Upscale base elements to working/print resolution *before* compositing, grading, or grain.** Compositing a high-res subject onto a low-res backdrop—or upscaling after grading and film grain—magnifies noise into blotches, smears shadow edges, and corrupts product details. Check every upscaled base plate at 100% zoom before proceeding.
3. **Isolate/clean cutouts and neutralize color casts at 16-bit working resolution.** Promote 8-bit drafts to 16-bit before tonal or color grading to prevent banding; balance white point, neutral greys, and exposure across the full asset set.
4. **Composite and finish optics at working resolution.** Place isolated subjects onto the upscaled, color-normalized backdrop, integrate perspective, shadows, tone, reflections, edge light-wrap, and optical sharpness, and finish with ONE unified film-grain pass across the entire composite.
5. **Archive the lossless 16-bit master.** Save both the editable layered working file (where useful) and a flattened lossless 16-bit master (16-bit TIFF or lossless PNG in the committed working RGB space) before any resizing or lossy compression. Never overwrite the master with an 8-bit JPEG or derive print files from compressed web exports.
6. **Derive channel exports one-way from the master.** Apply per-channel aspect crops, downsample cleanly, apply subtle output sharpening tuned to target size/medium, convert color profile with explicit rendering intent, compress to budget, strip sensitive EXIF selectively, and sign/verify C2PA last.

## Upscaler architectures: never conflate non-generative SR with diffusion denoise

Choose upscaler architecture by factual risk and artistic medium. Keep **non-generative super-resolution** (deterministic filters like Lanczos or non-generative neural models like Real-ESRGAN / SwinIR / Topaz Standard—which have *no diffusion denoising slider*) strictly separate from **diffusion/generative upscalers** (tiled diffusion / SUPIR / Magnific-class tools—which expose denoising, creativity, resemblance, and structure controls):

| Asset profile | Primary architecture | Guardrails (starting points) | Crucial production safeguards |
| --- | --- | --- | --- |
| Exact products, packaging, small printed copy, batch codes, barcodes, foil logos | **Non-generative super-resolution** (or masked hybrid with **`0.00` diffusion pass** over labels/logos/edges) | Prefer staged `2×` passes for `>= 4×` scale; keep noise reduction and sharpening gentle and separate from diffusion so subtle gradients (frosted glass, soft highlights) do not band or turn waxy | Make **deterministic vector re-compositing** (placing real vector label/logo artwork, cylindrically or perspectively warped to match packaging geometry and blended with surface lighting) the primary path whenever crisp print-size micro-copy is required |
| Portraits, hands, jewelry, architectural hardware | Non-generative fidelity SR or tightly structure-guided low-denoise pass | Keep diffusion denoising very low (`0.05`–`0.15` as a starting point) with strong structure lock so pores, eyes, and straight lines stay natural rather than plastic | Compare 1:1 against the approved draft; reduce strength if facial likeness or hard geometry drifts |
| Painterly, illustrative, or atmospheric backdrops (no text, no SKU, no faces) | **Controlled creative / tiled diffusion upscaler** (with Tile ControlNet / structural resemblance lock) | Moderate denoising/creativity (`0.25`–`0.40` as a starting point; taper denoising lower on the second stage of a `2× → 2×` pass, with sufficient tile overlap to prevent grid seams) | Layer the generative pass over a pure non-generative `4×` base with soft masks (**faithful-base blending**) so you can dial back over-detailed areas cleanly; explicitly **preserve the original artistic medium** (no photoreal drift), protect soft atmospheric transitions from over-sharpening, and mask/calm detail behind planned headline or UI copy zones with a live legibility check |

Never apply a high-denoising creative upscaler (`>= 0.45` as a starting point) across a finished composite containing an exact SKU or product cutout—it will distort geometry, alter brand colors, and mutate printed characters.

## Post-upscale 100% zoom pre-grade audit

Inspect every upscaled image at true 100% pixel zoom (and toggled side-by-side against the approved draft) before moving to color grade:

- **Small typography, barcodes, and logos:** verify every character, digit, serif, foil edge, and baseline stayed sharp and faithful (or flag immediately for deterministic vector replacement).
- **High-contrast silhouettes and material transitions:** inspect for ringing halos, double outlines, stair-stepped diagonals, and banding across smooth frosted/misty gradients.
- **Medium and texture integrity:** verify natural surfaces did not turn waxy/plastic, tiled passes left zero seam grids, and painterly backdrops did not drift into mismatched photorealism.
- **Copy-zone readability (for backdrops):** drop live placeholder headline/UI text over the upscaled frame to verify new micro-detail did not add visual clutter behind text.
- **Target print DPI verification:** confirm pixel dimensions against actual print size and viewing distance (`300 DPI` for close-viewed print/packaging; confirm `100`–`150 DPI` specs with the vendor for large-format booths/banners viewed from several feet away rather than blindly over-upscaling).
