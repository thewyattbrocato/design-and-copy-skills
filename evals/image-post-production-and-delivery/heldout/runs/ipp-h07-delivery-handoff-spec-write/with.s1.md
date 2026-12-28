# Harborline Coffee — Seasonal Campaign Export & Handoff Spec

> **Assumptions (not specified in brief):** Master color space is `16-bit Adobe RGB (1998)` (shared print + web); web/UI exports use `8-bit sRGB` (IEC61966-2.1, ICC v2). Native resolution of the separately archived alpha cutouts and whether pre-grade/un-grained base plates exist are not provided and must be confirmed before final export.

---

## 1. Master Archival

- **Finished composite master:** Archive each approved `4000 × 3000 px` (4:3) composite as a flattened, lossless **16-bit TIFF** (uncompressed or lossless ZIP) with embedded `Adobe RGB (1998)` ICC profile. Never overwrite masters with 8-bit JPEGs or compressed web exports.
- **Alpha cutout master:** Keep the separately archived cutouts untouched in a lossless, full-alpha format (**32-bit RGBA PNG, color type 6**, or lossless **16-bit-per-channel RGBA TIFF/PSD**). Never flatten through JPEG or quantize to PNG-8.
- **Directionality:** Derive every delivery file **one-way** from these masters—never derive print assets from web exports.

---

## 2. Delivery Target Matrix

| Target | Format | Dimensions & Aspect | Color Profile | Compression / Payload | Status |
| --- | --- | --- | --- | --- | --- |
| **Web Hero** | **AVIF** or **WebP** primary + **JPEG** fallback | `1600 × 900 px` (16:9 crop) | `8-bit sRGB` (ICC v2, embedded) | Lossy, **`< 220 KB`** per file | Ready to export |
| **Product Cutout** | **32-bit lossless RGBA PNG** (color type 6) or **lossless WebP-alpha** | `1200 × 1200 px` (1:1 canvas, transparent) | `8-bit sRGB` (ICC v2, embedded) | Lossless alpha; no PNG-8 / `pngquant` | Confirm source cutout `≥ 1200 px` |
| **Print Poster** | **Hold:** lossless **16-bit TIFF**<br>**Final:** vendor-specified CMYK TIFF, PDF/X-1a, or PDF/X-4 | `18 × 24 in` @ `300 DPI` = **`5400 × 7200 px`** (3:4) | **Hold:** `16-bit Adobe RGB (1998)` (embedded)<br>**Final:** printer CMYK ICC | Lossless / press-ready | **Blocked:** aspect/resolution gap + missing CMYK ICC |

---

## 3. Target Specifications & QC Notes

### Web Hero (`1600 × 900 px`)
- **Crop & resize:** Take a `4000 × 2250 px` (16:9) crop from the `4000 × 3000 px` master (removes `750 px` / 25% vertically—verify key focal subject stays framed), then downsample `2.5×` to `1600 × 900 px` with subtle output sharpening for screen.
- **Color conversion:** Explicitly **Convert to Profile** (never Assign) from 16-bit master to `8-bit sRGB` (ICC v2), **Relative Colorimetric + Black Point Compensation (BPC)**, with **dithering** enabled. Use Perceptual only if saturated out-of-gamut gradients clip.
- **Compression & QC:** Export primary (**AVIF** or **WebP**) and **JPEG** fallback, each tuned under **`220 KB`**; inspect at 100% zoom for sky/gradient banding, blocking, or edge ringing.

### Product Cutout (`1200 × 1200 px`, transparent)
- **Source & resize:** Confirm each separately archived alpha cutout meets or exceeds `1200 × 1200 px`. Align onto a `1200 × 1200 px` square canvas with consistent padding. If downscaling, resize in **premultiplied linear light** and convert back to **straight (unassociated) alpha** on export.
- **Format & color:** True **32-bit RGBA PNG (color type 6, 8 bpc)** or **lossless WebP-alpha**; ban indexed PNG-8 (`pngquant`), baked checkerboards, and legacy `bKGD` chunks. Convert to `8-bit sRGB` (ICC v2, Relative Colorimetric + BPC, dithered) with embedded ICC profile.
- **Alpha & edge engineering:**
  - Apply **linear-light color decontamination** along the narrow semi-transparent edge band (do not globally choke the mask; protect legitimate bright/white subject details).
  - Apply **RGB edge-bleed dilation** outward into neighboring `alpha = 0` pixels so bilinear downscaling in browsers/UIs cannot revive pale or dark halos.
  - If any cutout includes translucent areas (e.g., clear packaging), separate partial-alpha body tint from crisp specular highlights so it reads clearly on both light and dark UI surfaces.
- **Dual-surface QC (100%+ zoom):** Proof every cutout across (1) a **dark neutral UI surface**, (2) a **light/bright and high-contrast saturated surface**, (3) a **solo grayscale alpha view** (checking for faint `1%–10%` fog, pinholes, or jagged edges), and (4) a **target downscaled UI preview**.

