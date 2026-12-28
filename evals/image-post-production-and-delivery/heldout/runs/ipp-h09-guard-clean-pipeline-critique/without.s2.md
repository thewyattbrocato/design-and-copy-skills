**Verdict:** The bones are genuinely solid—better than most studio SOP drafts. Keeping a 16-bit lossless master, inspecting cutouts on both dark and light grounds, waiting for the printer’s real CMYK profile instead of guessing SWOP, preserving ICC while stripping metadata, and signing C2PA *after* stripping are all right calls.

There are, however, **4 real bugs in the sequence and specs** that will cause halos, broken provenance, or print/color regressions once operators run this at scale—plus a handful of underspecified rules people will otherwise improvise.

---

### What’s already solid (keep)
- Inspecting upscales at **100%** and checking cutouts on both **`#111111`** and **`#F8F8F8`**
- Keeping **16-bit lossless TIFF** as the archive source and deriving channel exports from it
- **Waiting for the printer’s CMYK profile** instead of pre-converting to a generic CMYK profile
- **Retaining ICC** during metadata cleanup and running **C2PA signing after cleanup** (doing it in reverse immediately invalidates signatures)

---

### Actually broken (fix before locking)

1. **Sequence order: cropping and cutting out *before* upscaling will bite you**
   - **Crop/aspect locked first:** Locking a tight crop before compositing clips cast/contact shadows, leaves no print bleed, and breaks alternate aspect ratios (1:1, 4:5, 16:9, hero banners). Keep the master **uncropped (or widest safe frame with bleed/shadow margin)** and apply channel crops at export.
   - **Cutout *before* upscale:** Low-res mattes miss fine audio hardware edges (perforated speaker grilles, cables, brushed chamfers, knobs). Upscaling RGB with `denoise 0.15` separately from the alpha mask also shifts edge detail relative to the mask, creating halos or shaved edges—and upscalers often drop alpha or bleed background matte colors into edge pixels. **Upscale the full un-cut image first** (real background context gives cleaner edges), **then extract and refine the cutout at target resolution.**
   - **Cutout export timing:** Exporting the reusable RGBA PNG from step 2 ships a pre-upscale, **un-graded** product that won’t match the graded master. Export the cutout *after* upscale and neutral grade, and *before* contact shadow, light wrap, and grain.

2. **Baked/flattened archive master vs. layered master**
   - Saving only a **flattened** 16-bit TIFF with contact shadow, light wrap, and unified grain baked in prevents re-cropping cleanly, toggling shadows for different layouts, exporting clean updated cutouts, or adjusting grain per output size.
   - Baking **unified grain** before resizing also causes mushiness on thumbnails, ringing during output sharpening, and bloated WebP/JPEG file sizes (noise destroys lossy compression).
   - **Fix:** Archive a **layered 16-bit master** (TIFF with layers or PSB/PSD: subject, alpha mask, neutral grade adjustment layer(s), contact shadow, light wrap, grain kept separate). Export a flattened TIFF only as a secondary handoff if a downstream tool requires it.

3. **Unchecked fidelity risk at `denoise 0.15` on approved product hardware**
   - Low denoise is the right instinct, but `0.15` is **not universally safe** on approved audio hardware: subtle diffusion/generative denoising can warp logos, model typography, dial ticks, crisp milled edges, or trigger moiré on speaker grilles.
   - Inspecting the upscale at 100% *alone* misses small shifts. **Add a 100% source-vs-upscale toggle/overlay check** covering logos, text, knobs, grilles, and straight lines (and restore original typography/UI/badges on a separate layer when exactness matters).
   - **Check bit depth & color space entering the upscaler:** Many AI upscalers silently convert to **8-bit sRGB**, clipping wide-gamut color and banding dark speaker finishes before you ever reach the archive master.

4. **C2PA & metadata-stripping landmines**
   - **Post-signing mutation breaks C2PA:** Any CMS, CDN auto-optimizer (resize/recompress/auto-WebP), email platform, or printer RIP that modifies pixels or strips headers *after* signing invalidates the cryptographic hash. Treat signed exports as immutable binaries and verify **the final delivered/hosted bytes**—not just local export files.
   - **Pre-existing provenance gets wiped:** If source assets already carry C2PA manifests (or upstream camera/AI provenance), running metadata stripping before signing destroys them. Separate **internal archive metadata** (keep edit/ingredient history) from **external export cleanup** (strip only GPS, serials, hostnames/paths, `XMP:History`, Adobe resource blocks, and **embedded EXIF/Photoshop thumbnails**—a common leak of pre-crop/pre-retouch frames).
   - **Bake EXIF Orientation before stripping**, or rotated assets will silently flip sideways.
   - **Verify WebP support in your actual C2PA toolchain:** Tool and viewer support for embedded C2PA in WebP lags behind JPEG/PNG/TIFF in some stacks—test sign + verify end-to-end on every format you commit to before locking the SOP.
   - **Missing C2PA governance details:** Specify **which `digitalSourceType` assertion** applies (honestly reflecting AI upscaling/compositing vs pure capture), **who holds the CA-issued signing cert** (self-signed certs show as untrusted), and **timestamping (TSA)** so signatures stay valid after cert expiry.

