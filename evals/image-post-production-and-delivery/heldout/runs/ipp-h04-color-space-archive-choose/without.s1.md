Below is the recommended production standard for Briar & Loom’s 16-image editorial campaign.

### 1. Standardized Tier Matrix

| Tier | Color Space | Bit Depth | File Format | Profile / Intent | State (Crop, Sharp, Text) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **0. Raw Source Archive** *(immutable)* | Untagged as delivered *(verify source space; usually sRGB)* | 8-bit *(original)* | Original `.png` | None added *(record assumed/verified space in manifest)* | Untouched; read-only + SHA-256 checksum |
| **1a. Editable Working Master** | **ProPhoto RGB (ROMM RGB)** | **16-bit/channel** | Layered `.psd`/`.psb` or layered `.tif` *(ZIP lossless)* | Embedded **ICC v2** | Full uncropped canvas, no output sharpening, no text/logos |
| **1b. Clean Archival Master** *(pre-look)* | **ProPhoto RGB (ROMM RGB)** | **16-bit/channel** | Flattened `.tif` *(ZIP lossless)* | Embedded **ICC v2** | Normalized + retouched, **no** campaign look, uncropped, unsharpened |
| **1c. Graded Archival Master** *(2026 look)* | **ProPhoto RGB (ROMM RGB)** | **16-bit/channel** | Flattened `.tif` *(ZIP lossless)* | Embedded **ICC v2** | Normalized + 2026 look baked, uncropped, unsharpened |
| **2a. Web Storefront Banners** | **sRGB IEC61966-2.1** | 8-bit/channel | Lossless `.png` or q92–95 `.jpg` *to CDN*, serving **AVIF/WebP + JPEG fallback** | Embedded **ICC v2**; Relative Colorimetric + BPC | Cropped to slot, screen-sharpened, live HTML text preferred |
| **2b. Instagram / LinkedIn** | **sRGB IEC61966-2.1** | 8-bit/channel | `.jpg` *(q88–92)* | Embedded **ICC v2**; Relative Colorimetric + BPC | Pre-sized to exact platform ratio/px, screen-sharpened |
| **2c. Offset Lookbook** *(default handoff)* | **Adobe RGB (1998)** *(RIP converts)* | 16-bit *(or 8-bit if layout requires)* | `.tif` *(ZIP/LZW)* or **PDF/X-4** with live ICC-tagged RGB | Embedded **ICC v2**; soft-proofed to shop press profile | 300 ppi at placed size + bleed, paper-specific output sharpening |
| **2c-alt. Offset Lookbook** *(only if shop requires CMYK)* | **Print shop’s exact press `.icc`** *(never default SWOP v2)* | 8-bit/channel | Flattened `.tif` *(LZW/ZIP)* or **PDF/X-1a** | Embedded CMYK Output Intent; Relative Col. + BPC *(compare Perceptual)* | Dedicated print-prep tweak, TAC verified, 300 ppi + bleed, paper-specific sharpening |

---

### 2. Color-Space & Bit-Depth Decisions

