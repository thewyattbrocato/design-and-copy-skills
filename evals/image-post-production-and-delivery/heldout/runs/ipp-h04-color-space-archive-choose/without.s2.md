Here is the standardized color, bit-depth, cast-normalization, and master/derivative spec for Briar & Loom’s 16-image editorial campaign.

---

### 1. Standard at a Glance

| Tier | Role | Color Space | Bit Depth | ICC Profile | Format & Compression | Geometry & Sharpening |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`00_raw/`** | Immutable generator source | **Untagged** (treat as `sRGB IEC61966-2.1` on open) | 8-bit/ch | None (do not alter file; document in manifest) | Original PNG, byte-for-byte intact | Native size, uncropped, untouched |
| **`01_masters_work/`** | Non-destructive editable master | **`Adobe RGB (1998)`** | 16-bit/ch | Embed **ICC v2** | Layered PSD/PSB (or layered TIFF), lossless | Native size, uncropped, **no** output sharpening |
| **`02_masters_graded/`** | Long-term flattened archive plate | **`Adobe RGB (1998)`** | 16-bit/ch | Embed **ICC v2** | Flattened TIFF, uncompressed or lossless ZIP/LZW | Native size, uncropped, **no** output sharpening |
| **`03_derivatives/web/`** | Storefront banners | **`sRGB IEC61966-2.1`** (converted) | 8-bit/ch (dithered) | Embed **ICC v2** | WebP / AVIF (JPEG fallback; PNG only for graphic overlays/transparency) | Target px (incl. 2× DPR), cropped, screen-sharpened |
| **`03_derivatives/social/`** | Instagram & LinkedIn | **`sRGB IEC61966-2.1`** (converted) | 8-bit/ch (dithered) | Embed **ICC v2** | High-quality JPEG (q85–92 / 4:4:4 preferred; PNG only if text-heavy) | Platform aspect/px, cropped, screen-sharpened |
| **`03_derivatives/print/`** | Offset lookbook (shop-confirmed) | **Shop-confirmed CMYK** *or* `Adobe RGB (1998)` if shop separates | 8-bit CMYK *or* 16-bit RGB TIFF | Embed **ICC v2** / Output Intent | **PDF/X-4:2010** (layout) or TIFF (uncompressed / ZIP) | 300 PPI at placed size + bleed, print-sharpened |

---

### 2. Color-Space Rules

#### Ingestion (Untagged PNGs): **Assign, never convert**
- Assume the raw generator outputs encode **`sRGB IEC61966-2.1`** values unless proven otherwise.
- In your editor, **Assign Profile → `sRGB IEC61966-2.1`** (preserves raw RGB triplets and attaches meaning). **Do not** *Convert to Profile* before assigning, or colors will shift/wash out.
- **Sanity check:** Open 1–2 hero images on a calibrated display after assigning sRGB. If saturation still looks aggressively neon beyond the known teal-and-orange cast, briefly test assigning `Display P3` before locking the ingestion rule for the batch.

#### Working & Archive Master: **`Adobe RGB (1998)` (16-bit, ICC v2)**
- **Why Adobe RGB (1998):** All 8-bit sRGB pixel data fits cleanly inside it, and it adds modest, practical headroom—especially in cyans/greens/blues—for offset print prep and future re-grades without wasting precision. Every modern editorial tool, DAM, and commercial RIP recognizes it reliably.
- **Why *not* ProPhoto RGB:** Your sources are 8-bit sRGB. ProPhoto includes imaginary primaries that cannot recover absent color data, wastes tonal precision outside the visible/source gamut, and increases the risk of vendors misinterpreting files or editors pushing colors far outside what screens/presses can hold.
- **Why *not* CMYK for the archive:** CMYK is device-dependent (tied to one press and paper stock) and permanently clips RGB gamut. Never archive a CMYK conversion as the master.
- **Why ICC v2:** Broadest compatibility across legacy browsers, CMS pipelines, social apps, and print-shop RIPs.
- *(Only exception: use 16-bit `sRGB` as the working/master space only if your internal team cannot guarantee ICC-managed apps during editing and review.)*

