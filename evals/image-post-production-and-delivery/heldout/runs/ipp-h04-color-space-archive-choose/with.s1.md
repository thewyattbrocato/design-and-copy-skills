Standardize on **one 16-bit Adobe RGB (1998) working and archival pipeline**, **two flattened 16-bit lossless TIFF archive masters per image** (pre-look neutralized + campaign-graded), **3-way tonal normalization** (not global white balance) across the 16-frame set, **explicitly converted 8-bit sRGB ICC v2 exports** for web/social, and **deferred vendor-profiled CMYK separation** for the offset lookbook.

> **Assumptions:** Raw untagged 8-bit PNGs are treated as **sRGB-encoded** (verify visually against raw previews before batch processing); print trim dimensions, bleed, raw PNG pixel dimensions, and the print shop's press/paper ICC profile are not yet supplied.

---

### 1. Standard at a glance

| Artifact | Color space & ICC profile | Bit depth | Format & compression | Source / rule |
| :--- | :--- | :--- | :--- | :--- |
| **Raw ingest** (`00_raw_ingest/`) | Untagged (treat as sRGB IEC61966-2.1) | 8-bit | Original PNG | Read-only; never overwrite or edit in place |
| **Working master** (`01_working_masters/`) | `Adobe RGB (1998)` (embedded ICC) | 16-bit integer | Layered PSD or layered TIFF | Full uncropped frame; non-destructive layer groups |
| **Pre-look archive master** (`02_archive_masters/neutral/`) | `Adobe RGB (1998)` (embedded ICC) | 16-bit integer | Flattened TIFF (uncompressed or lossless ZIP) | Cast normalization **ON**, campaign look **OFF** |
| **Campaign-graded master** (`02_archive_masters/graded/`) | `Adobe RGB (1998)` (embedded ICC) | 16-bit integer | Flattened TIFF (uncompressed or lossless ZIP) | Cast normalization **ON**, campaign look **ON** |
| **Web banners & IG/LinkedIn** (`03_exports/web_social/`) | `sRGB IEC61966-2.1` (**ICC v2**, embedded) | 8-bit (dithered) | High-quality JPEG or WebP (lossless PNG only for flat UI/text graphics) | One-way convert from graded master; per-placement crop |
| **Offset lookbook** (`03_exports/print_lookbook/`) | **Held in `Adobe RGB (1998)`** until vendor profile arrives; then vendor CMYK ICC | 16-bit RGB master → vendor-spec 8-bit CMYK (or RGB inside PDF/X-4) | 300 DPI flattened CMYK TIFF / PDF/X-1a (early-binding) **or** PDF/X-4 + CMYK Output Intent (late-binding) | One-way from graded master after soft-proof approval |

---

### 2. Color-space & bit-depth rules (ingest trap to avoid)

1. **Assign sRGB first, *never* Adobe RGB.**
   Because the raw PNGs are untagged, you must explicitly declare what their code values mean before converting:
   - **Step A:** `Assign Profile → sRGB IEC61966-2.1` (do not assign `Adobe RGB (1998)` directly to sRGB-encoded values—that immediately stretches saturation and makes the garish teal-and-orange cast worse). Verify visually that appearance matches the approved raw preview.
   - **Step B:** Convert mode from **8-bit → 16-bit integer** *before* any profile conversion, cast correction, or grading. This gives 65,536 levels/channel instead of 256, preventing comb histograms, shadow crushing, and banding in smooth editorial walls, backdrops, and fabrics.
   - **Step C:** `Convert to Profile → Adobe RGB (1998)` using **Relative Colorimetric + Black Point Compensation (BPC)** so appearance stays identical while placing the file inside the 16-bit working envelope.
   - *(Order check: if any frame's raw pixel dimensions fall short of the lookbook's print size at 300 DPI, complete required upscaling and structural cleanup **before** cast normalization, creative grading, or film grain.)*

2. **Why `16-bit Adobe RGB (1998)` is the committed standard.**
   - **Beats `sRGB` master:** sRGB clips cyan/green gamut volume that commercial offset CMYK can print—hurting editorial teals, greens, and deep tones.
   - **Beats `Display P3` master:** Use Display P3 only for digital-only brands with no offset print output. Because Briar & Loom shares masters across web and offset print, Adobe RGB (1998) covers the CMYK cyan/green gamut better.
   - **Beats `ProPhoto RGB` master:** ProPhoto's extreme gamut wastes code values on non-visible colors and increases quantization and out-of-gamut clipping risk during conversion and separation from 8-bit-origin generated assets.

3. **Dither on the way back down to 8-bit.**
   Keep grading and transforms strictly in 16-bit; enable **dithering** whenever converting from 16-bit to 8-bit web/social exports so smooth gradients do not re-band.

---