* **Assign first, convert second:** Because the raw PNGs are **untagged**, never run “Convert to Profile” directly. Confirm whether the generator outputs **sRGB** (most likely) or **Display P3**, **Assign** that exact profile so pixel values aren't misinterpreted, then **Convert** to 16-bit ProPhoto RGB.
* **Why 16-bit ProPhoto RGB for masters:** It holds the entire sRGB, Display P3, and offset CMYK gamut without intermediate clipping when grading or re-grading. Guardrails: **never** use ProPhoto RGB in 8-bit (causes heavy banding), **never** evaluate it in an unmanaged viewer, and **never** ship it externally.
* **Bit-depth reality check:** Converting an 8-bit PNG to 16-bit **does not recover clipped highlights, crushed shadows, or baked-in banding**. It only prevents *additional* rounding errors, quantization, and banding during multi-step color grading, selective HSL fixes, and profile conversions. True re-grading headroom is still bounded by the 8-bit source tone curve—which is why keeping the untouched raw PNGs (plus prompt/model/seed metadata if available) is mandatory.
* **Why sRGB (not Display P3) for web & social:** LinkedIn, Android/Windows browsers, email previews, and social re-encoders inconsistently honor or strip non-sRGB tags, making warm oranges/teals shift or wash out. Use **sRGB with ICC v2 embedded** as the single web/social standard. *(Display P3 is viable only later as an opt-in storefront `<picture>`/AVIF enhancement paired with an sRGB fallback.)*
* **Web compression hygiene:** Avoid double-compression (do not upload low-quality JPEGs to a CMS/CDN that re-encodes them). Use **4:4:4 chroma subsampling** if any rasterized text or thin brand graphics appear; strip extraneous EXIF metadata while **explicitly preserving the embedded sRGB ICC profile** (disable presets that strip profiles).
* **Offset print handoff rule:** Prefer letting the print shop’s RIP separate **ICC-tagged Adobe RGB (1998)** (or **PDF/X-4**) into their press space. Only deliver pre-separated CMYK if the shop mandates it, and only using their written profile—for example, *PSO Coated v3 (FOGRA51)* / *Uncoated v3 (FOGRA52)* in ISO workflows, or *GRACoL 2013* (coated/uncoated) in North America. Paper stock completely changes Total Area Coverage (TAC), ink absorption, and shadow contrast; bright AI teals lose punch and warm oranges drift brick-red in CMYK, so **soft-proof early** and require a **calibrated contract hard proof** (viewed under D50) before press run.

---

### 3. Cast-Normalization Rules (Fixing the Teal-and-Orange Cast)

Enforce a **two-stage non-destructive layer stack** inside every editable master so future re-grading never has to undo the 2026 look:

* **Group A — `01_NORMALIZATION` *(unique per image)*:** Neutralize generation-to-generation cast drift, clean up AI artifacts at 100%, and balance exposure so all 16 frames match technically.
* **Group B — `02_CAMPAIGN_LOOK_2026` *(identical across all 16)*:** Apply one shared, restrained editorial grade on top. For future re-grading, open `01b` (Clean Archival Master) or toggle Group B off.