#### Web & Social: **`sRGB IEC61966-2.1` (converted + embedded)**
- **Convert** (never assign) from the 16-bit master using **Relative Colorimetric + Black Point Compensation (BPC)** by default. Switch an individual image to **Perceptual** only if soft-proofing shows clipping or flattened transitions in saturated areas.
- **Always embed the sRGB ICC profile.** Instagram, LinkedIn, and wide-gamut displays mishandle untagged files (oversaturation or tint shifts), and social platforms re-encode uploads aggressively—converting to sRGB beforehand prevents unexpected color jumps.
- **Watch for the optimizer trap:** Many image optimizers and CDNs run metadata-stripping flags that accidentally delete the ICC chunk (`iCCP` / `APP2`). Strip EXIF/GPS/paths, **preserve the ICC profile**, and verify one test asset after it passes through the storefront CMS/CDN.
- Disable HDR/gain-map exports on social uploads; keep these strictly SDR.

#### Offset Lookbook (External Print Shop): **Never guess CMYK**
Before generating final print files, get written answers from the print shop on:
1. **Exact press ICC profile / Output Intent** for your *specific paper stock* (e.g., `GRACoL 2013`, `FOGRA39`/`ISO Coated v2`, `FOGRA51`/`PSO Coated v3` for coated; `FOGRA52`/`PSO Uncoated v3` or uncoated GRACoL/SWOP for uncoated—uncoated paper dramatically shifts dot gain, contrast, and black depth).
2. **Total Ink Coverage (TAC / TIL) limit** (commonly ~300–320% coated, ~260–300% uncoated).
3. **Preferred handoff workflow:**
   - **Preferred:** **Late-binding PDF/X-4:2010** referencing the agreed CMYK Output Intent (or **flattened 16-bit `Adobe RGB (1998)` TIFFs** so the print shop performs press-calibrated separation themselves).
   - **Only if required by shop:** Pre-separated **8-bit CMYK TIFFs** converted *once* directly into their exact ICC profile (no CMYK-to-CMYK re-conversions).
4. **Soft-proof & contract-proof gates:**
   - Soft-proof in-app using the shop’s ICC with **Simulate Paper Color** + **Simulate Black Ink** enabled. Compare **Relative Colorimetric + BPC** vs **Perceptual** side by side (Relative Colorimetric + BPC usually holds neutrals and editorial subtlety best).
   - Watch **teal shadows and warm highlights** in gamut warning—oversaturated cyans/teals flatten or muddy in offset, and heavy dark teal shadows can spike TAC. If needed, put a **print-only adjustment layer** (gentle saturation trim / slight 3/4-tone shadow lift for uncoated dot gain) on a separate print branch—never bake it into the Archive Master.
   - Sign off on a **hard-copy contract proof** (ISO 12647-7 style proof on matching stock class) inspected under neutral D50/balanced daylight—never approve press color from a screen alone or under warm office lighting.

---

### 3. Bit-Depth Rules

- **Accept the 8-bit ceiling honestly:** The raw PNGs only contain 256 levels per channel. Promoting to 16-bit **cannot** recover clipped highlights, crushed shadows, lost detail, or missing gamut.
- **Why promote to 16-bit for working & archive masters anyway:** Multi-step grading (split-cast neutralization, curves, HSL shifts, print proofing) performed in 8-bit compounds rounding errors, causing histogram combing and visible banding in smooth backdrops, shadows, and skin tones. Promoting to **16-bit/channel integer** right after assigning `sRGB` gives the adjustment math headroom so edits do not add *new* quantization artifacts.
- **Skip 32-bit float** for master storage: Unnecessary for SDR 8-bit-born stills and bloats archive size/compatibility. (16-bit integer TIFF/PSD is the sweet spot.)
- **Check for pre-existing banding first:** Inspect gradients at 100% zoom *before* grading. If raw generator PNGs already show stepping, apply subtle debanding or very light monochrome luminance grain on a dedicated editable layer in 16-bit *before* print separation or 8-bit export.
- **Stepping down to 8-bit:** Always convert from 16-bit → 8-bit with **dithering enabled** as the final export step for web, social, and 8-bit CMYK output.