### 3. Cast-normalization rules (fixing the teal-and-orange cast across 16 frames)

This defect is a **synthetic split-tone cast** (cool cyan/teal pushed into shadows, garish orange/amber pushed into highlights, plus oversaturated midtones).

- **Ban global White Balance / Temperature & Tint as the primary fix.** Warming global temperature neutralizes teal shadows but pushes orange highlights further amber; cooling tames orange highlights but turns shadows heavily cyan.
- **Keep Technical Normalization strictly separate from the Creative Look** inside each working file (`01_working_masters/`):
  - **Bottom layer:** Approved full-frame raster (post-upscale if needed).
  - **Group 1 — Technical Cast Normalization (Pre-Look):**
    1. **3-way Color Balance** (Shadows / Midtones / Highlights, or Lift / Gamma / Gain, with luminosity preserved): pull teal/cyan out of Shadows (gentle red/yellow counterbalance), pull excess orange/amber out of Highlights toward neutral white, and balance Midtones independently.
    2. **Per-channel RGB Curves (R / G / B):** refine the tonal crossover where teal shadows meet warm midtones and highlights. Check quantitatively with **RGB Parade** and **Vectorscope** scopes rather than relying on memory or an uncalibrated monitor; align `R = G = B` on known neutral surfaces (plaster, stone, off-white backdrops, grey weaves, anchor blacks).
    3. **Selective chroma attenuation (HSL / Vibrance):** pull back oversaturated **Cyan/Aqua/Blue** and **Orange/Yellow/Amber** bands and overly hot midtones while masking/protecting natural skin tones, hero products, and intentional fabric colors.
    4. **Temporary Luminosity / B&W check layer (disabled at export):** verify shadow floor and highlight roll-off are clean without crushed dark textiles or clipped whites.
  - **Group 2 — Creative Campaign Look (toggleable):**
    - Put any intentional Briar & Loom editorial warmth, contrast curve, or subtle toning here—never merged into Group 1. Future seasons can disable or replace Group 2 cleanly.
- **Batch-match all 16 frames side-by-side:**
  1. Pick 1–2 hero anchor frames that represent the campaign's target exposure, contrast floor, neutral balance, and chroma ceiling.
  2. Arrange all 16 normalized frames together in a **contact-sheet proof grid** on a neutral middle-grey surround in the same working space (`Adobe RGB (1998)`).
  3. Match exposure, shadow floor, neutral grey alignment, and saturation ceiling sequentially from frame 1 to frame 16 before locking Group 2.

---

### 4. Master-versus-derivative rules

Enforce a strict **one-way pipeline**—never overwrite a master, never derive print from web or web from print, and never reopen a lossy JPEG/WebP as an editing source:

```text
00_raw_ingest/              (untouched 8-bit PNGs, read-only)
   └─ Assign sRGB → Promote 16-bit → Convert Adobe RGB (1998) [+ upscale if needed]
01_working_masters/         (16-bit Adobe RGB layered PSD/TIFF; uncropped)
   ├── [Group 1 ON,  Group 2 OFF] → 02_archive_masters/neutral/   (flattened 16-bit lossless TIFF)
   └── [Group 1 ON,  Group 2 ON ] → 02_archive_masters/graded/    (flattened 16-bit lossless TIFF)
                                        ├── → 03_exports/web_social/      (one-way: crop, resize, sharpen, convert 8-bit sRGB ICC v2)
                                        └── → 03_exports/print_lookbook/  (one-way: soft-proof w/ vendor ICC, crop/place, separate)
```

- **Why keep *both* flattened 16-bit archive masters:** The **pre-look neutralized TIFF** guarantees software-agnostic long-term re-grading without fighting baked creative looks or app-specific adjustment layers. The **campaign-graded TIFF** is the single deterministic parent for every current Briar & Loom export.
- **Full-frame uncropped masters:** Store masters at full uncropped aspect ratio so storefront banners, social ratios, and lookbook spreads crop independently at export time.
- **No baked output sharpening:** Apply output sharpening per derivative size and medium (screen vs. offset press) during export, never into `02_archive_masters/`.
- **Naming convention:** Encode lineage and state explicitly (e.g., `BL_EdCamp_01_raw.png`, `BL_EdCamp_01_work.psd`, `BL_EdCamp_01_master-neutral_aRGB16.tif`, `BL_EdCamp_01_master-graded_aRGB16.tif`, `BL_EdCamp_01_web-banner_sRGB8.jpg`, `BL_EdCamp_01_print_<VendorProfile>.tif`).

---

### 5. Channel export rules

