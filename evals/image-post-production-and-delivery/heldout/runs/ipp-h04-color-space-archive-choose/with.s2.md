Standardize Briar & Loom’s 16-image campaign on **`16-bit Adobe RGB (1998)` lossless TIFF masters** (paired **neutralized pre-look** + **campaign-graded** per frame), fix the teal-and-orange split-tone cast non-destructively across tonal zones before grading, and derive every web, social, and offset-print file **one-way** from the graded master.

> **Working assumption:** Because untagged AI-generated PNGs are typically encoded assuming sRGB primaries, this standard assumes the raw PNGs are sRGB-encoded. Confirm visually on a calibrated monitor at intake (if a generator exported untagged Display P3, assign Display P3 at intake instead of sRGB). Also confirm physical lookbook placement dimensions at 300 DPI and storefront/social crop ratios *before* flattening masters—if any print placement exceeds the raw pixel count or differs in aspect ratio, flag that gap and upscale/reframe prior to grading rather than stretching or upscaling a finished export.

---

### 1. Standardized Rules at a Glance

| Tier (Count for 16 images) | Format & Compression | Bit Depth | Color Space & ICC Profile | Framing / Transform Rule | Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Raw Intake** (16) | Original PNG (read-only) | 8-bit | Untagged (assumed sRGB) | Untouched backup | Immutable intake record |
| **Layered Working File** (16) | PSD or layered TIFF | **16-bit** integer | **Adobe RGB (1998)** (embedded) | Full uncropped frame; upscaled *before* grading | Editable source (`NORM` separate from `LOOK`) |
| **Neutralized Archive Master** (16) | Flattened TIFF (uncompressed or lossless **ZIP**) | **16-bit** integer | **Adobe RGB (1998)** (embedded) | Full uncropped frame; `LOOK` layers **OFF** | Long-term re-grade ground truth |
| **Campaign-Graded Archive Master** (16) | Flattened TIFF (uncompressed or lossless **ZIP**) | **16-bit** integer | **Adobe RGB (1998)** (embedded) | Full uncropped frame; `LOOK` layers **ON** | Single source for all campaign exports |
| **Web Banners & Social** (IG/LI) | Channel export (e.g., JPEG/WebP; PNG only if needed) | **8-bit** (dithered) | **sRGB IEC61966-2.1, ICC v2** (embedded) | **Convert to Profile** (Relative Colorimetric + BPC) | One-way delivery derivative |
| **Offset Lookbook Print** | Hold wide-gamut RGB until printer replies → TIFF/PDF/X-1a or PDF/X-4 | 16-bit hold; per press spec at handoff | Hold **Adobe RGB (1998)** → vendor **CMYK ICC** | Soft-proof with gamut warning; print-only trim layer | Late-binding press handoff |

---

### 2. Color-Space & Bit-Depth Rules

1. **Follow `Assign → Promote → Convert` on intake (critical for untagged PNGs).**
   - **Step A — Assign Profile:** open each untagged 8-bit PNG and **Assign Profile → sRGB (IEC61966-2.1, ICC v2)**. This defines what the existing RGB numbers mean *without* altering pixel values. Never assign `Adobe RGB (1998)` directly to an untagged sRGB PNG—its wider primaries will amplify the already-garish teal-and-orange cast.
   - **Step B — Promote Bit Depth:** convert from **8-bit → 16-bit integer** *before* any profile conversion, curves, or cast correction. Promoting 8-bit drafts does not recover tonal detail already lost in the raw PNG, but it prevents *new* rounding error, shadow/highlight banding, and posterization during transforms and grading.
   - **Step C — Convert to Profile:** run **Convert to Profile → Adobe RGB (1998)** (`Relative Colorimetric` + **Black Point Compensation**). This remaps RGB values mathematically so the image looks identical inside the wider working space.
   - *(If any image requires resolution upscaling for the offset lookbook, perform it before cast correction, grading, or grain—keeping upscaled base pixels separate from look layers.)*

2. **Why `16-bit Adobe RGB (1998)` over alternatives:**
   - **Over `sRGB`:** preserves cyan/green gamut headroom needed by commercial offset CMYK presses.
   - **Over `Display P3`:** Briar & Loom is delivering offset print *and* digital from one master set; `Display P3` is the better choice only for digital-only brands with no print output.
   - **Over `ProPhoto RGB`:** avoids extreme quantization risk and unnecessary invisible out-of-gamut extremes when starting from 8-bit generated PNGs.
   - **Over early `CMYK`:** permanently discards printable/screen color information before the actual press and paper stock are known.

