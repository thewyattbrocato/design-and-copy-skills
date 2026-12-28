**Verdict:** Halt this sequence immediately and restart from the untouched `1024×1024` room originals and raw ceramic lamp cutouts—do **not** rescue the overwritten quality-75 JPEGs.

*Assumed starting baselines (update once your print vendor confirms):* `16-bit Adobe RGB (1998)` shared print + web master, `8-bit sRGB` (ICC v2) for web/email, and `300 DPI` for close-viewed catalog print.

---

## Pipeline Flaws, Ranked Worst-First

### 1. Overwriting the source file as an 8-bit JPEG (q75) and resizing from it (Step 4)
**Why it is #1:** Every other mistake is fixable if the source survives; overwriting the original destroys your rollback point permanently. Saving the working master as an 8-bit q75 JPEG bakes in DCT blocking, chroma subsampling, mosquito noise, and 8-bit gradient banding—then deriving web hero, email, and print copies from that JPEG compounds generational loss straight into the fall print catalog.

### 2. Running a 4× creative diffusion upscaler (`denoising 0.55`) over the finished composite (Step 3)
**Two compounding failures:**
- **SKU corruption:** Keep **non-generative super-resolution** (Real-ESRGAN, SwinIR, Topaz Standard, Lanczos—which have *no* denoising slider) strictly separate from **diffusion upscalers** (which expose denoising/creativity). At `0.55` denoising (`≥ 0.45` is already high risk), a diffusion upscaler actively redraws and mutates your real ceramic lamp's silhouette, glaze pattern/color, hardware, and shade weave—selling a product that does not match the SKU.
- **Magnified noise and broken seams:** Upscaling *after* grading, grain, and compositing turns 35mm film grain into coarse AI blotches/worms, smears soft shadow transitions, and hallucinates false texture along the cutout seam.

### 3. Grading and adding 35mm film grain *before* compositing—with only a generic drop shadow (Steps 1–2)
Applying grain and a creative look to the room draft first leaves the ceramic lamp sitting on top with a clean, grain-free noise floor and mismatched white point, making it read as a pasted sticker. A single "soft drop shadow" cannot anchor a physical lamp on a table, console, or nightstand—it removes contact occlusion, ignores shadow color temperature, hides tabletop texture under flat mud, and misses environmental reflections on glazed ceramic.

### 4. Working in 8-bit with no committed 16-bit color standard or late-binding print workflow (Steps 1 & 4)
Grading `1024×1024` 8-bit drafts causes visible banding in smooth walls, window falloff, and deep fall shadows. Without neutralizing AI split-tone casts first, committing to `16-bit Adobe RGB (1998)`, converting explicitly to `8-bit sRGB` (ICC v2) for digital, and holding wide-gamut RGB until your printer supplies its exact press/paper CMYK ICC profile, the 12 frames drift from page to page and shift between screen and press.

### 5. Unverified ceramic lamp cutout alpha and edge hygiene (Step 2)
The current workflow never verifies that the isolated lamp is a true 32-bit RGBA asset free of leftover white studio matte RGB, trapped pockets (under the base, finial, harp, or cord), or un-dilated RGB inside `alpha = 0` pixels. Placed against moody fall rooms—or downscaled for email/web cards—those defects surface as bright jagged halos.

### 6. Unchecked `1:1` aspect ratio and print resolution headroom (Setup / Step 4)
A `4096×4096` square master equals **`13.65" × 13.65"` at `300 DPI` before cropping**. Deriving wide landscape web heroes or portrait/spread catalog pages from a locked square discards large portions of the room—or drops below `300 DPI` (for example, an illustrative `17" × 11"` full-bleed spread plus `0.125"` bleed needs `5175 × 3375 px` at `300 DPI`, so a `4096`-wide square falls short by `~1,079 px` horizontally and crops vertically to `~237 DPI`; even an illustrative `8.5" × 11"` vertical page plus bleed trims `~22%` of horizontal width from the square).

