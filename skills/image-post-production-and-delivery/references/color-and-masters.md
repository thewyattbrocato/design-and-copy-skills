# Color management, cast normalization, and archival masters

## Bit-depth promotion and archival master standard

Commit to one concrete, unambiguous master standard rather than leaving working color spaces undecided:

1. **Promote 8-bit drafts to 16-bit *before* any profile conversion or grading.** Working in 16-bit integer prevents posterization and shadow/highlight banding during cast correction and color-space transforms. Apply subtle dithering when converting back down to 8-bit channel exports.
2. **Commit to one working color space:**
   - **Default (`Adobe RGB (1998)` at 16-bit):** use whenever offset print and web/social derive from the same master—its wider cyan/green gamut covers commercial CMYK far better than sRGB without the extreme quantization risk of ProPhoto RGB.
   - **Digital-only alternative (`Display P3` at 16-bit):** use for screen-only brands with no offset print output.
3. **Separate editable working files from the software-agnostic archive master:**
   - **Layered working file (PSD/layered TIFF):** keep technical cast neutralization separate from creative campaign look layers so future seasons can re-grade cleanly without fighting baked color looks.
   - **Flattened lossless archive masters:** save a **clean pre-look (neutralized) 16-bit uncompressed/lossless-ZIP TIFF** alongside any campaign-graded 16-bit master in the committed working space with embedded ICC profile, at full uncropped resolution. Keeping a software-agnostic neutralized master guarantees future re-grading starts from clean ground truth without fighting baked creative looks. Never overwrite the master with a compressed export, and derive every web, social, and print file one-way from the master.

## Neutralizing synthetic AI color casts

Generated visuals frequently carry an artificial **split-tone cast** (for example, overly cool shadows paired with garish warm/orange highlights) plus oversaturated midtones.

- **Avoid the global white-balance trap:** sliding global Temperature/Tint fixes one tonal range while pushing the opposite range further off balance.
- **Normalize across tonal ranges with scopes:** use 3-way color balance (Shadows / Midtones / Highlights or Lift / Gamma / Gain) and per-channel RGB curves checked against RGB Parade / Vectorscope scopes to anchor neutral greys, whites, and shadows independently.
- **Attenuate synthetic chroma selectively:** pull back oversaturated midtones via targeted HSL/Vibrance controls while protecting natural skin tones, fabrics, and hero product hues.
- **Batch-match across the set:** review the full series side-by-side in a contact-sheet grid so exposure, contrast floor, and white balance hold steady from frame 1 to frame N.

## Channel conversion: web/social versus commercial print

- **Web and social delivery (8-bit sRGB):**
  - Explicitly **Convert to Profile** (never merely "Assign Profile") from the 16-bit master to **8-bit sRGB** (IEC61966-2.1, **ICC v2** profile for maximum browser and social-app reliability) with **dithering** enabled.
  - Default rendering intent: **Relative Colorimetric** with **Black Point Compensation (BPC)** enabled (preserves neutral precision and in-gamut accuracy). Switch to **Perceptual** only when highly saturated out-of-gamut gradients visibly clip into flat blobs.
  - Always embed the ICC profile—untagged exports render inconsistently across browsers, OS color engines, and social media transcoders.
- **Offset and commercial print (explicit early-binding vs late-binding CMYK):**
  - **Do not convert blindly to generic CMYK early.** Keep the master in wide-gamut RGB until the print vendor supplies its exact press and paper-stock **CMYK ICC profile** (coated vs uncoated sheetfed specs) plus total ink coverage (TAC) limits and preferred delivery standard.
  - Once the vendor profile arrives, **soft-proof** with gamut warning enabled and manually pull clipped out-of-gamut hues back smoothly while checking neutral greys and rich-black limits. Then choose the matching press handoff:
    - **Early-binding CMYK handoff:** convert explicitly to the vendor's CMYK ICC profile (`Relative Colorimetric + BPC`, or vendor-specified intent) and deliver flattened 300 DPI CMYK TIFF or PDF/X-1a with that profile embedded.
    - **Late-binding PDF/X-4 handoff:** keep tagged wide-gamut RGB assets inside PDF/X-4 paired with the vendor's CMYK **Output Intent** profile so the print shop's RIP handles final separation cleanly.
