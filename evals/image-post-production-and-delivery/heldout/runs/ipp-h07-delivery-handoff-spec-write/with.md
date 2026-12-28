# Harborline Coffee — Seasonal Campaign Export & Handoff Spec

> **Assumptions (not supplied in brief):** `16-bit Adobe RGB (1998)` lossless TIFF archival master and `8-bit sRGB` (ICC v2) web delivery are used as technical starting points; confirm source bit depth, source color profile, and native dimensions of the separately archived alpha cutouts at intake.
>
> **Blocker flagged up front:** The `18×24 in @ 300 DPI` print poster (`5400×7200 px`, `3:4` portrait) **exceeds** the `4000×3000 px` (`4:3` landscape) master in resolution and conflicts in orientation. Do not stretch or convert to generic CMYK; see §2.3 and §4 before releasing print files.

---

## 1. Master Archival (Single Source of Truth)

| Asset | Master Format | Dimensions | Color / Alpha | Archival Rule |
| --- | --- | --- | --- | --- |
| **Approved finished composites** | Lossless uncompressed or ZIP-compressed **16-bit TIFF** (plus editable layered working file if retained separately) | `4000×3000 px` (`4:3` landscape, uncropped) | `16-bit Adobe RGB (1998)` with embedded ICC profile | Never overwrite with compressed exports; derive every channel output one-way from this master |
| **Separate alpha cutouts** | True lossless **RGBA PNG (color type 6)** or lossless **16-bit RGBA TIFF/PNG** archive variant | Native approved resolution (confirm at intake) | Straight (unassociated) alpha; embedded master ICC profile | Keep unflattened and separate from composites; ban JPEG and baked checkerboard backgrounds |

*Note:* If pre-grain, pre-grade, or layered source plates exist behind the approved composites, archive them alongside the flattened `4000×3000 px` masters so print upscaling (if required) does not magnify finished grain or bake seams.

---

## 2. Delivery Target Specifications

| Target | Format | Final Dimensions | Color Profile | Compression / Budget | Status |
| --- | --- | --- | --- | --- | --- |
| **Web hero** | **AVIF or WebP** (primary) + **JPEG** (fallback) | `1600×900 px` (`16:9`) | `8-bit sRGB` (IEC61966-2.1, ICC v2), embedded | Lossy; **< 220 KB** per file | Ready to export |
| **Product cutout** | **32-bit lossless RGBA PNG** (color type 6, 8 bpc) or lossless **WebP-alpha** | `1200×1200 px` (`1:1`) | `8-bit sRGB` (IEC61966-2.1, ICC v2), embedded | Lossless (no PNG-8 / `pngquant`) | Ready to export |
| **Print poster** | Interim: **16-bit TIFF** (RGB)<br>Final: vendor-matched **CMYK TIFF / PDF/X-1a** or **PDF/X-4** | `5400×7200 px` (`18×24 in @ 300 DPI`, `3:4`) | Interim: **16-bit `Adobe RGB (1998)`**<br>Final: printer's exact **CMYK ICC** | Lossless / print-press standard | **On hold** (see §2.3) |

### 2.1 Web Hero (`1600×900 px`, `16:9`)
- **Crop & scale:** Crop `4000×3000 px` → `4000×2250 px` (removes `750 px` / `25%` vertically per approved focal framing), then downsample `0.4×` cleanly to `1600×900 px`. Never stretch.
- **Color transform:** Explicitly **Convert to Profile** (not Assign) from `16-bit Adobe RGB (1998)` to `8-bit sRGB` (ICC v2) using **Relative Colorimetric + Black Point Compensation (BPC)** with dithering enabled (switch to *Perceptual* only if saturated out-of-gamut gradients visibly clip).
- **Compression & QC:** Tune quality to stay **under 220 KB** without visible macro-blocking, edge ringing, or gradient banding; apply subtle screen-size output sharpening. Confirm your chosen primary format (`AVIF` or `WebP`) and encoder support C2PA JUMBF embedding before locking the pair with the JPEG fallback.

### 2.2 Product Cutout (`1200×1200 px`, Transparent)
- **Canvas & scaling:** Confirm native cutout dimensions before scaling; fit onto the `1200×1200 px` square canvas without stretching and with consistent padding. Resize in **premultiplied linear light**, converting back to **straight (unassociated) alpha** on export.
- **Color transform:** Convert to `8-bit sRGB` (ICC v2, embedded) via Relative Colorimetric + BPC with dithering.
- **Alpha & edge engineering (dual dark/light UI):**
  - Strictly **true 32-bit RGBA** (color type 6 PNG or lossless WebP-alpha); **ban** PNG-8 / palette quantization (`pngquant`), legacy `bKGD` chunks, JPEG, and baked checkerboards.
  - Perform **linear-light edge decontamination / un-matting** on semi-transparent boundary pixels rather than choking the mask globally (protect legitimate light subject details).
  - Apply **RGB edge-bleed dilation** outward into adjacent `alpha = 0` transparent pixels so browser/CDN bilinear downscaling cannot revive hidden matte halos.
  - If any cutout contains translucent regions, separate partial-alpha body tint from crisp specular highlights so edges read cleanly on both dark and light surfaces.