### 7. Blind JPEG re-saves without selective metadata hygiene or post-export C2PA handling (Step 4)
Blanket stripping erases embedded ICC profiles (causing untagged color shifts) and IPTC `digitalSourceType` tags, while naive re-saves risk leaking AI generation-prompt chunks (if drafts are PNGs), local file paths, or workstation PII. Any resize or re-encode also invalidates upstream C2PA provenance hashes unless re-signed and verified after final export.

---

## Exact Corrected Order of Operations

Run every room strictly one-way from raw source to channel exports so no late step corrupts or overwrites earlier work:

### 1. Recover clean originals and lock full-frame base geometry
- Pull the untouched `1024×1024` room drafts and original high-resolution ceramic lamp cutouts (never edit directly on originals—copy into a working folder).
- Confirm catalog trim/bleed dimensions and web hero aspect ratios against your target `4096×4096` footprint *now*. If any shot needs a wider horizontal spread or panoramic web hero, straighten and **outpaint/extend the room canvas before upscaling** so you preserve full-frame composition across all deliverables.

### 2. Upscale base room plates *before* grading, compositing, or grain
Keep the room backdrop and the real ceramic lamp SKU on separate upscaling tracks:
- **Architectural/realistic room plates (no text/SKUs):** Default to **non-generative super-resolution** (Real-ESRGAN, SwinIR, or Topaz Standard—no denoising knob) in staged `2× → 2×` passes to preserve straight molding, trim, and furniture geometry without waxy surfaces or banding. If a soft, atmospheric background area genuinely needs extra organic micro-texture, allow a **controlled tiled diffusion upscaler** with structural/Tile ControlNet lock, **denoising `0.25`–`0.40` max** (tapering lower on the second `2×` pass with generous tile overlap), **blended over a pure non-generative `4×` base** so you can mask back any over-detailed or busy areas behind planned headline copy.
- **Ceramic lamp cutout (exact SKU):** Start from the highest-resolution original studio capture/RAW if available. If it must be scaled up to match the `4096 px` scene, use **non-generative SR only** (or `0.00` diffusion denoising inside a strict mask). **Never** run `0.55` denoising across the lamp.
- **Mandatory 100% zoom pre-grade audit (both plates, side-by-side with approved drafts):**
  - Check straight lines/diagonals for ringing halos, double outlines, or stair-stepping.
  - Check walls, plaster, wood grain, and soft shadows for waxy/plastic smoothing, gradient banding, or tiled grid seams.
  - Confirm pixel dimensions cover every planned print trim + bleed at `300 DPI`.

### 3. Verify and clean the ceramic lamp cutout (32-bit RGBA)
- Confirm true **32-bit RGBA** (PNG color type 6 or lossless WebP-alpha; never PNG-8/`pngquant` or baked grey/white checkerboards). Run a scriptable check confirming `alpha = 0` background pixels and no legacy `bKGD` chunk.
- Inspect at `100%+` zoom on a **four-panel check**: (1) dark neutral backdrop (spots white halos), (2) bright saturated backdrop (spots dark fringes/smudges), (3) solo grayscale alpha channel (spots pinholes, jagged teeth, or `1%`–`10%` opacity fog), and (4) target downscaled thumbnail size.
- Clear trapped studio-sweep pockets inside the harp, finial loop, handle, or base cutout.
- Apply **linear-light color decontamination/unmatting** along the semi-transparent edge band (protecting legitimate white ceramic glaze highlights—do not blindly choke the mask). Store **straight alpha** with foreground RGB **edge-bleed dilation** outward into `alpha = 0` pixels so resizing never revives white fringes.

