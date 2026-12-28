Standardize on **one one-way color pipeline**: keep the untouched 8-bit PNGs as immutable source evidence, build **16-bit `Adobe RGB (1998)`** editorial masters separated into a *neutralized base* and an *approved look*, and export **channel-specific 8-bit derivatives** independently for web/social and offset print.

> **Important limit to set up front:** Converting untagged 8-bit sRGB PNGs to 16-bit `Adobe RGB (1998)` **does not recover** lost dynamic range, highlight detail, or wider-gamut color. It gives subsequent cast-normalization, grading, dithering, and CMYK separation steps 16-bit math headroom so edits don't cause banding or compounding rounding errors. If the generator can re-export higher-bit-depth or wider-gamut originals (or regenerate clipped frames), pull those before finalizing masters.

---

### 1. Standardized Master-vs-Derivative Matrix

| Tier / Destination | Color Space & Embedded ICC | Bit Depth | Format & Compression | Rendering Intent | Sizing, Sharpening & Notes |
| --- | --- | --- | --- | --- | --- |
| **Raw source archive** (`00_source_raw`) | **Untagged** (record *implied* `sRGB IEC61966-2.1` in manifest) | 8-bit/ch | Original PNG (untouched) | N/A | Read-only + SHA-256 checksums. Keep generation metadata (model, version, prompt, seed, approval). Never edit or overwrite. |
| **Editable working master** (`01_master_working`) | **`Adobe RGB (1998)`** (embedded) | **16-bit/ch** | Layered TIFF (uncompressed or lossless ZIP) | `sRGB → Adobe RGB`: **Relative Colorimetric** (mathematically exact; sRGB sits inside Adobe RGB) | Native resolution. Bottom layer = raw assigned-sRGB base. Separate layer groups for **Normalization** vs. **Editorial Look**. No output sharpening, no text overlays, no crops. |
| **Neutral archival master** (`02_master_flat`) | **`Adobe RGB (1998)`** (embedded) | **16-bit/ch** | Flattened TIFF (lossless ZIP/uncompressed) | Relative Colorimetric | Cast-normalized, **un-graded**, un-sharpened. Starting point for future re-grading so later campaigns aren't fighting a baked-in look. |
| **Approved campaign master** (`02_master_flat`) | **`Adobe RGB (1998)`** (embedded) | **16-bit/ch** | Flattened TIFF (lossless ZIP/uncompressed) | Relative Colorimetric | Approved editorial look, un-sharpened, no overlays, full frame. **Single source** for all current web, social, and print exports. |
| **Web storefront banners** (`03_exports/web`) | **`sRGB IEC61966-2.1`** (embedded **ICC v2**) | **8-bit/ch** | Master web export: high-quality JPEG (q85–90, 4:4:4 if sharp edges exist) or lossless PNG to feed CDN; serve **AVIF / WebP** with JPEG fallback | **Relative Colorimetric + BPC** *(Perceptual per frame only if soft-proof shows clipped saturated gradients)* | Crop per breakpoint, export at target 2× DPR widths, **dither** on 16→8-bit drop, apply subtle **screen output sharpening** at final size. Keep headlines/CTAs in HTML/CSS, not rasterized. |
| **Instagram & LinkedIn** (`03_exports/social`) | **`sRGB IEC61966-2.1`** (embedded **ICC v2**) | **8-bit/ch** | JPEG (q85–92); PNG only if baked text/flat graphics dominate | **Relative Colorimetric + BPC** *(Perceptual fallback per frame)* | Pre-crop/resize to target aspect ratios/specs (verify current platform dimensions before batching), **dither** 16→8-bit, mild final-size screen sharpening. Never upload Adobe RGB, Display P3, or CMYK. |
| **Offset lookbook — press shop** (`03_exports/print`) | **Shop-confirmed CMYK ICC** *(or `Adobe RGB (1998)` if shop requests RGB-in-PDF/X-4)* | **8-bit/ch** placed image *(convert *from* 16-bit master)* | Flattened TIFF (uncompressed or LZW, no alpha/spot channels) → laid out into **PDF/X-4** *(PDF/X-1a only if shop mandates it)* | **Soft-proof both**; default **Relative Colorimetric + BPC** for skin/neutrals, **Perceptual** per frame if saturated teals/oranges clip | **300 PPI** at 100% placed size (min ~250 PPI). Apply **print sharpening** tuned for coated vs. uncoated stock *after* sizing. Include bleed/trim/marks per shop spec. |

**Why `Adobe RGB (1998)` (16-bit) over alternatives:**
- Over **sRGB**: Covers nearly all of the offset CMYK cyan-green gamut that sRGB clips, keeping print and archive unified without maintaining separate RGB masters.
- Over **ProPhoto RGB**: Avoids imaginary primaries and overshoot risks during grading; ProPhoto is only worth switching to if Briar & Loom later adopts true 16-bit/raw/HDR source captures or a Lightroom/Camera Raw-only grading pipeline.
- Over **Display P3**: Better print alignment than P3 for an offset lookbook; P3 can be added later as a progressive-enhancement web derivative with an sRGB fallback if needed, never as the master or social upload.
- Over **scene-linear EXR / ACEScg**: Do not pretend display-referred 8-bit PNGs are linear HDR plates—it adds complexity and broken-transform risk with zero dynamic-range gain.
- Over **CMYK**: CMYK is device-dependent (tied to one press, ink set, and paper stock) and must **never** be used as an archive master or converted back to RGB.