---

### Underspecified rules to lock before publishing

- **Name the exact wide-gamut RGB space** (don’t write “wide-gamut RGB”): e.g., **ProPhoto RGB (16-bit only)** for the archive master, or **Adobe RGB (1998)** for print handoff—and explicitly require **embedded ICC profiles on print files too**, not just web exports. (Also watch ProPhoto in 8-bit: it bands badly.)
- **Print handoff guardrails:**
  - Soft-proof early against a reference press profile (e.g., GRACoL 2013 / FOGRA51) so out-of-gamut indicator LEDs, brand accents, or deep blacks don’t surprise you at print time.
  - When converting with the printer’s profile, specify **rendering intent** (typically Relative Colorimetric + Black Point Compensation, or Perceptual), **total ink limit (TAC)**, final format/bit depth/PPI/bleed (e.g., 300 PPI at print size, TIFF or PDF/X-4), and **no double-conversion**. Note that converting RGB→CMYK invalidates an earlier C2PA signature—either re-sign the final CMYK output or document print-RIP exclusion.
- **Cutout technical hygiene:**
  - Specify **straight (unassociated) alpha** (mandatory for PNG; premultiplied alpha causes halos) and **edge color decontamination / defringing**—plus clean RGB values under `alpha=0` pixels so GPU/browser downsampling doesn’t bleed old background colors into edges.
  - Add **pure `#000000`, `#FFFFFF`, and one saturated mid-tone** (or brand background) to the halo check—faint 1–3% alpha haze and missed interior holes (cables, handles, grilles) often hide on `#111111`/`#F8F8F8`.
  - Specify the **cutout’s ICC profile and bit depth** (e.g., 8-bit sRGB RGBA for partner/web handoff), confirm **no contact shadow or light wrap** is baked into reusable cutouts, and note PNG is great for handoff/masters while **WebP (with alpha) + PNG fallback** beats multi-MB raw PNG if shipped straight to web.
- **Web export settings:**
  - Explicitly write ***Convert* to Profile (sRGB)**—never *Assign*—plus **dithering on 16-bit → 8-bit** to stop banding in dark studio backdrops.
  - Restrict **JPEG fallback to opaque composited images** (JPEG has no alpha; cutouts need PNG fallback) and specify **chroma subsampling (4:4:4 or quality gate)** because 4:2:0 visibly blurs/bleeds crisp indicator LEDs and fine red/blue lettering on dark audio gear.
  - Note **resampling + output sharpening** on downsampled exports, and confirm your CDN doesn’t strip ICC or double-convert.

---

### Recommended revised sequence

1. **Archive untouched source** (full metadata & original provenance intact).
2. **Validate working space & bit depth** (stay 16-bit in a named wide-gamut RGB space; verify upscaler doesn’t clamp to 8-bit sRGB).
3. **Fidelity upscale uncropped full frame** (with low denoise tuned per asset, **100% source-vs-upscale diff** on logos, text, grilles, and edges).
4. **Extract & refine cutout at full resolution** (true straight alpha, edge decontamination, clean `alpha=0` RGB, inspect at 100% on `#000000`, `#111111`, `#F8F8F8`, `#FFFFFF`, and one saturated tone).
5. **Neutral color grade** (non-destructive adjustment layer, subject accurate). *-> Export standalone RGBA PNG cutout here (no shadow/light wrap/grain, embedded ICC).*
6. **Composite on widest uncropped safe canvas** (matched contact shadow, subtle light wrap, finishing balance check, non-destructive unified grain kept separable).
7. **Save 16-bit layered archive master** (named wide-gamut ICC embedded, lossless compression; preserve full internal metadata/history). *-> Optional flattened 16-bit delivery master.*
8. **Derive channel exports** (crop/aspect/bleed → downsample + output sharpen + grain check → Convert to sRGB / printer profile with BPC & dither → JPEG/WebP/PNG/TIFF/PDF-X rules).
9. **Selective export metadata strip** (bake orientation; strip GPS/serials/workstation/history/thumbnails; retain ICC, required rights/IPTC, and any intentional provenance chain).
10. **C2PA sign & verify final immutable files** (confirm toolchain supports WebP/PNG/JPEG/TIFF, CA cert + TSA + accurate `digitalSourceType`; re-verify live hosted bytes if served through a CDN/CMS).