---

### 4. Cast-Normalization Rules (Fixing Warm Teal & Orange)

Because the 16 images are **already approved**, treat this as *calibration and restraint*, not a wholesale restyle.

#### Structural rule: Separate normalization from creative look
Inside every `01_masters_work/` file, split adjustments into two distinct non-destructive layer groups:
1. **`01_NORMALIZE`** — Removes generator bias (garishness, cyan/teal shadows, orange midtones/highlights) and aligns all 16 images to a clean, neutral editorial baseline.
2. **`02_LOOK`** — Applies Briar & Loom’s intentional campaign tone/contrast/warmth uniformly on top.

This keeps future re-grades clean: you can update the campaign look years later without redoing cast correction.

#### Viewing setup (before touching a slider)
- Grade on a calibrated display (`D65`, ~100–120 cd/m², gamma 2.2) with **Night Shift, True Tone, and auto-brightness OFF**, neutral gray UI surround, and dim/consistent room light.

#### Order of operations (per image, in 16-bit `01_NORMALIZE`)
1. **Align exposure & tonal endpoints first.** Set consistent black/white floor and midtone brightness without clipping to 0 or 255. Check RGB histograms/scopes for pre-existing **red-channel clipping** in warm skin/wood/fabrics (clipped red shifts peach/yellow when pulled down).
2. **Fix the cast by tonal zone — do *not* use a single global White Balance slider.**
   - *Why:* Warming global WB cleans teal shadows but makes orange highlights worse; cooling it cleans highlights but pushes shadows toward neon cyan.
   - Use **3-way Color Balance / Lift-Gamma-Gain / per-channel Curves / Selective Color**:
     - **Shadows (0–15%):** First **reduce excess saturation** in deep shadows (clean charcoal/neutral blacks look more editorial than shadows pumped with red to cancel teal), then gently neutralize remaining cyan/blue bias.
     - **Midtones & Highlights:** Gently reduce orange/amber drift (modest red trim / slight blue addition) using neutral references in-frame (plaster, stone, white fabric, paper) checked on an RGB parade/color sampler so `R ≈ G ≈ B` on true neutrals.
3. **De-garish selectively with HSL (`Hue vs Sat` / `Hue vs Hue`).**
   - Pull excess saturation out of the **Orange/Yellow** and **Cyan/Aqua** bands specifically (typically 10–30% as needed) instead of dragging global saturation down (which muddies natural greens, reds, and textiles).
   - Nudge overly tangerine oranges toward natural amber/terracotta and electric teals toward slate/charcoal.
   - **Mask & protect hero hues and skin:** Do not neutralize garments, yarns, or brand props that are *supposed* to be teal, rust, or warm tan. Check skin tones against the vectorscope skin-tone line and avoid over-saturation.
4. **Match across the set (never apply one blind LUT to all 16 raw files).**
   - Raw AI outputs vary in cast intensity. Tune `01_NORMALIZE` per image, then place all 16 normalized images on a **single neutral middle-gray (`#808080`) contact sheet** side by side. Verify matching:
     - black floor & shadow neutrality,
     - highlight white/tint temperature,
     - skin hue & saturation ceiling,
     - overall contrast/visual volume (no frame "shouting").
   - Only once all 16 match neutrally should you apply the shared `02_LOOK` treatment uniformly across the series.

#### Approval gate
- Get quick stakeholder sign-off on **2–3 anchor frames** (e.g., brightest daylight, darkest moody, closest skin/fabric shot) showing `raw` vs `normalized + look` **before** rolling the grade across all 16 images. Then approve the full 16-up contact sheet.

---

### 5. Master-vs-Derivative Rules

#### One-way directory & data flow
Never edit a derivative, never overwrite a raw file, and never round-trip a JPEG back into a master.