---

### 2. Mandatory Ingestion Rule (Untagged 8-bit PNGs)

Follow this exact sequence **before** any visual edits—reversing steps 1 and 2, or assigning a wider profile directly, will worsen the garish teal-and-orange cast:

1. **Confirm provenance first** (default assumption for modern generators is sRGB; verify no frame was actually exported as Display P3).
2. **Assign** `sRGB IEC61966-2.1` *(do **not** Convert)* so existing pixel numbers are interpreted correctly without shifting color.
3. **Switch mode to 16-bit/channel** *before* the profile conversion to prevent quantization error.
4. **Convert to Profile** → `Adobe RGB (1998)` using **Relative Colorimetric** (pixel RGB numbers will change slightly to preserve the exact same visual appearance inside the larger container).
5. **Save immediately** as the base layer of `01_master_working/` with the ICC profile embedded.

---

### 3. Cast-Normalization Rules (Fixing the Warm Teal-and-Orange Cast)

Work on a **hardware-calibrated monitor** (D65 white point, controlled luminance, neutral surround, True Tone / Night Shift / auto-brightness off).

1. **Separate normalization from look** using two distinct, non-destructive layer groups in every working master:
   - **`01_NORMALIZE`**: Technical correction removing the generator's synthetic cast → exports `master-neutral`.
   - **`02_GRADE`**: Intentional, restrained Briar & Loom campaign look → exports `master-graded`. Keep vignettes, halation, and grain here (or in export presets), never in `01_NORMALIZE`.
2. **Fix tonal headroom first**: Check RGB histograms/parade before pulling colors. Generated teal-and-orange casts frequently push orange/amber highlights near `255` and compress cyan shadows. Pull highlights gently off clipping and keep shadow detail open enough for offset ink absorption.
3. **Use split-balance, NOT a single temperature slider**: A teal-and-orange cast is a *complementary split-tone* (orange highlights/midtones + cyan-teal shadows). A global white-balance slider fixes one side while ruining the other. Use **3-way Color Balance / Lift-Gamma-Gain / per-channel RGB Curves** to:
   - **Shadows**: Shift away from cyan/teal (add modest red/yellow/magenta) until neutral darks approach balanced RGB (`R ≈ G ≈ B`).
   - **Highlights & upper midtones**: Reduce excess amber/orange (pull back red/yellow, add subtle blue) until neutral whites and light surfaces read clean (slightly warm only if intentional—never neon peach).
   - **Verify neutrals numerically** with color-sampler eyedroppers on neutral gray, white, and black surfaces (aim for `R ≈ G ≈ B` within ~±2–4 points on an 8-bit readout scale on true neutral references, without forcing daylight scenes sterile).
4. **Tame garishness selectively (no flat global desaturation)**: Global desaturation makes editorial imagery chalky. Use **HSL / Hue-vs-Sat + Hue-vs-Luminance**:
   - Trim saturation **and** peak luminance selectively in **Orange/Amber/Yellow-Orange** and **Cyan/Teal/Aqua** ranges (garishness is usually high chroma *plus* high luminance).
   - Apply at most a light global Vibrance trim afterward if the whole frame still reads synthetic.
5. **Anchor across all 16 frames together**:
   - Normalize **1–2 Hero Reference frames** first (one daylight/neutral, one low-key/warm) and save the adjustment baseline as a preset/`.cube` LUT for starting consistency.
   - Review all **16 before/after frames side by side on a neutral gray contact sheet** to equalize perceived black floor, white cleanliness, saturation ceiling, skin tones, and textile/material fidelity.
6. **Soft-proof during normalization**: Toggle soft-proofing against the print shop's CMYK profile (with gamut warning as a diagnostic guide, not a blunt hammer). Taming synthetic oranges/teals during normalization resolves most severe CMYK gamut clipping naturally.
7. **Know when to regenerate instead of rescue**: If any frame has hard-clipped orange highlights (`255`) or posterized/banded teal shadows baked into the 8-bit PNG, aggressive reversal will expose banding and hue breaks—use subtle 16-bit de-banding/dither, or flag those specific frames for regeneration/re-export rather than torturing broken pixels.

---

### 4. External Print Shop Handoff Gate

**Do not** convert to generic Photoshop `US Web Coated (SWOP) v2` by guesswork. Request a written print spec sheet from the shop *before* building final print exports, confirming:

- **Exact CMYK output ICC profile** (e.g., coated `GRACoL 2013 CRPC6` / `PSO Coated v3 FOGRA51` vs. uncoated `GRACoL Uncoated` / `PSO Uncoated v3 FOGRA52` — coated and uncoated behave very differently).
- **Paper stock & finish**, **Total Area Coverage (TAC/TIC)** limit (handled by the profile), **bleed** (commonly 0.125 in / 3 mm), trim size, and safe area.
- **Preferred color workflow**: **PDF/X-4** with tagged `Adobe RGB (1998)` links (letting the shop's RIP separate) vs. pre-separated **CMYK TIFFs** inside PDF/X-4 (or PDF/X-1a if legacy-required).
- **Rich-black formula** for graphic fills/solids *(keep body copy/fine rules `100% K` only; never rely on converted RGB black for text)*.
- **Upscaling plan**: If any image falls below **300 PPI** at full-bleed spread size, upscale *from the 16-bit normalized master* before print sharpening and CMYK conversion—and inspect closely for synthetic artifacts.
- **Mandatory physical proof**: Require a **calibrated contract proof** (GRACoL/FOGRA-verified inkjet proof on simulated stock) covering at minimum hero spreads plus the hardest skin-tone, neutral textile, and teal/shadow frames. Sign off under **D50 viewing light** before authorizing press run—never approve press color from a backlit display alone.

---

### 5. Pipeline Topology, Folders & File Naming

Enforce a strict **one-way export rule** — never edit a derivative and feed it upstream, never derive social from web-compressed banners, and never derive web from CMYK.

```text
briar-loom_ed26/
├── 00_source_raw/              # Untouched untagged 8-bit PNGs + prompt/seed sidecars + checksums
├── 01_master_working/          # 16-bit layered TIFFs (Adobe RGB, Normalize + Grade groups)
├── 02_master_flat/
│   ├── neutral/                # 16-bit flat TIFFs (cast-normalized, un-graded, for re-grading)
│   └── graded/                 # 16-bit flat TIFFs (approved look; sole export source)
├── 03_exports/
│   ├── web/                    # 8-bit sRGB (ICC v2) breakpoint crops
│   ├── social/                 # 8-bit sRGB (ICC v2) IG/LI crops
│   └── print/                  # Shop-confirmed CMYK TIFFs (or RGB per spec) + PDF/X-4 package
├── 04_color_refs/              # Contact sheets, hero LUTs/presets, shop spec sheet, ICC profile copy
└── MANIFEST.csv                # Filename, SHA-256, space, bit depth, ICC, intent, version, approver
```

**Naming convention** (lowercase ASCII, no spaces, zero `_final_v2_FINAL` labels):
`<brand>_<campaign>_<imgID>_<role>_<size-or-crop>_<space>_<bits>_<ver>.<ext>`

- `bl_ed26_01_raw_full_untagged_8b_v01.png`
- `bl_ed26_01_master-work_full_argb_16b_v02.tif`
- `bl_ed26_01_master-neutral_full_argb_16b_v02.tif`
- `bl_ed26_01_master-graded_full_argb_16b_v02.tif`
- `bl_ed26_01_web-hero_2880w_srgb_8b_v02.jpg`
- `bl_ed26_01_social-ig_1080x1350_srgb_8b_v02.jpg`
- `bl_ed26_01_print-lookbook_300ppi_<shopprofile>_8b_v02.tif` *(replace `<shopprofile>` with the confirmed ICC identifier)*

---

### 6. Pre-Handoff QA & Immediate Next Steps

**Release checklist (all 16 assets):**
- [ ] **ICC profile check:** Every file outside `00_source_raw/` carries the exact expected embedded ICC profile (**v2** `sRGB` for web/social; `Adobe RGB (1998)` for masters; shop-exact profile for print).
- [ ] **Metadata hygiene:** Keep copyright/creator IPTC + generation provenance on archive masters; if stripping private XMP/editing history on web/social exports, **do not strip the embedded ICC profile** (still rely on sRGB so platforms that strip tags fail safely).
- [ ] **Bit-depth & cleanliness check:** Masters = 16-bit; exports = 8-bit; flat/print files have no leftover layers, hidden masks, stray alpha channels, or spot channels.
- [ ] **Visual cross-check:** Inspect web/social exports on both desktop + mobile (confirm no banding in gradients/shadows); inspect lookbook **PDF/X-4** in Acrobat Output Preview (TAC limit, effective PPI ≥ 300, embedded fonts, bleed/trim boxes, `100% K` body text, shadow/neutral CMYK readouts).
- [ ] **Archive durability:** `00_source_raw/`, `01_master_working/`, `02_master_flat/`, `04_color_refs/`, and `MANIFEST.csv` under **3-2-1 backup** with SHA-256 verification.

**Recommended execution order:**
1. Lock and checksum `00_source_raw/` **and** request the external print shop's spec sheet + ICC profile in parallel.
2. Assign sRGB → promote to 16-bit → convert to `Adobe RGB (1998)` across all 16 images; flag any severely clipped frames.
3. Build `01_NORMALIZE` and `02_GRADE` on 1–2 hero frames, approve side-by-side on a neutral gray contact sheet across all 16, and export `neutral` + `graded` 16-bit flat masters.
4. Generate web/social 8-bit sRGB exports independently from `master-graded`.
5. Once the print shop spec arrives, soft-proof `master-graded`, run CMYK separations (or RGB-in-PDF/X-4), pull the contract proof, sign off under D50, and release to press.