3. **Archive file format rule:**
   - Save flattened masters as **uncompressed or lossless ZIP/Deflate 16-bit TIFF** with the ICC profile embedded (ZIP compresses 16-bit tonal data more cleanly than LZW).
   - Never use lossy JPEG or 8-bit PNG as a master, and never store JPEG-compressed data inside an archival TIFF.

---

### 3. Cast-Normalization Rules (Fixing the Teal-and-Orange Split Tone)

Synthetic teal-and-orange casts are **split-tone errors** (overly cool/cyan-teal shadows paired with overly warm/orange highlights) compounded by oversaturated midtones.

- **Ban global Temperature/Tint as the sole fix:** shifting global white balance neutralizes one tonal zone (e.g., warming shadows) while pushing the opposite zone (highlights) further off balance.
- **Separate technical normalization (`NORM`) from creative styling (`LOOK`) in the 16-bit layered working file:**

```text
[TOP]
├── QC — Reference Checks (HIDDEN before flattening/export)
│   ├── Temporary B&W luminance check
│   └── Neutral grey/white sampler targets (RGB Parade & Vectorscope open)
├── 02_LOOK — Briar & Loom Editorial Grade (toggleable group)
│   └── Approved seasonal contrast, warmth/coolness, texture/grain
├── 01_NORM — Technical Cast Normalization (kept ON for both archive masters)
│   ├── Selective Chroma Attenuation (HSL / Vibrance / Selective Color)
│   ├── 3-Way Color Balance (Shadows / Midtones / Highlights, Preserve Luminosity ON)
│   └── Per-Channel RGB Curves (neutralizing endpoints; optional Luminosity curve for contrast)
└── 00_BASE — Final-resolution 16-bit Adobe RGB raster (locked)
```

- **Execution rules across the 16-frame set:**
  1. **Anchor neutrals independently with scopes:** use **per-channel RGB Curves** and **3-way Color Balance** (Lift/Gamma/Gain or Shadows/Midtones/Highlights) with **RGB Parade** visible. Correct the characteristic split-tone signature—elevated cyan/blue in shadows and elevated red/orange in highlights—so neutral shadows, mid-greys, and specular-free whites align across R, G, and B channels. Keep contrast adjustments in a separate **Luminosity**-blend curve when possible so contrast tweaks don't re-inflate saturation.
  2. **Pull back garish chroma selectively:** use targeted **HSL / Vibrance** adjustments to attenuate oversaturated orange/amber and teal/cyan midtones rather than blanket global desaturation. Verify on the **Vectorscope** that skin tones stay aligned along the skin-tone indicator line and textile/fabric weaves and hero product hues retain natural richness instead of going muddy.
  3. **Batch-match all 16 frames side-by-side:** view all 16 neutralized images together in a contact-sheet grid on a neutral grey canvas at matched scale. Confirm consistent exposure floor, contrast range, and white balance from frame 1 through frame 16 *before* turning on or propagating the `02_LOOK` campaign grade. Treat curve presets as starting points only—not blind batch overrides.

> Normalizing the synthetic cast in 16-bit Adobe RGB *before* export also protects the offset print run, where unneutralized teal/orange spikes clip sharply or trigger ink-limit hue shifts during CMYK separation.

---

### 4. Master-vs-Derivative Lineage & Naming Rules

Data flows strictly **one way**—derivatives are never edited back upstream, re-saved as masters, or used to generate another channel’s export.

```text
00_raw_intake/            Untagged 8-bit PNGs (read-only backup)
        │  Assign sRGB → Promote 16-bit → Convert Adobe RGB (1998) → [upscale if needed]
        ▼
01_working_layered/       16-bit Adobe RGB PSD/TIFF (01_NORM + 02_LOOK separate)
        │
        ├──[01_NORM ON, 02_LOOK OFF]──► 02_masters_neutral/  16-bit Adobe RGB ZIP/uncompressed TIFF
        │                               (Future re-grade archive — untrimmed full frame)
        │
        └──[01_NORM ON, 02_LOOK ON]───► 02_masters_graded/   16-bit Adobe RGB ZIP/uncompressed TIFF
                                        (Campaign source of truth — untrimmed full frame)
                                              │
                ┌─────────────────────────────┴─────────────────────────────┐
                ▼                                                           ▼
03_exports_web_social/                                        03_exports_print_lookbook/
Crop/resize → Convert to 8-bit sRGB ICC v2                    Hold 16-bit Adobe RGB → await vendor CMYK ICC
(Relative Colorimetric + BPC, dithered, embedded ICC)         → Soft-proof (+ print-only trim layer)
                                                              → Early-binding CMYK or Late-binding PDF/X-4
```