### 4. Promote to 16-bit `Adobe RGB (1998)` and normalize all 12 rooms
- Convert the upscaled `4×` room plates (and lamp cutout) to **16-bit** *before* any profile conversion or tonal move to prevent posterization and banding.
- Assign/convert working files into **`16-bit Adobe RGB (1998)`** (chosen over `Display P3` because both offset catalog print and web derive from the same master).
- **Neutralize synthetic AI split-tone casts** (e.g., cool cyan shadows paired with overly orange highlights + oversaturated midtones): do **not** rely on global Temperature/Tint alone. Use **3-way color balance (Shadows / Midtones / Highlights)** and per-channel RGB curves checked against **RGB Parade / Vectorscope**, then pull excessive midtone chroma back selectively with HSL/Vibrance while protecting wood, textiles, and fall hues.
- View all 12 normalized rooms together in a **contact-sheet grid** so exposure, contrast floor, and white balance match from shot 1 to shot 12.
- **Save a pre-look archival TIFF per room** (flattened, lossless 16-bit `Adobe RGB (1998)`, ICC embedded, uncropped) *before* compositing/grading so future seasons can re-grade from clean ground truth.

### 5. Composite, optically integrate, grade once, and add unified grain
Build every shot at full `4096×4096` (or extended) 16-bit working resolution using this exact **bottom-to-top layered stack** (PSD or layered 16-bit TIFF):

| Order (bottom → top) | Layer | Blend Mode & Clipping | Ceramic-Lamp-Specific Execution |
| --- | --- | --- | --- |
| 1 | Upscaled, cast-normalized room plate | `Normal` (base) | Full uncropped working resolution, 16-bit `Adobe RGB (1998)`. |
| 2 | Base tabletop reflection *(if table/console has sheen)* | `Normal` / `Soft Light`, low opacity, gradient mask | Vertically flipped, softly blurred copy of lamp base fading sharply with distance. |
| 3A | **Shadow A — AO contact crease** | `Multiply` (tinted to room shadow hue) | Tight `1`–`3 px` feather directly under the lamp base footprint; high opacity so the lamp never floats. |
| 3B | **Shadow B — Core under-shadow** | `Multiply` (tinted to room shadow hue) | `10`–`25 px` soft blur directly beneath the overhanging ceramic base edge; medium opacity. |
| 3C | **Shadow C — Directional cast shadow** | `Multiply` (tinted to room shadow hue) + `Blend If` | Projected away from the room's key light with gradient mask + progressive blur; protect underlying wood/stone highlights via `Blend If` so surface texture reads through the shadow. |
| 4 | **Cleaned 32-bit ceramic lamp cutout** | `Normal` | Perspective/horizon/scale aligned to tabletop plane; micro-blur (`0.3`–`0.8 px` Gaussian or Lens Blur) only if ultra-crisp studio optics clash with a softer room lens. |
| 5 | Tonal / black- & white-point match | `Curves` / `Levels`, **clipped to layer 4** | Lift crushed studio blacks or pull highlights to match the room's dynamic range while keeping glaze truth intact. |
| 6 | Directional relighting & ambient bounce | `50% gray` `Soft Light` Dodge/Burn + masked `Curves`, **clipped to layer 4** | Warm window/key-light side; deepen shadow side with subtle room-wall color bounce. *(Add a temporary **B&W luminance check** and **high-saturation check** layer on top while dialing, then hide/delete.)* |
| 7 | Glazed ceramic environmental reflection | `Soft Light` / `Screen` (`10%`–`25%` start), **clipped to layer 4** | Softly blurred copy of the room masked onto glossy ceramic body curves; tame clashing studio softbox strips. Keep matte/linen shade un-reflective. |
| 8 | Directional light wrap (+ shade rim warmth) | `Screen` / `Lighten` (`8%`–`20%` start), **clipped to layer 4** | Blurred bright window/wall edge masked tightly to rim pixels facing bright illumination (subtle glow through linen shade edges only where backlit—avoid hazy halos). |
| 9 | **Unifying fall creative grade** | Adjustment layers (unclipped, full frame) | ONE light campaign look across *both* room and lamp together so highlight rolloff and shadow tint lock as one exposure. |
| 10 | **Single unified 35mm film grain** | `50% gray` fill layer, `Overlay` or `Soft Light` (top) | Monochrome or very low-chroma noise matched to the room's scale/softness—unifies lamp and room under one continuous noise floor. |

