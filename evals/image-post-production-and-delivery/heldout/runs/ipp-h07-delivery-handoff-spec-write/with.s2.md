# Harborline Coffee — Seasonal Campaign Export & Handoff Specification

> **Assumptions:** Shared print+web master space is **16-bit Adobe RGB (1998)**; web/UI delivery is **8-bit sRGB** (IEC61966-2.1, ICC v2). Bleed, trim, and press CMYK specs remain pending from the external offset printer; no extra deliverables or caps are added beyond the brief.

---

## 1. Master Archival

All channel exports derive **one-way** from the archive masters. Never overwrite a master with a resized or lossy export, and never derive print files from web exports.

| Asset | Dimensions / Aspect | Bit Depth & Format | Color Profile | Notes |
| --- | --- | --- | --- | --- |
| **Approved finished composites** | `4000 × 3000 px` (`4:3` landscape, 12.0 MP) | 16-bit uncompressed or lossless-ZIP **TIFF** | Embedded `Adobe RGB (1998)` | Promote any 8-bit source to 16-bit before color transforms. Keep separate from layered working files (if retained). |
| **Alpha cutouts** (archived separately) | Native cutout canvas (unscaled) | Lossless **32-bit RGBA PNG** (color type 6) or 16-bit lossless PNG/TIFF with alpha | Embedded `Adobe RGB (1998)` (or `sRGB` if already finalized for UI) | **Straight (unassociated) alpha**; never JPEG, never PNG-8, never baked checkerboard pixels. |

---

## 2. Delivery Targets Overview

| Target | Dimensions (Aspect) | Format | Color Profile | Key Constraint / Status |
| --- | --- | --- | --- | --- |
| **Web Hero** | `1600 × 900 px` (`16:9`) | **WebP or AVIF** (primary) + **JPEG** (fallback) | 8-bit **sRGB** (ICC v2, embedded) | **< 220 KB** per file; crop `4:3 → 16:9` (no stretching) |
| **Product Cutout** | `1200 × 1200 px` (`1:1`) | **32-bit lossless RGBA PNG** (color type 6) or **lossless WebP-alpha** | 8-bit/ch **sRGB** (ICC v2, embedded) | Transparent background; clean on both dark & light UI |
| **Print Poster** | `18 × 24 in` @ `300 DPI` (`5400 × 7200 px`, `3:4` portrait) | Hold as **16-bit TIFF** until press profile arrives → **PDF/X-1a** or CMYK **TIFF** (early-binding) / **PDF/X-4** (late-binding) | Hold **`Adobe RGB (1998)`**; **CMYK pending vendor ICC** | **BLOCKED:** orientation/aspect mismatch + `2.4×` pixel deficit + missing CMYK ICC |

---

## 3. Target Specifications

### A. Web Hero (`1600 × 900 px`, `16:9`)
- **Geometry:** From `4000 × 3000 px`, crop to `16:9` (`4000 × 2250 px`, trimming `750 px` / `25%` vertically around the focal point; adjust crop vertically per composition—never stretch), then downsample `2.5×` to **`1600 × 900 px`**.
- **Color conversion:** Explicitly **Convert to Profile** (never Assign) from 16-bit Adobe RGB to **8-bit sRGB (ICC v2)** using **Relative Colorimetric + Black Point Compensation (BPC)** with **dithering** enabled (switch to *Perceptual* only if saturated gradients visibly clip). Embed the ICC profile.
- **Format & payload:** Export one modern primary (**WebP** or **AVIF**) and one **JPEG** fallback, each calibrated below **`220 KB`** without visible blocking, gradient banding, or edge ringing (apply light output sharpening tuned to `1600 px` width). Serve via `<picture>` (`<source>` primary + `<img>` JPEG fallback).

### B. Product Cutout (`1200 × 1200 px`, `1:1` transparent)
- **Source & framing:** Derive from the separately archived alpha cutout onto a **`1200 × 1200 px`** square canvas with consistent uniform padding (no stretching). When downscaling, resize in **premultiplied linear light** and convert back to **straight alpha** on export. If any cutout's native bounding box is smaller than `1200 px`, flag before scaling up.
- **Format:** True **32-bit lossless RGBA PNG** (color type 6, 8 bits/channel) or **lossless WebP-alpha**. **Prohibited:** PNG-8 / `pngquant` palette quantization, JPEG, baked gray/white checkerboards, and legacy `bKGD` chunks.
- **Color conversion:** Convert explicitly to **8-bit/ch sRGB (ICC v2)**, Relative Colorimetric + BPC, dithered, embedded.
- **Edge & dual-surface alpha engineering:**
  - Un-matte/decontaminate semi-transparent edges in linear RGB (`C_fg = (C_obs − (1 − α)·C_bg) / α`), protecting legitimate bright/white product details (do not blindly choke the mask).
  - Apply **RGB edge-bleed dilation** outward into neighboring `alpha = 0` pixels so bilinear downscaling in browsers/CDNs does not revive hidden halos.
  - For any translucent materials (e.g., clear glass/plastic), separate partial-alpha body tint from specular highlights so transparency reads cleanly on both light and dark surfaces.

### C. Print Poster (`18 × 24 in` @ `300 DPI` — Action Required)