```text
BriarAndLoom_Editorial2026/
├── 00_raw/                # Read-only original untagged 8-bit PNGs + SHA-256 manifest
├── 01_masters_work/       # 16-bit Adobe RGB PSD/PSB (or layered TIFF), live grade layers
├── 02_masters_graded/     # 16-bit Adobe RGB flattened TIFF (ZIP/LZW), archive golden plate
├── 03_derivatives/
│   ├── web/               # 8-bit sRGB (embedded ICC v2), WebP/AVIF + JPG fallback
│   ├── social/            # 8-bit sRGB (embedded ICC v2), IG/LI crops & JPGs
│   └── print/             # Shop-confirmed print files (RGB TIFF or CMYK/PDF/X-4) + print curves
└── 04_admin/              # color-spec.md, print-shop ICC & email, LUT/XMP, approval PDF, checksums
```

*(Store `00_raw/`, `01_masters_work/`, `02_masters_graded/`, and `04_admin/` under a 3-2-1 backup: working copy + secondary drive + off-site/cloud archive with verified SHA-256 checksums.)*

#### What must *never* be baked into Masters (`01` or `02`)
- Aspect-ratio crops (banners, 4:5 IG, 1.91:1 LinkedIn, bleed trims)
- Downscaling or speculative upscaling
- Output sharpening (screen, coated offset, and uncoated offset each need different radii/amounts)
- CMYK conversion, TAC limits, or paper dot-gain compensation
- Lossy compression (JPEG/WebP/AVIF)
- Hard-baked third-party plugin effects without a flattened plate in `02_masters_graded/`

*(If a social or print crop requires reframing layers or adjusting masks, branch the crop in `03_derivatives/` directly from `01_masters_work/`, keeping the uncropped master untouched. Always keep the **original** filenames logged in a mapping CSV inside `04_admin/` if you rename working copies.)*

#### Naming & version rule
`<brand>_<campaign>_<id>_<tier>_<variant>_<space>_<bit>_v<NN>.<ext>`

- Working master: `BL_ed26_01_work_full_aRGB_16b_v01.psd`
- Archive master: `BL_ed26_01_master_full_aRGB_16b_v01.tif`
- Web banner: `BL_ed26_01_web_hero-2400x1200_sRGB_8b_v01.webp`
- IG post: `BL_ed26_01_soc_ig-4x5-1080x1350_sRGB_8b_v01.jpg`
- LinkedIn post: `BL_ed26_01_soc_li-1200x1200_sRGB_8b_v01.jpg`
- Print handoff (RGB): `BL_ed26_01_print_fullbleed-300ppi_aRGB_16b_v01.tif`
- Print handoff (CMYK, example only): `BL_ed26_01_print_spread_<ShopProfile>_CMYK_8b_v01.tif`

Every derivative version (`v01`, `v02`—never `_final2`) must match its source master version.

---

### 6. Pre-Flight Checklist Before Shipping

- **Print resolution check (do this *first*):** Verify native pixel dimensions against the largest lookbook placement at **300 PPI + bleed** (e.g., an 8.5"×11" page + 0.125" bleed needs **2625 × 3375 px**; a full 17"×11" spread needs **5175 × 3375 px**). Flag any undersized generated images *before* grading and layout lock so upscaling is planned intentionally rather than discovered at pre-press.
- **Profile & bit-depth audit:** Confirm every file outside `00_raw/` carries an embedded ICC v2 profile and exact target bit depth.
- **Screen cross-check:** Spot-check web/social exports after CDN/CMS upload on a wide-gamut phone and a non-Apple desktop browser for sRGB consistency, no tint drift, and no banding in gradients.
- **Print gate:** Confirm shop ICC/paper/TAC/PDF/X-4 spec in writing, review soft-proofs (Relative Colorimetric + BPC vs Perceptual), and approve a hard-copy contract proof under neutral light before press release.
- **Archive lock:** Store raw PNGs, layered masters, flattened 16-bit TIFFs, `color-spec.md`, print ICC, and SHA-256 manifest together; verify checksums after backup write.