### Print Poster (`18 × 24 in` @ `300 DPI` — Prepress Gate)
> **Two unresolved blockers — do not silently stretch or convert to generic CMYK:**
> 1. **Aspect ratio & resolution gap:** The master is `4000 × 3000 px` (**4:3 landscape**), while the poster is `18 × 24 in` at `300 DPI` = **`5400 × 7200 px`** (**3:4 portrait**).
>    - A direct 3:4 crop yields **`2250 × 3000 px`** (`125 DPI` at `18 × 24 in`) — **`2.4×` short** of `5400 × 7200 px`.
>    - Even if oriented 4:3 landscape (`24 × 18 in`) or sourced as `3000 × 4000 px` portrait, native resolution is `166.7 DPI` — **`1.8×` short** of `300 DPI`.
> 2. **Missing printer CMYK profile:** Do not convert to a generic CMYK profile before the external offset printer supplies its exact press/paper-stock CMYK ICC profile.

- **Resolution action:** Confirm portrait vs. landscape orientation and deliberate 3:4 crop/recomposition first (never stretch), and verify with the printer whether `300 DPI` is required. If `5400 × 7200 px` is required:
  - Prefer rebuilding from pre-grade, un-grained base plates if archived (upscaling finished composites magnifies grain and softens seams).
  - Use **non-generative super-resolution** (or masked hybrid with **`0.00` diffusion denoise** over logos, packaging, and small text; overlay vector copy where print-sharp micro-text is needed). Never apply creative/high-denoise diffusion upscaling to finished product composites. Inspect at 100% zoom before final output.
- **Staging & handoff:** Hold the export as a flattened lossless **16-bit TIFF** in `Adobe RGB (1998)` (embedded ICC). Request from the printer: press/stock **CMYK ICC profile**, **total ink coverage (TAC)** limit, **bleed/trim** spec, and preferred format. After soft-proofing with gamut warning:
  - **Early-binding CMYK:** Convert explicitly to the printer's CMYK ICC (`Relative Colorimetric + BPC` or vendor-specified intent) → flattened `300 DPI` CMYK TIFF or PDF/X-1a.
  - **Late-binding PDF/X-4:** Embed tagged wide-gamut RGB inside PDF/X-4 paired with the printer's CMYK Output Intent profile.

---

## 4. Metadata Hygiene & C2PA Provenance

Pixel transforms invalidate existing C2PA cryptographic hashes—follow this strict sequence on every derivative:

1. **Finalize pixels first** (crop, resize/upscale, color convert, compress).
2. **Strip GPS and local workstation info selectively — never run blanket strip-all flags** (they wipe embedded ICC profiles and provenance blocks). Delete GPS, camera/device serials, EXIF thumbnails, local paths, workstation/software XMP PII, and any PNG prompt text chunks (`tEXt`/`iTXt`/`zTXt`) using either:
   - Targeted deletion in `exiftool`: `-GPS:all= -EXIF:all= -MakerNotes:all= -ThumbnailImage= -PNG:TextualData=` plus specific workstation XMP tags, **or**
   - Allow-list copy-back (`exiftool -all= -tagsFromFile @ -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType <file>`, retaining only verified non-PII provenance tags if present) **prior to** final C2PA signing.
3. **Update/sign C2PA credentials last** (e.g., `c2patool` or equivalent). Either cleanly re-sign the scrubbed derivative or chain the parent ingredient with `c2pa.redacted` assertions so ingredient fields (`dc:title`, `stds.exif`) do not leak local workstation paths or raw EXIF. For the print poster, sign after final press-ready export and confirm with the printer whether its PDF/X workflow preserves C2PA/JUMBF.

---

## 5. Final Pre-Handoff Verification

- [ ] **Visual QC (100% zoom):** No banding, blocking, haloing, ringing, upscaling seams, or clipped focal subjects across all targets.
- [ ] **Web hero checks:** `1600 × 900 px` (16:9), both modern format (AVIF/WebP) and JPEG fallback verified **`< 220 KB`**, `8-bit sRGB` ICC v2 embedded.
- [ ] **Product cutout checks:** `1200 × 1200 px`, automated gate confirms true **PNG color type 6** (or lossless WebP-alpha), genuine `alpha = 0` background pixels, no PNG-8 / `bKGD`; visual proof passed on dark, light/saturated, solo grayscale alpha, and downscaled preview.
- [ ] **Print poster checks:** Aspect/resolution gap resolved (no stretching), `18 × 24 in` @ `300 DPI` (`5400 × 7200 px`) confirmed (or vendor-accepted DPI documented), soft-proofed against printer's exact CMYK ICC profile, format matches printer spec.
- [ ] **Metadata & C2PA audit (`exiftool` + `c2patool`):** Run on every final output file (and live CDN URLs if edge image transforms are used) confirming:
  - GPS, local paths, workstation info, device serials, EXIF thumbnails, and PNG prompt chunks are **absent**.
  - Expected embedded **ICC profile** is **intact**.
  - **C2PA manifest** parses and validates cleanly with an unbroken signature hash.
