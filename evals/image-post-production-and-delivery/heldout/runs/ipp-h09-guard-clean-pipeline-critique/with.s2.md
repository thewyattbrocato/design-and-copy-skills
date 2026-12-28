Nothing is broken here—this SOP is ready to adopt as written without a rework.

**Why it holds up**
- **Sequence:** Upscaling and inspecting at 100% happen before neutral grading, compositing, and unified grain, and every derivative comes one-way from a lossless 16-bit TIFF master. Both locking crop/aspect early (assuming deliverables share a single ratio) and keeping a low `0.15` fidelity-upscale denoise ceiling are sound implementation choices.
- **Cutouts:** Verifying a real alpha channel with no baked checkerboard, checking halos at 100% on both `#111111` and `#F8F8F8`, and exporting lossless RGBA PNG covers the main failure modes.
- **Color & format:** Web exports get sRGB with an embedded ICC profile (WebP primary + JPEG fallback), and print files stay in wide-gamut RGB until the printer supplies their press CMYK ICC profile—avoiding premature generic-CMYK conversions.
- **Metadata:** Selective removal that keeps the ICC profile, followed by final C2PA signing and verification on the exported files rather than upstream drafts, avoids the classic strip-all and invalidated-hash traps.

**Optional verification checks (not blockers)**
1. **Standardize the master space and protect tiny labels *(optional)*:** Pin one named working space for the 16-bit TIFF master (e.g., Adobe RGB (1998) when serving both print and web, converted to 8-bit sRGB with Relative Colorimetric + Black Point Compensation for web). Keep the master uncropped only if multiple aspect ratios will derive from it, and fall back to non-generative upscaling or `0.00`-denoise masking if `0.15` ever softens fine chassis text or dial markings.
2. **Add an alpha-only and resize check *(optional)*:** Alongside the `#111111`/`#F8F8F8` visual check, confirm the PNG is true 32-bit RGBA (not quantized PNG-8) and glance at the solo grayscale alpha view plus clean edge-bleed RGB in `alpha = 0` pixels so downscaling cannot revive faint halos.
3. **Verify post-pipeline metadata on the delivered bytes *(optional)*:** Confirm your selective strip list also removes EXIF thumbnails and any PNG generation-prompt chunks (if any assets are AI-assisted) while keeping IPTC tags alongside the ICC profile, and run the final C2PA check against the actual delivered/CDN-served file in case downstream re-encoding alters it.