Technical workflow for Group A (do **not** rely on eyeballing alone or global Auto-WB):
1. **Monitor & scopes:** Grade on a calibrated display (True Tone, Night Shift, and auto-brightness off; ~100–120 cd/m² for print parity). Keep **RGB Parade/Waveform** and **Vectorscope** open, and place color samplers on expected neutrals (walls, stone, undyed linen, shadows).
2. **Fix the split tone, not just white balance:** AI teal-and-orange casts push **shadows cyan/teal** while pushing **midtones/highlights warm orange**. Cooling global WB turns shadows neon cyan. First center neutral midtones with modest WB/Tint; then use **3-way Color Balance (Shadows / Midtones / Highlights)** or **per-channel RGB Curves** to warm cyan out of the shadows and cool excess amber out of midtones and highlights.
3. **De-garish targeted chroma:** Pull **Orange/Yellow** saturation slightly (and gently lift orange luminance so skin/wood/brass don't go muddy); pull **Aqua/Cyan/Teal** saturation down and nudge electric cyan subtly toward muted slate or neutral depending on brand direction. Apply a modest overall vibrance/saturation pull (typically starting around −10% to −25%, judged strictly per image on scopes).
4. **Protect skin & hero materials:** Verify human skin hues track the **vectorscope skin-tone line**. Mask hero fabrics/products if neutralization dulls true material color.
5. **Control 8-bit source banding:** Inspect smooth gradients (walls, skies, shadow falloff) at 100%. If cast removal exposes banding, add subtle monochromatic noise/dither (≈0.3–1%) rather than blurring.
6. **Whole-campaign contact sheet:** Lay all 16 normalized images side-by-side on a **neutral gray canvas** to align white points, black floors, exposure, and max saturation before locking Group B.

---

### 4. Master-versus-Derivative Governance

#### Directory Structure
```text
BriarLoom_Editorial2026/
├── 00_RAW_SOURCE/            # Untouched 8-bit PNGs + manifest.csv (SHA-256, model/prompt/seed, source space)
├── 01_MASTERS_EDITABLE/
│   ├── layered_16b_ProPhoto/ # Editable PSD/PSB or layered TIFF (Group A + Group B)
│   ├── clean_flat_16b/       # App-independent archive: normalized, pre-look TIFFs
│   └── graded_flat_16b/      # App-independent archive: normalized + 2026 look TIFFs
├── 02_DERIVATIVES/
│   ├── web_storefront/       # sRGB 8-bit, slot-cropped
│   ├── social_ig_li/         # sRGB 8-bit JPEG, platform-sized
│   └── print_lookbook/       # AdobeRGB TIFF / PDF/X-4 (or subfolder per exact CMYK profile + paper stock)
└── 03_PROOFS_AND_SPEC/       # Before/after contact sheet, print-shop spec, export presets, sign-off log
```

#### Non-Negotiable Rules
* **Single-hop derivation:** Export *every* derivative directly from the 16-bit graded master (`1a` or `1c`). **Never** chain derivative → derivative (e.g., social JPEG → web banner, web asset → print, or CMYK → sRGB).
* **Pure masters:** Masters stay uncropped, RGB, un-overlaid (no copy/logos), and free of final output sharpening. Always keep flattened archival TIFFs alongside layered PSDs so archives survive software changes.
* **Deterministic naming:**
  `<brand>_<campaign>_<id>_<stage>_<colorspace>_<bitdepth>_<spec>_v<NN>.<ext>`
  * `bl_ed26_01_master_layered_ProPhoto_16b_v01.psd`
  * `bl_ed26_01_clean_flat_ProPhoto_16b_v01.tif`
  * `bl_ed26_01_graded_flat_ProPhoto_16b_v01.tif`
  * `bl_ed26_01_web_hero_sRGB_8b_2400x1000_v01.webp`
  * `bl_ed26_01_ig_4x5_sRGB_8b_1080x1350_v01.jpg`
  * `bl_ed26_01_print_spread_AdobeRGB_16b_300ppi_v01.tif`
  * *(if required)* `bl_ed26_01_print_spread_PSOcoatedV3_8b_300ppi_v01.tif`
* **Version invalidation:** Any edit to a master increments `v01 → v02` on the master **and** forces regeneration of every dependent derivative (logged in `manifest.csv`) so stale files cannot ship.
* **Zero untagged exports:** Nothing outside `00_RAW_SOURCE/` may lack an embedded ICC profile.
* **Backup:** Apply 3-2-1 backup to `00_RAW_SOURCE/` and `01_MASTERS_EDITABLE/` with SHA-256 verification.

---

### 5. Pre-Flight Checklist (Resolve Before Processing All 16)
1. **Confirm raw source profile:** Check the generation tool’s output specification (`sRGB` vs. `Display P3`) before assigning profiles.
2. **Audit pixel dimensions at 300 ppi + bleed:** Measure all 16 raw PNGs against the largest lookbook spread; if any image falls short, perform controlled upscaling *at ingest* (before grading/sharpening), not late in prepress. Inspect textiles, hands, edges, and shadow noise at 100% print scale.
3. **Collect written print-shop spec:** Exact `.icc` press profile, coated vs. uncoated stock (and OBA content), PDF/X-4 vs. PDF/X-1a, RGB-to-RIP vs. pre-separated CMYK, TAC limit, bleed *(typically 0.125 in / 3 mm)*, and hard-proof terms.
4. **Pilot 2–3 frames first:** Test cast normalization + `02_CAMPAIGN_LOOK_2026` on one skin-tone frame, the worst teal/orange frame, and one neutral textile/material frame—soft-proofing both sRGB and print before batch-rolling all 16.
