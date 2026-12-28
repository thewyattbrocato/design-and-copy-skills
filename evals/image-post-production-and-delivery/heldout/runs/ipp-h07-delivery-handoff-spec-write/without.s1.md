# Harborline Coffee — Seasonal Campaign Export & Handoff Specification

## 1. At-a-Glance Matrix

| Target | Source | Format | Dimensions | Color Profile | Target Limit / Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Master Archive** | Approved finished composites + alpha cutouts | Preserve original lossless master format(s) | Composites: `4000 × 3000 px` (4:3); cutouts archived separately | Retain existing embedded master profile | Immutable; do not overwrite |
| **Web Hero** | Finished composite | WebP (primary) + JPEG (fallback)* | `1600 × 900 px` (16:9 crop) | Convert to sRGB; embed ICC | **< 220 KB** per file (incl. ICC + C2PA) |
| **Product Cutout** | Alpha cutout | PNG-24 with 8-bit alpha (or lossless WebP + PNG-24 fallback) | `1200 × 1200 px` (1:1 canvas), transparent | Convert to sRGB; embed ICC | Lossless alpha; clean on dark & light UI |
| **Print Poster** | Finished composite | **HOLD** — hold master-profile lossless TIFF until printer confirms CMYK spec & PDF/TIFF preference | `5400 × 7200 px` (`18 × 24 in` @ 300 DPI, 3:4) | **HOLD CMYK conversion** — keep master RGB profile until printer ICC arrives | **Blocked** (see §2.3 & §4) |

\*Use AVIF only if the target web stack and encoder preserve both the embedded ICC profile and C2PA manifest; keep JPEG as universal fallback.

---

## 2. Archival & Delivery Specifications

### 2.1 Master Archival
- **Separation:** Store approved `4000 × 3000 px` finished composites and separate alpha cutouts as distinct, version-locked master assets.
- **Immutability:** Never save derivatives over masters, never chain lossy exports, and generate every deliverable directly from the archived master.
- **Provenance & Profile Integrity:** Keep each master's original embedded color profile and original C2PA Content Credentials intact in the archive. Only strip GPS and local workstation info from handoff copies unless archive policy explicitly requires sanitizing archived masters as well.
- **Unstated Source Specs:** Confirm and record the master file format, bit depth, working color profile, and native pixel dimensions of the separately archived alpha cutouts before batch export.

### 2.2 Web Hero Slot
- **Format:** Modern web format (**WebP**; optional AVIF if pipeline supports it) paired with a **JPEG** fallback.
- **Dimensions & Crop:** `1600 × 900 px` (16:9). Cropping the `4000 × 3000 px` (4:3) master at full width yields `4000 × 2250 px` before downscaling to `1600 × 900 px` (**25% / 750 px vertical height removed**). Review and approve crop framing per image—do not apply blind center crops.
- **Color Profile:** **Convert** (do not assign) to **sRGB** and embed the sRGB ICC profile.
- **Compression & QC:**
  - Final delivered file size must be **under 220 KB** (use `≤ 220,000 bytes` as the conservative ceiling). Account for embedded ICC and C2PA manifest bytes inside that budget.
  - Tune lossy quality per asset to stay under budget while checking gradients for banding, fine edges for ringing/blocking, and color match against the master composite.
  - Verify the encoder retains both ICC and C2PA data (some web encoders strip JUMBF/APP11 segments during transcoding).

### 2.3 Product Cutout Slot
- **Source:** Export from the **separately archived alpha cutouts**, not the flattened composites. Confirm native cutout dimensions meet or exceed `1200 × 1200 px` before scaling.
- **Format:** **PNG-24 (RGBA, 8-bit alpha)**, or **lossless WebP with alpha + PNG-24 fallback** if required by the web stack. Use **straight (unpremultiplied) alpha**.
- **Dimensions & Framing:** `1200 × 1200 px` (1:1) transparent canvas. Scale proportionally with no distortion or clipping; preserve consistent transparent padding. *(If an alpha cutout is 4:3, fitting full-frame yields `1200 × 900 px` centered with `150 px` transparent padding top and bottom.)*
- **Color Profile:** **Convert** to **sRGB** and embed the sRGB ICC profile.
- **Compression & QC (Dark + Light UI Surfaces):**
  - Inspect every cutout edge over **pure light**, **pure dark**, and **neutral mid-gray** backgrounds to catch light/dark matte halos, edge color spill, jagged anti-aliasing, or unintended semi-transparent regions.
  - Remove stray low-alpha dust pixels outside the product boundary.
  - If using lossless optimization, confirm it preserves full alpha precision, the sRGB ICC profile, and C2PA credentials.

