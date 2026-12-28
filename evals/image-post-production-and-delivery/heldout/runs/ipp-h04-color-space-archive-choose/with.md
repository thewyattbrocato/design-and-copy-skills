### Decision Summary

Standardize all 16 Briar & Loom frames on a **16-bit integer `Adobe RGB (1998)`** working and archive standard, built through one-way lineage from two flattened lossless TIFF masters (**clean neutralized pre-look** + **campaign-graded**). Treat the current untagged 8-bit PNGs as **sRGB-encoded inputs** (assumption: typical raw generator output—verify against the generator's output spec before batch processing), promote them to 16-bit **before** any conversion or grading, fix the teal-and-orange split-tone cast using **3-way tonal balancing and targeted HSL attenuation** (not global White Balance), ship **8-bit `sRGB` (ICC v2)** for web/social, and **hold print in wide-gamut RGB** until the external print shop provides its exact press and paper-stock CMYK ICC profile.

---

### 1. Color-Space & Bit-Depth Rules

Execute the ingress sequence in this exact order—never reorder Assign, Promote, and Convert:

1. **Assign Profile: `sRGB IEC61966-2.1`** *(interprets pixels without shifting values).*
   - **Critical trap:** Do **not** assign `Adobe RGB (1998)` directly to untagged sRGB-encoded PNGs. Doing so re-interprets existing pixel numbers into a wider space, artificially inflating saturation and making the garish orange-and-teal cast worse.
2. **Promote Bit Depth: `8-bit → 16-bit` (integer mode).**
   - Do this *before* any profile conversion or cast correction. Promoting from 8-bit to 16-bit does not recover detail or gamut already lost in the raw PNG, but it creates mathematical headroom so curves, 3-way shifts, chroma pull-backs, and profile conversions do not introduce banding or posterization.
3. **Convert to Profile: `Adobe RGB (1998)`** (`Relative Colorimetric` + `Black Point Compensation (BPC)`).
   - **Why `Adobe RGB (1998)`:** Briar & Loom serves *both* offset print and digital channels from one shared master. Adobe RGB covers commercial CMYK's cyan and green regions substantially better than sRGB while avoiding the extreme quantization and empty-gamut waste of ProPhoto RGB (especially important when originating from 8-bit sources).
   - **Why not `Display P3`:** Display P3 is the better choice only for digital-only brands with no offset print output.
4. **If any frame needs upscaling for print:** Complete resolution scaling (and inspect at 100% zoom) *before* cast normalization, creative grading, and locking archival masters. Never silently stretch frames if master pixel dimensions fall short of the lookbook's placed page size at target DPI—flag the gap for resolution rework or layout adjustment.

---

### 2. Cast-Normalization Rules (Fixing the Teal-and-Orange Split Tone)

The problem described—overly warm highlights paired with cool teal shadows and garish saturation—is a **split-tone cast**, not a uniform illuminant shift.

- **Ban global White Balance as the primary fix.** Sliding global Temperature warmer reduces teal shadows only by pushing orange highlights further off; sliding cooler pulls orange highlights back only by making shadows even colder and more cyan.
- **Separate normalization from creative look.** Place all technical cast-fix layers in a dedicated group (`01_Tech_Normalization`) beneath any intentional editorial look layers (`02_Campaign_Look`). This lets the campaign share one disciplined editorial mood while keeping clean ground truth for future re-grading.
- **Normalize by tonal zone using scopes (not eyeballing):**
  Use **RGB Parade** and **Vectorscope** alongside neutral reference samplers in each frame:
  1. **Shadows (`Lift` / 3-way Balance):** Reduce excess blue/green (teal) relative to red until true dark neutrals align evenly on the RGB Parade, holding clean shadow detail without crushing the black floor.
  2. **Highlights (`Gain` / 3-way Balance):** Trim excess red and gently lift blue to pull back the orange cast in bright neutrals/whites without clipping specular texture.
  3. **Midtones (`Gamma`) & per-channel RGB curves:** Adjust the crossover zone independently where cool shadows transition into warm highlights, keeping neutral greys and off-whites neutral while leaving natural warmth intact.
- **Pull back synthetic chroma selectively:**
  - Use targeted **HSL Saturation/Luminance** (primarily narrowing the orange/amber and cyan/teal bands) or gentle **Vibrance**—avoid blunt global desaturation, which flattens fabric richness, natural hues, and editorial skin tones into muddy grey.
  - Run a temporary **black-and-white luminance check** layer while correcting so chroma reductions do not leave uneven contrast across the frame.
- **Enforce 16-frame series parity:**
  - Pick one balanced anchor frame after normalizing it, then review **all 16 images side by side in a contact-sheet grid** on a neutral mid-grey UI surround.
  - Match **exposure, black floor, highlight roll-off, neutral grey balance, and peak chroma ceiling** from Frame 01 through Frame 16 so lookbook spreads and social carousels read as one cohesive editorial shoot. Do not bake per-frame look tweaks until the shared neutral baseline matches.

---

### 3. Master-vs-Derivative Architecture & Lineage

Flow is strictly **one-way downward**. Never overwrite a master with a compressed export, and never re-open a web export or CMYK print file to produce another channel's asset.

```text
Tier 0 — Raw Source (immutable, read-only)
  └─ 16 untagged 8-bit PNGs (original filenames preserved for audit only)
        │  Assign sRGB → Promote 16-bit → Upscale if needed → Convert to Adobe RGB (1998)
        ▼
Tier 1 — Working Layered File (editable source of truth, full uncropped frame)
  └─ 16-bit Adobe RGB (1998) layered PSD or layered TIFF (embedded ICC)
        ├── [Base] Ingress raster layer (full uncropped, working resolution)
        ├── [01_Tech_Normalization] 3-way balance, RGB curves, targeted HSL, frame match
        ├── [02_Campaign_Look] Approved editorial grade (+ unified grain, if used)
        └── [Soft_Proof_Inspection] Toggle-only preview layers (NEVER enabled for RGB exports)
        │
        ├── (01 ON, 02 OFF) ──► Tier 2A: Clean Pre-Look Archive Master (16-bit TIFF)
        └── (01 ON, 02 ON)  ──► Tier 2B: Campaign-Graded Master (16-bit TIFF)
                                    │
                                    ├──► Tier 3A: Web Storefront & IG/LinkedIn (8-bit sRGB ICC v2)
                                    └──► Tier 3B: Offset Lookbook Print (deferred CMYK / PDF/X-4)
```

| Tier | Standard & File Format | Contents & Rules | Purpose |
| :--- | :--- | :--- | :--- |
| **Tier 0: Raw Source** | Original untagged 8-bit PNG | Read-only backup; untouched original files. | Audit baseline / rollback safety. |
| **Tier 1: Working File** | **16-bit `Adobe RGB (1998)`** layered PSD or layered TIFF (ICC embedded) | Non-destructive separation of normalization vs. campaign look; full uncropped frame; no output sharpening baked in. | Active campaign edits & future print soft-proof trims. |
| **Tier 2A: Clean Archive Master** | **16-bit `Adobe RGB (1998)`** flattened TIFF, **lossless ZIP or uncompressed** (ICC embedded) | `01_Tech_Normalization` **ON**, `02_Campaign_Look` **OFF**. Full uncropped frame; no text, logos, grain, or output sharpening. Software-agnostic ground truth. | **Destination 3** (long-term archive for future re-grading without fighting legacy PSDs or baked 2026 looks). |
| **Tier 2B: Graded Master** | **16-bit `Adobe RGB (1998)`** flattened TIFF, **lossless ZIP or uncompressed** (ICC embedded) | `01_Tech_Normalization` **ON**, `02_Campaign_Look` **ON**. Full uncropped frame; no crops, text, or output sharpening baked in. | Single one-way source for all active 2026 channel exports. |

**Suggested naming pattern:**
- `BL_EdCamp_<01-16>_SRC.png` *(Tier 0)*
- `BL_EdCamp_<01-16>_WORK_16b_AdobeRGB.psd` (or `.tif`) *(Tier 1)*
- `BL_EdCamp_<01-16>_MASTER_NEUTRAL_16b_AdobeRGB.tif` *(Tier 2A)*
- `BL_EdCamp_<01-16>_MASTER_GRADED_16b_AdobeRGB.tif` *(Tier 2B)*
- Channel derivatives append destination, crop ratio/placement, profile, and version (e.g., `..._WEB_banner_sRGB_v1.jpg`, `..._SOCIAL_IG_sRGB_v1.jpg`, `..._PRINT_<VendorProfile>_v1.tif`).

---

### 4. Channel Export Rules

| Rule | Destination 1: Web Storefront Banners & IG / LinkedIn | Destination 2: Offset-Printed Lookbook (External Print Shop) |
| :--- | :--- | :--- |
| **Source** | One-way from **Tier 2B** (full uncropped graded master). | One-way from **Tier 2B** (or **Tier 1** for non-destructive soft-proof adjustments). |
| **Color Profile** | **Convert to Profile → `sRGB IEC61966-2.1` (ICC v2)** for maximum browser, OS, and social-app reliability. Never "Assign" sRGB here. | **Hold in `Adobe RGB (1998)` until vendor specs arrive.** Do **not** pre-convert blindly to generic SWOP/FOGRA CMYK. |
| **Bit Depth** | **8-bit per channel**, with **dithering enabled** during the 16→8-bit downsample to prevent gradient banding. | Keep editing/soft-proof tweaks in **16-bit Adobe RGB**; final CMYK separation exports per vendor spec (typically **8-bit CMYK**). |
| **Rendering Intent** | **Relative Colorimetric + Black Point Compensation (BPC)** by default. Switch to **Perceptual** only on individual frames where an out-of-gamut gradient visibly clips into flat blobs. | Soft-proof first against vendor profile with **Gamut Warning** (and paper-white simulation for uncoated stock) enabled; pay close attention to **cyan/teal and saturated orange roll-off**, neutral greys, and rich-black density. Use `Relative Colorimetric + BPC` or vendor-specified intent. |
| **ICC & Metadata Hygiene** | **Always embed the ICC profile.** Ban blanket metadata-stripping flags (e.g., strip-all) that remove ICC profiles—untagged files shift unpredictably across browsers and social transcoders. If scrubbing workstation/prompt PII, strip selectively while preserving ICC (and any required IPTC tags). | Embed the vendor CMYK profile (early-binding) or declare it as the **Output Intent** (late-binding). Verify profile survival in the final delivered TIFF/PDF. |
| **Handoff Format** | Derive per-placement crop and output sharpening last at exact target pixel dimensions (JPEG or WebP/PNG-24 as dictated by the CMS/platform; never re-compress already-exported files). | Match **one** of two vendor-confirmed workflows:<br>• **Early-binding CMYK:** Convert explicitly to vendor CMYK ICC → flattened **CMYK TIFF** (300 DPI at placed size) with ICC embedded, or **PDF/X-1a**.<br>• **Late-binding PDF/X-4:** Keep tagged `Adobe RGB (1998)` images inside **PDF/X-4** with the vendor CMYK ICC set as **Output Intent** so the print shop's RIP performs final separation. |

> **Print-adjustment isolation rule:** If soft-proofing reveals clipped teals, shifted neutrals, or muddy shadows on the chosen lookbook paper, build print trims on a dedicated toggle/copy (**never** overwrite Tier 2A or Tier 2B Adobe RGB masters).

---

### 5. Pre-Handoff Inputs & 16-Image Preflight Gate

**Request from the external print shop before creating any Tier 3B press files:**
1. Exact press + paper-stock **CMYK ICC profile** (coated vs. uncoated sheetfed specs).
2. **Total Ink Coverage (TAC)** limit and preferred rich-black values.
3. Handoff preference: **early-binding** (`CMYK TIFF` / `PDF/X-1a`) vs. **late-binding** (`PDF/X-4` with Output Intent).
4. Exact **trim, bleed, placed dimensions, and target DPI** (to confirm none of the 16 raw PNGs fall short on pixel resolution or force destructive cropping).

**Verify all 16 frames across this gate before release:**
- **Lineage check:** Tier 0 raw PNGs untouched; both Tier 2A (`NEUTRAL`) and Tier 2B (`GRADED`) masters exist as full-frame, uncropped, flattened, lossless 16-bit TIFFs.
- **Tag & depth check:** Inspect exported files (e.g., via Photoshop Info/Profile preview or `exiftool` checking bit depth and `ICC_Profile:ProfileDescription`)—confirm masters report `16`-bit + `Adobe RGB (1998)`, and web/social exports report `8`-bit + `sRGB IEC61966-2.1` (ICC v2) embedded. No untagged files leave the studio.
- **Series & tone check:** All 16 frames pass a side-by-side contact-sheet review for consistent neutral balance, shadow floor, highlight roll-off, and de-garished teal/orange levels.
- **Web vs. master spot-check:** Open a few exported sRGB web files beside the 16-bit Adobe RGB graded masters in a color-managed viewer to confirm neutral greys hold and smooth gradients show no banding or clipping.