> **Resolution & Orientation Gap (Do Not Release As-Is):**
> `18 × 24 in` at `300 DPI` requires **`5400 × 7200 px`** (`3:4` portrait, `38.88 MP`). The approved master is **`4000 × 3000 px`** (`4:3` landscape, `12.0 MP`). Cropping the master to `3:4` leaves **`2250 × 3000 px`** (`6.75 MP`—discarding `43.75%` of the horizontal frame), which is **`125 DPI`** native and requires a **`2.4×` linear upscale** (`5.76×` total pixels) to reach `300 DPI`.

- **Resolution / layout step before print export:**
  1. **Approve framing first:** Decide whether to recompose a vertical layout from the separately archived cutout + extended backdrop rather than heavily cropping the `4:3` composite.
  2. **Avoid silently stretching or running creative diffusion over approved composites:** If upscaling is required, use **non-generative super-resolution** (e.g., Lanczos / SwinIR / Real-ESRGAN / Topaz Standard—no denoising knob) or a masked hybrid pass with **`0.00` diffusion denoise** over exact product packaging, logos, and small text (re-compositing sharp vector logos/type where present). Inspect at 100% zoom for magnified grain or softened seams.
  3. **Confirm DPI with printer:** Confirm whether `300 DPI` (`5400 × 7200 px`) is required for close-viewed print, or if the printer specifies a lower viewing-distance DPI, plus exact **bleed/trim/safety** dimensions.
- **Color management (late-binding CMYK hold):**
  - **Do not convert to generic CMYK early.** Keep print-ready files in **`16-bit Adobe RGB (1998)`** with embedded ICC profile until the offset printer supplies its exact press/paper-stock **CMYK ICC profile**, **total ink coverage (TAC)** limit, and delivery standard.
  - After receiving the vendor profile: **soft-proof** with gamut warning enabled, manually pull out-of-gamut colors back smoothly (checking neutral greys and rich-black limits), then deliver per printer choice:
    - **Early-binding:** flattened `300 DPI` **CMYK TIFF** or **PDF/X-1a** converted explicitly via the vendor CMYK ICC profile (`Relative Colorimetric + BPC`, or vendor-specified intent), profile embedded.
    - **Late-binding:** **PDF/X-4** holding tagged wide-gamut RGB assets paired with the vendor CMYK **Output Intent** profile.

---

## 4. Metadata Hygiene & C2PA Provenance Order

Run in **this exact sequence**—any pixel edit, resize, or re-encode after signing breaks the C2PA cryptographic hash, and blanket strip-all flags destroy ICC profiles and provenance manifests:

1. **Finalize pixels first:** Crop, resize, color-convert, and compress every derivative.
2. **Selectively remove PII (never use blanket `-all=` alone on final signed files):**
   - **Remove:** GPS coordinates, local workstation info (file paths, host/user/software PII), camera/device serials, embedded EXIF thumbnails, and PNG prompt text chunks (`tEXt`/`iTXt`/`zTXt`, if any).
   - **Retain:** Embedded `ICC_Profile` and provenance fields (`IPTC`, `XMP-iptcExt:DigitalSourceType` if present).
   - **Example `exiftool` allow-list copy-back** (run *before* final C2PA signing, since `-all=` removes JUMBF boxes; test on a copy first):
     ```bash
     exiftool -all= -tagsFromFile @ -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType <export_file>
     ```
     *(Alternative: targeted deletion such as `-GPS:all= -EXIF:all= -MakerNotes:all= -ThumbnailImage= -PNG:TextualData=` plus any workstation-identifying XMP tags.)*
3. **Sanitize ingredients & sign/update C2PA last:** Using `c2patool` (or equivalent signer), either cleanly re-sign the scrubbed derivative or chain parent ingredients with `c2pa.redacted` assertions so upstream ingredients never leak raw EXIF (`stds.exif`) or workstation paths (`dc:title`).
4. **Print caveat:** Confirm with the offset printer whether its PDF/X preflight preserves or flattens embedded C2PA/XMP metadata before delivery.

---

## 5. Final Pre-Handoff Verification

Check **every exported file** against all four gates before release:

- [ ] **Visual check at 100% zoom:** No compression blocking, banding, haloing, ringing, upscaling artifacts, or magnified composite grain.
- [ ] **Alpha & dual-surface QC (product cutouts):**
  - *Automated:* Confirm PNG color type 6 (or lossless WebP-alpha), true `alpha = 0` background/corners, no `bKGD`, no PNG-8 palette.
  - *4-panel proof at 100%+:* Dark neutral surface (white halos/matte dust), bright saturated surface (dark fringes/haze), solo grayscale alpha view (`1–10%` fog, pinholes, jagged edges), and downscaled UI-size preview (bilinear halo check).
- [ ] **Dimensions, aspect & payload:** Exact pixel sizes (`1600 × 900 px`; `1200 × 1200 px`; print poster held pending `5400 × 7200 px` layout/upscale sign-off), unstretched aspect ratios, and both web hero formats **`< 220 KB`**.
- [ ] **Profile, metadata, C2PA & CDN check:**
  - `exiftool` confirms **no** GPS, local workstation paths/PII, serials, EXIF thumbnails, or PNG text chunks; expected **ICC profile** is embedded (`sRGB` v2 for web/cutout; `Adobe RGB (1998)` / vendor CMYK for print).
  - `c2patool` validates an unbroken **C2PA manifest signature** on every final export (and on **live CDN-served URLs** if edge image optimization runs, as CDNs often strip ICC/JUMBF headers unless configured to pass them through).
- [ ] **Open print-release blockers logged:** Offset printer's CMYK ICC profile, TAC limit, bleed/trim spec, and confirmed `3:4` portrait composition/resolution path.