- **Naming convention (encodes stage, state, bit depth, and color space):**
  - `BL_<campaign>_<01-16>_master-neutral_16b_adobergb.tif`
  - `BL_<campaign>_<01-16>_master-graded_16b_adobergb.tif`
  - `BL_<campaign>_<01-16>_<channel-crop>_8b_srgb.<ext>`
  - `BL_<campaign>_<01-16>_print-<press-spec>_cmyk.tif` (only after vendor CMYK conversion, if early-binding)
- **Hard prohibitions:**
  - Never overwrite a master TIFF with a cropped, resized, compressed, or CMYK file.
  - Never generate Instagram/LinkedIn posts from storefront banner exports (or vice versa)—every crop derives directly from `_master-graded_16b_adobergb.tif`.
  - Never ship untagged files or run blanket metadata-stripping flags that erase embedded ICC profiles (if stripping workstation/EXIF PII during web export, use selective removal that keeps ICC profiles and any required IPTC/provenance tags intact).
  - Never leave the print archive dependent solely on the layered PSD/TIFF; the flattened **software-agnostic 16-bit TIFFs** are the durable archive.

---

### 5. Channel Conversion Rules

#### A. Web Storefront Banners & Instagram / LinkedIn
- Start from `_master-graded_16b_adobergb.tif`. Crop and resize to final target dimensions in 16-bit, then convert.
- Use **Convert to Profile** (never *Assign Profile*) to **sRGB IEC61966-2.1, ICC v2** (best cross-browser, OS, and social-app transcoder consistency).
- Rendering intent: **Relative Colorimetric** with **Black Point Compensation (BPC)** enabled as default (preserves neutral grey precision and in-gamut color fidelity). Switch an individual frame to **Perceptual** *only* if soft-proofing shows highly saturated out-of-gamut gradients clipping into flat patches.
- Down-convert **16-bit → 8-bit with dithering enabled** to prevent visible banding across smooth editorial backdrops and soft shadow falloffs.
- **Embed the ICC v2 profile** in every exported file.

#### B. Offset-Printed Lookbook (External Print Shop)
- **Do not convert early to generic CMYK.** Hold all 16 images in `16-bit Adobe RGB (1998)` until the print shop returns four concrete specs:
  1. Exact **CMYK ICC profile** matched to the press and paper stock (coated vs. uncoated sheetfed spec).
  2. **Total Ink Coverage (TAC)** limit and preferred rich-black build for deep shadows/solids.
  3. Preferred **handoff standard**: Early-Binding CMYK (`300 DPI CMYK TIFF` or `PDF/X-1a`) vs. Late-Binding (`PDF/X-4`).
  4. Final **trim, bleed, and physical placement dimensions** per spread so effective PPI can be verified against each master.
- **Soft-proof once the profile arrives:** preview `_master-graded_16b_adobergb.tif` against the vendor's CMYK ICC profile with **Gamut Warning** enabled. Watch especially for residual bright oranges, cyan-teals, or dense shadows tripping gamut or TAC limits. Pull clipped hues back smoothly on a **print-only adjustment layer** (never baked into the archive master), keeping neutral greys clean and shadows within rich-black/TAC limits.
- **Choose the matching handoff path:**
  - **Early-Binding CMYK:** explicitly convert to the vendor's CMYK ICC profile (`Relative Colorimetric + BPC`, or vendor-specified intent) and deliver flattened **300 DPI CMYK TIFF** or **PDF/X-1a** with the vendor CMYK profile embedded.
  - **Late-Binding `PDF/X-4`:** place tagged wide-gamut `Adobe RGB (1998)` masters inside `PDF/X-4` paired with the vendor's CMYK **Output Intent** profile so the print shop's RIP performs the final separation.

---

### 6. Pre-Delivery Verification Gate

Before releasing any of the three buckets, verify on the **actual exported files** (not inside the editor canvas):
- **Archive pair complete (32 TIFFs):** 16 `_master-neutral` + 16 `_master-graded`, uncompressed/ZIP lossless TIFF, **16-bit/channel**, full uncropped resolution, embedded **Adobe RGB (1998)** ICC profile.
- **Web/social exports:** **8-bit**, embedded **sRGB IEC61966-2.1 ICC v2** profile, no untagged files, no visible gradient banding at 100% zoom, and neutral tones match side-by-side against the master.
- **Print handoff:** no generic-CMYK conversions; either embedded vendor CMYK profile (`PDF/X-1a` / 300 DPI TIFF) or tagged RGB + vendor CMYK Output Intent (`PDF/X-4`), with every placed image meeting target PPI at final printed dimensions.
- You can inspect actual tags quickly with `exiftool -s -ColorSpace -BitsPerSample -ProfileDescription -ProfileVersion <file>` before upload or press handoff.
