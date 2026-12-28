This SOP is solid and ready to adopt as written—nothing here is broken or requires a rework.

### What already works well
- **Sequence & master lineage:** Running the low-denoise (`0.15`) fidelity upscale and 100% check *before* neutral grading, compositing, light wrap, and unified grain avoids magnifying noise or blurring seams/shadows. Archiving a 16-bit lossless TIFF master before exporting channel derivatives keeps lineage clean and one-way.
- **Cutouts:** Confirming a true alpha channel (no baked checkerboard), checking at 100% against both `#111111` and `#F8F8F8`, and exporting lossless RGBA PNG directly catches matte halos and avoids destructive quantization.
- **Color & format:** Delivering web exports in sRGB with an embedded ICC profile (WebP primary + JPEG fallback) and keeping print files in wide-gamut RGB until the printer supplies its CMYK profile avoids untagged shifts and premature generic-CMYK conversions.
- **Metadata & provenance:** Selectively removing EXIF/GPS/workstation data while retaining the ICC profile, then signing and verifying C2PA *after* export, prevents wiping color management or invalidating provenance hashes during resize/re-encode.

### Optional verification checks (not blockers)
1. **Explicit master space & multi-ratio note:** Name the exact 16-bit master profile (e.g., Adobe RGB (1998) for shared print + web, or Display P3 for digital-only) so handoffs stay unambiguous. Locking crop/aspect early is fine if deliverables share one ratio; only archive an uncropped full-frame version if future channels will need different aspect ratios.
2. **Tiny text & resized-edge spot check:** During the 100% post-upscale check, look specifically at small product typography, markings, or badges (switch those regions to `0.00` denoise, non-generative upscaling, or vector overlay only if any softening appears). If a cutout ever shows halos only after downscaling, check RGB values in `alpha = 0` pixels and bleed edge color outward.
3. **IPTC/prompt retention & live C2PA check:** Confirm the selective stripper preserves any required IPTC tags (such as `digitalSourceType`) and clears stray generation-prompt chunks if applicable, then verify the C2PA signature on the actual served/CDN file in case the host re-encodes on upload.