#### Web storefront banners & Instagram / LinkedIn social
- Derive one-way from `02_archive_masters/graded/`.
- **Crop/resize** to each placement's exact target aspect ratio and dimensions with focal-point framing (never stretch).
- **Convert to Profile** (never Assign) → **`sRGB IEC61966-2.1`**, **ICC v2** (most reliable across browsers, OS color engines, and social transcoders).
- **Intent & bit depth:** **Relative Colorimetric** + **Black Point Compensation (BPC)** + **8-bit dithering**. Switch *only an affected frame* to **Perceptual** if saturated out-of-gamut gradients visibly clip into flat blobs.
- **Embed the ICC profile in every file.** Do not run blanket strip-all optimization flags (such as stripping all metadata blindly) that discard the embedded ICC profile; untagged social/web uploads shift unpredictably across browsers and app transcoders.
- **Format:** High-quality JPEG or WebP for photographic storefront banners (no arbitrary file-size cap invented here—set budgets in your web pipeline); high-quality sRGB JPEG for Instagram/LinkedIn so platform re-compression starts clean (never indexed PNG-8).

#### Offset-printed lookbook (external print shop)
- **Do not pre-convert blindly to generic CMYK** (e.g., default SWOP/FOGRA/US Web Coated) before contacting the printer. Hold images in `16-bit Adobe RGB (1998)`.
- **Confirm four specs with the print shop before final export:**
  1. Exact **press and paper-stock CMYK ICC profile** (coated vs. uncoated sheetfed significantly alters dot gain, shadow floor, and saturation).
  2. **Total Ink Coverage (TAC)** ceiling.
  3. **Rich-black** specification/limits.
  4. Preferred handoff standard: **early-binding CMYK** or **late-binding PDF/X-4**.
- **Mandatory soft-proof gate:** Load the vendor's exact CMYK ICC profile with **gamut warning** enabled. Check that neutralized shadows/greys stay neutral (no muddy tint shift or excess TAC in warm darks) and smoothly pull back any out-of-gamut teal/orange clipping by hand before export.
- **Select the matching press handoff:**
  - **Early-binding CMYK:** Explicitly convert to the vendor's CMYK ICC profile (`Relative Colorimetric + BPC`, or vendor-specified intent), verify TAC/rich black, flatten, and deliver **300 DPI CMYK TIFF** or **PDF/X-1a** with the vendor profile embedded.
  - **Late-binding PDF/X-4:** Keep tagged **`Adobe RGB (1998)`** assets inside **PDF/X-4** paired with the vendor's CMYK **Output Intent** profile so the print shop's RIP handles final separation.
- **Resolution & aspect-ratio gap flag:** Before locking the lookbook layout, compare every master's pixel dimensions against **`(final trim + bleed in inches) × 300 ppi`** and verify aspect ratios match placed frames. Any shortfall must be upscaled upstream *before* grading or reframed explicitly—never silently stretched or upscaled after look/grain.

---

### 6. Preflight verification checks

Run these checks before handing off files to web/social or the print shop:

- [ ] **Archive masters (`02_archive_masters/`):** Flattened **16-bit**, uncompressed or lossless-ZIP TIFF, embedded **`Adobe RGB (1998)`** ICC, full uncropped dimensions; both `neutral/` and `graded/` sets contain all 16 frames.
- [ ] **Series consistency:** All 16 normalized frames pass a neutral-grey contact-sheet check with no residual split-tone teal shadow / amber highlight swings.
- [ ] **Web & social (`03_exports/web_social/`):** **8-bit**, embedded **`sRGB IEC61966-2.1` ICC v2** (zero untagged files, zero Adobe RGB leftovers), no visible banding in smooth gradients.
- [ ] **Print lookbook (`03_exports/print_lookbook/`):** Exact vendor CMYK ICC confirmed; zero generic-CMYK pre-conversions; every placed image hits **≥ 300 DPI** effective resolution at final trim size without stretching.

Optional CLI verification commands (requires `exiftool` / ImageMagick):

```bash
# Audit ICC profile, bit depth, dimensions, compression, and DPI metadata
exiftool -FileName -ICC_Profile:ProfileDescription -ICC_Profile:ProfileVersion \
  -BitsPerSample -ColorType -PhotometricInterpretation -Compression \
  -ImageWidth -ImageHeight -XResolution -YResolution -ResolutionUnit \
  02_archive_masters/graded/ 03_exports/web_social/

# Quick one-line summary per file with ImageMagick
magick identify -format "%f | %m | %z-bit | %[colorspace] | %wx%h | %xx%y %U | profiles:%[profiles]\n" \
  02_archive_masters/graded/* 03_exports/web_social/*
```

**Immediate next step to unblock print exports:** Send the print shop a request for their **press/paper CMYK ICC profile, TAC limit, rich-black spec, and PDF/X-1a vs. PDF/X-4 preference**, and share the raw PNG pixel dimensions alongside the lookbook trim/bleed size so any resolution or aspect-ratio gaps are flagged before grading begins.