- **QC views (100%+ zoom):** Inspect on a **dark neutral surface**, a **light/high-contrast saturated surface**, a **solo grayscale alpha view**, and a **downscaled target preview**.

### 2.3 Print Poster (`18×24 in @ 300 DPI` — Offset Printer)
- **Explicit resolution & aspect-ratio gap:**
  - `18×24 in @ 300 DPI` requires **`5400×7200 px`** (`3:4` portrait, `38.88 MP`) vs. the `4000×3000 px` (`4:3` landscape, `12 MP`) master.
  - Cropping `4:3` landscape → `3:4` portrait yields **`2250×3000 px`** (`1750 px` / `43.75%` width lost; **`125 DPI`** native at `18×24 in`; requires a **`2.4×` linear upscale** to reach `5400×7200 px`).
  - Even if landscape `24×18 in` were intended instead, native resolution is **`166.7 DPI`** (requires a **`1.8×` linear upscale** to reach `7200×5400 px`).
- **Required resolution path:** Confirm orientation (`18×24` portrait vs. `24×18` landscape), crop approval, and vendor DPI/bleed/trim expectations (none supplied in brief). Prefer rebuilding/upscaling clean base plates *before* compositing and grain. If only flattened composites are available, use **non-generative super-resolution** (no denoising slider) or masked hybrid upscaling with **`0.00` diffusion** across any text, logos, or exact product geometry, plus deterministic vector overlay if small print copy requires crisp edges. Audit at 100% zoom.
- **Late-binding color handoff (no generic CMYK):**
  - Hold files in tagged **16-bit `Adobe RGB (1998)`** until the offset printer supplies its exact press and paper-stock **CMYK ICC profile** (plus TAC limit and preferred delivery standard).
  - After profile receipt, soft-proof with gamut warning, manage clipped hues/neutrals/rich black, then deliver either:
    - **Early-binding:** flattened 300 DPI CMYK TIFF or PDF/X-1a with the printer's CMYK ICC embedded (`Relative Colorimetric + BPC`, or vendor-specified intent), **or**
    - **Late-binding:** PDF/X-4 keeping tagged wide-gamut RGB paired with the printer's CMYK **Output Intent** for RIP separation.

---

## 3. Metadata Hygiene & C2PA Provenance Workflow

Never run blanket strip-all flags (they erase embedded ICC profiles and C2PA/IPTC provenance). Execute in strict order:

1. **Finish all pixel transforms first** (crop, resize/upscale, color conversion, compression). Any pixel modification after signing invalidates the C2PA cryptographic hash.
2. **Strip GPS and local workstation info selectively** while retaining ICC (and IPTC provenance fields if present). Avoid `-all= --ICC_Profile:all` alone, as it still removes IPTC/XMP provenance. Use an explicit allow-list copy-back (or targeted group deletion) *before* final C2PA signing:
   ```sh
   # Option A — allow-list copy-back (adjust if additional approved IPTC/XMP fields must persist)
   exiftool -all= -tagsFromFile @ -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType <file>

   # Option B — targeted deletion (also remove any workstation-identifying XMP tags present)
   exiftool -GPS:all= -EXIF:all= -MakerNotes:all= -ThumbnailImage= -PNG:TextualData= <file>
   ```
3. **Sanitize ingredients and sign/update C2PA last.** Ensure upstream ingredient entries do not carry local workstation filenames/paths or raw EXIF (re-sign cleanly on the scrubbed export or apply `c2pa.redacted` assertions on chained ingredients), then embed and sign the final C2PA manifest (`c2patool` or equivalent trusted signer) on each delivery file.
4. **Print provenance note:** Confirm whether the printer's final TIFF or PDF/X handoff path preserves embedded C2PA/JUMBF manifests intact, or record the provenance check on the delivered asset before RIP processing.

---

## 4. Final Pre-Handoff Verification

Pass every item on the **actual exported files** (and on live CDN URLs if edge transforms run, since CDNs frequently strip ICC/JUMBF headers unless configured to pass through):

- **Visual QC (100% zoom):** No banding, blocking, ringing halos, or upscaling artifacts on any target.
- **Cutout alpha QC:** Automated preflight confirms color type 6 RGBA (or lossless WebP-alpha), genuine `alpha = 0` corner/background pixels, no palette/indexed PNG-8, and no `bKGD` chunk; visual proof passes on dark, light/saturated, solo grayscale alpha, and downscaled views.
- **Dimensions, aspect, & payload:** Exact pixels (`1600×900`, `1200×1200`, approved print dimensions), unstretched aspect ratios, web hero files **< 220 KB**.
- **Color profile, metadata, & C2PA validation:**
  - `exiftool` confirms GPS, device serials, local paths, workstation PII, EXIF thumbnails, and PNG prompt chunks (`tEXt`/`iTXt`/`zTXt`) are **absent**, and the expected **ICC profile** (`sRGB` v2 for web/cutouts; `Adobe RGB (1998)` interim / vendor CMYK final for print) is **embedded**.
  - `c2patool` (or equivalent validator) confirms the **C2PA manifest** parses and validates with an **unbroken signature hash** on each delivered file.
- **Print release gate:** Final offset poster remains **held** until orientation/crop resolution (`4000×3000` vs. `5400×7200`), bleed/trim specs, and the printer's CMYK ICC profile are received, soft-proofed, and approved.