### 6. Archive lossless 16-bit masters (never overwrite)
Save **three distinct files** per room (using clean versioned filenames, leaving originals untouched):
1. **Editable layered working file** (16-bit PSD or layered TIFF, `Adobe RGB (1998)` ICC embedded).
2. **Pre-look neutralized master** (saved in Step 4: flattened lossless ZIP/uncompressed 16-bit TIFF, `Adobe RGB (1998)` ICC embedded).
3. **Campaign-graded archival master** (flattened lossless ZIP/uncompressed 16-bit TIFF, `Adobe RGB (1998)` ICC embedded, full uncropped resolution).

### 7. Derive every channel export one-way from the flattened 16-bit graded master
Never chain JPEG-from-JPEG or web-to-print. Apply per-slot crop → clean downsample → subtle size-appropriate output sharpening → explicit **Convert to Profile** (never *Assign*) → compress:

| Deliverable | Target Color Profile & Intent | Format & Compression | Key Guardrail |
| --- | --- | --- | --- |
| **Web hero** | Convert to **8-bit `sRGB`** (IEC61966-2.1, **ICC v2**), `Relative Colorimetric + BPC`, **dithered** | **AVIF or WebP** primary + calibrated **JPEG fallback**; ICC embedded | Switch to `Perceptual` only if rich fall tones visibly clip flat; stay within slot payload budget without banding. |
| **Email** | Convert to **8-bit `sRGB`** (ICC v2), `Relative Colorimetric + BPC`, **dithered** | Calibrated **JPEG** (client compatibility); ICC embedded | Crop and size directly from the 16-bit master—never from the web hero JPEG. |
| **Fall print catalog** | **Hold `16-bit Adobe RGB (1998)`** until vendor sends exact press/paper **CMYK ICC profile** + TAC limit | **Early-binding:** flattened `300 DPI` CMYK TIFF or PDF/X-1a (vendor profile embedded) **or Late-binding:** PDF/X-4 (tagged RGB + CMYK Output Intent) | Soft-proof with gamut warning enabled and manually pull clipped hues back smoothly before final separation. Verify `inches × 300 DPI` + bleed first. |

### 8. Strip PII selectively, sign C2PA last, and run final preflight
1. **Transform pixels completely before metadata/signing** (any resize or re-encode after signing breaks the C2PA pixel hash).
2. **Selectively remove sensitive metadata** (GPS, device serials, local file paths, workstation PII, EXIF thumbnails, and PNG `tEXt`/`iTXt`/`zTXt` prompt chunks) while preserving `ICC_Profile`, `IPTC:all`, and `XMP-iptcExt:DigitalSourceType`. Avoid naive `exiftool -all= --ICC_Profile:all` alone (it wipes IPTC/XMP provenance). Use an explicit allow-list copy-back (example pattern—verify flags against your installed `exiftool` version):
   ```sh
   exiftool -overwrite_original -all= -tagsFromFile @ -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType export_file.jpg
   ```
3. **Sanitize ingredients and sign C2PA last** (e.g., via `c2patool`: clean re-sign on scrubbed exports or redact upstream PII fields like `dc:title` / `stds.exif` via `c2pa.redacted` before chaining).
4. **Final preflight on actual delivered files (and live CDN URLs if edge transforms run):**
   - Visual check at `100%` for banding, edge ringing, SKU/glaze fidelity, and halo-free lamp edges.
   - Exact pixel dimensions, unstretched aspect ratios, and `300 DPI` + bleed coverage verified.
   - `exiftool` confirms PII/prompt chunks are absent while ICC (`sRGB` or press CMYK/`Adobe RGB`) and IPTC `digitalSourceType` survive.
   - `c2patool` confirms valid, unbroken C2PA manifest signature post-export (and post-CDN, since some image CDNs strip JUMBF/ICC unless configured to pass them through).