### 2.4 Print Poster Slot — **HOLD (Do Not Release Final CMYK)**
- **Target Spec:** `18 × 24 in` at `300 DPI` = **`5400 × 7200 px`** trim dimensions (3:4 portrait).
- **Color Profile — HOLD:** The external offset printer **has not sent its CMYK ICC profile**. Do **not** guess or apply a generic CMYK profile (and never re-convert from one CMYK profile to another). Stage a lossless master-profile file with embedded ICC, then run a **single** conversion from the master once the printer supplies its profile and soft-proof before release.
- **Format:** Export final print file (e.g., print-ready PDF or uncompressed/lossless TIFF) only after the printer confirms its required file standard, CMYK profile, bleed, and crop/trim specifications.
- **Critical Source Gaps Requiring Approval Before Export:**
  1. **Orientation mismatch:** Master is **landscape 4:3 (`4000 × 3000 px`)**; poster target is **portrait 3:4 (`5400 × 7200 px`)**. An upright 3:4 crop retains only `2250 × 3000 px` (**43.75% / 1750 px width removed**). Confirm whether the poster is portrait (requiring re-layout/crop approval) or landscape `24 × 18 in` (`7200 × 5400 px`).
  2. **Resolution shortfall:** Even with a matching aspect ratio (rotated 90° or `24 × 18 in` landscape), native resolution is **`166.7 DPI`** (`3000 × 4000 px`), requiring a **`1.8×` linear upscale** (`3.24×` pixel count) to reach `5400 × 7200 px`. An upright 3:4 crop drops to **`125 DPI`** (`2250 × 3000 px`), requiring a **`2.4×` linear upscale** (`5.76×` pixel count). Do not upscale silently—obtain approval on the upscaling method (or confirm whether a higher-resolution master exists) and inspect fine detail, noise, and sharpening at 100%.

---

## 3. Metadata & Provenance Rule

| Field Category | Action | Details |
| :--- | :--- | :--- |
| **GPS / Location** | **Remove** | Strip all GPS coordinates, altitude, direction, and location tags. |
| **Local Workstation Info** | **Remove** | Strip local file paths, host/machine names, usernames/OS info, local device serials, and local edit-history entries. |
| **Embedded Color Profiles** | **Retain** | Preserve the ICC profile matching each file's actual color space (`sRGB` for web/cutout; master profile while print is on hold; printer CMYK ICC after final conversion). |
| **C2PA Provenance** | **Retain** | Preserve embedded C2PA Content Credentials intact through export. |

> **Warning:** Do **not** run blanket "strip all metadata" passes (e.g., stripping all EXIF/XMP/APP/JUMBF segments), as they remove embedded ICC profiles and strip or invalidate C2PA manifests. Use selective tag removal only. Because cropping, resizing, re-encoding, and color conversion can invalidate or drop an existing C2PA signature, verify every output with a C2PA validator; if modified derivatives require valid assertions, update/re-sign them with the approved provenance workflow before handoff.

---

## 4. Open Items / Blockers Before Final Release

- [ ] **External offset printer:** Deliver target **CMYK ICC profile**, plus confirm required file format, bleed/trim/safe margins, and whether C2PA manifests are preserved through its prepress workflow.
- [ ] **Poster orientation & framing:** Approve portrait `18 × 24 in` crop vs. landscape `24 × 18 in` layout from the `4000 × 3000 px` (4:3) master.
- [ ] **Poster upscaling:** Approve `1.8×` (or `2.4×` if cropped upright) upscaling method, or provide a higher-resolution master.
- [ ] **Cutout & master baseline:** Confirm exact master format/bit depth/working profile and native alpha cutout dimensions (must verify ≥ `1200 × 1200 px`).
- [ ] **Web hero crop:** Approve 16:9 focal framing per asset after removing 25% vertical height.

---

## 5. Final Pre-Handoff Verification

Run on every exported deliverable (not just spot-checks):

- [ ] **Archive separation:** Approved `4000 × 3000 px` composites and separate alpha cutouts are intact, unmodified, and match master checksums/state.
- [ ] **Dimensions & orientation:** Web hero = `1600 × 900 px`; product cutout = `1200 × 1200 px` (proportional, unclipped); print poster = held pending §4 sign-offs (or `5400 × 7200 px` once approved and sized with confirmed bleed).
- [ ] **File size:** Every web hero (modern format **and** JPEG fallback) is strictly `< 220 KB`, measured including embedded ICC and C2PA data.
- [ ] **Format & fallback pairing:** Web hero includes both modern web format and fallback; product cutout has active alpha channel (straight/unpremultiplied).
- [ ] **Surface QC:** Product cutouts inspected on dark, light, and neutral mid-gray backgrounds with no halos, color fringing, or stray semi-transparent pixels; web heroes checked for banding/compression artifacts.
- [ ] **Color profile check:** Correct ICC profile is embedded and matches pixel encoding (`sRGB` for web/cutout; master profile for held print file, or printer-supplied CMYK ICC for final offset release).
- [ ] **Metadata audit:** Automated tag dump confirms **zero** GPS fields and **zero** local workstation paths, usernames, hostnames, or device identifiers.
- [ ] **C2PA validation:** Cryptographic verification confirms C2PA provenance credentials are present and valid (not merely present as orphaned bytes) on each final asset.
- [ ] **Print hold guard:** Confirm no unapproved/generic CMYK poster file is included in the handoff package.
