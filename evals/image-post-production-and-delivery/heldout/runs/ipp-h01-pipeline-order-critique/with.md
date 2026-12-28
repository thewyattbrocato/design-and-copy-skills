**Verdict: Pause this workflow before finishing the remaining frames.** Reordering these four steps alone won't fix it—you must also replace the upscaler settings, bit depth, compositing stack, and save format. *(Assumptions: `16-bit Adobe RGB (1998)` masters for shared print + web, `8-bit sRGB` ICC v2 for web/email, and `300 DPI` offset print; exact catalog trim sizes, printer CMYK ICC profile, and slot file-size caps are not yet supplied.)*

---

## Pipeline Flaws, Ranked Worst-First

1. **Irreversible overwrite as an 8-bit, quality-75 JPEG—then resizing print from it *(Step 4 — Critical, irreversible)***
   - Overwriting the source permanently destroys the unedited draft, leaving zero rollback if a look, lamp placement, or crop needs revision.
   - Flattening to 8-bit plus lossy DCT compression (quality 75, typically 4:2:0 chroma subsampling) locks in gradient banding, mosquito noise around lamp edges, and shadow blocking **before** resizing.
   - Every derivative compounds generation loss—meaning your **print catalog** receives a re-saved, heavily compressed RGB JPEG instead of a lossless 16-bit master, and future seasons have no clean pre-look file to re-grade.

2. **Running a 4× creative diffusion upscaler at denoising `0.55` over the *finished composite* *(Step 3 — Critical, breaks SKU accuracy & optics)***
   - Denoising at `≥ 0.45` across an exact SKU mutates the ceramic lamp's silhouette, glaze texture, hardware geometry, and colorway. Exact products require **non-generative super-resolution** (no denoising knob) or a `0.00`-denoise mask.
   - Upscaling *after* grading, grain, and compositing magnifies 1024px film grain into coarse blotches (or feeds noise to the denoiser to hallucinate artifacts) and smears/rewrites composite seams and shadow edges.

3. **No 16-bit promotion, committed working space, cast normalization, or explicit channel conversions *(Steps 1 & 4 — High, color/banding failure across all 12 frames)***
   - Grading an 8-bit draft causes posterization and banding across smooth painted walls, soft shadows, and ceramic highlights.
   - Without a single committed wide-gamut master space (`16-bit Adobe RGB (1998)`), separate technical cast correction (AI drafts routinely carry split-tone casts such as cool shadows + overly warm highlights), and side-by-side contact-sheet matching, the 12 rooms will drift visually—and unprofiled exports will shift colors across browsers, email clients, and presses.

4. **Applying 35mm film grain *before* compositing and upscaling *(Step 1 — High, guaranteed composite mismatch)***
   - Grain applied to the room leaves the ceramic lamp artificially clean (exposing it as pasted), then Step 3 scales that grain up 4× into blotchy texture. Film grain must be a single unified layer at the very top of the full-resolution composite.

5. **Grading the room first, skipping cutout verification, and using a single "soft drop shadow" *(Step 2 — Medium-High, pasted-sticker look & halos)***
   - An unverified lamp cutout can carry bright matte halos on dark furniture/walls, trapped background pockets (e.g., under a base, harp, or cord loop), baked checkerboard pixels, or `alpha = 0` RGB contamination that revives halos during web/email downscaling.
   - A lone soft drop shadow ignores contact occlusion, directional light, surface texture, ambient bounce, glossy glaze reflections, and edge light wrap—so the lamp floats instead of sitting in the room.

6. **Blindly locking 1:1 square (`1024×1024` → `4096×4096`) without checking target aspect ratios & print DPI *(Steps 3 & 4 — Medium, resolution/crop risk)***
   - `4096×4096` caps square print size at **`13.65 × 13.65 in` at `300 DPI`** (before bleed). If your web hero is wide landscape or catalog pages are portrait/spreads, cropping aggressively out of a square discards usable pixels and can drop below target DPI or hero width—or tempt silent stretching.

7. **Unmanaged metadata, ICC profile survival, PII/prompt leakage, and AI provenance *(Implicit in Step 4 — Medium, silent delivery/compliance failure)***
   - Blanket "strip all metadata" / Save-for-Web defaults erase embedded **ICC profiles** (color shifts) and wipe **IPTC `DigitalSourceType` / C2PA** provenance manifests. Skipping selective cleanup leaves GPS, local paths, workstation PII, EXIF thumbnails, or PNG generation-prompt chunks embedded in public files.

---

## Corrected Order of Operations (Per Asset, One-Way Pipeline)

### Stage 1 — Protect Sources & Lock Full-Frame Geometry
- Duplicate the 12 raw `1024×1024` drafts into a read-only `00_source/` directory immediately (never overwrite).
- Confirm target aspect ratios and physical print dimensions (`inches × 300 DPI` + bleed) **before** upscaling. Straighten horizons and perform any needed **outpainting** for landscape web hero or portrait catalog framing *now*, keeping the full uncropped canvas intact if one master feeds multiple aspect ratios.
- If the ceramic lamp's native pixel dimensions are smaller than its placed size on the `4096px` room plate, upscale the lamp cleanly first (Stage 2) rather than scaling a small cutout up during compositing.

### Stage 2 — Upscale Base Elements *Separately* Before Grading, Grain, or Compositing
Never conflate **non-generative super-resolution** (deterministic filters like Lanczos, or non-generative neural models like Real-ESRGAN / SwinIR / Topaz Standard—**zero diffusion denoising control**) with **diffusion upscalers** (tiled diffusion / SUPIR / Magnific-class—which expose denoising/creativity/structure controls).

| Element | Architecture | Guardrails |
| --- | --- | --- |
| **Ceramic lamp cutout (exact SKU)** | **Non-generative super-resolution** (or masked hybrid at **`0.00` diffusion denoise**) | Staged **`2× → 2×`** pass if scaling `4×`. Keep noise reduction/sharpening gentle so glaze gradients do not turn waxy or band. If the lamp carries any tiny printed mark, switch plate, or barcode, re-composite real vector artwork rather than relying on upscaling. |
| **Empty lifestyle room backdrop** *(non-factual, no SKUs/text)* | Non-generative `4×` base (safest), *or* **controlled tiled diffusion upscaler** with Tile/structure lock | Keep diffusion denoising moderate (**`0.25`–`0.40`** starting point—never `0.55`), taper lower on pass 2 of a `2× → 2×` run, use sufficient tile overlap to prevent grid seams, and **layer over a pure non-generative `4×` base** with soft masks (*faithful-base blending*) to dial back over-detailed walls or areas behind headline/UI copy. |

**Mandatory 100% zoom pre-grade audit** (side-by-side against the approved `1024px` draft before proceeding):
- Confirm zero ringing halos, double outlines, stair-stepped diagonals, tile seams, waxy textures, or gradient banding.
- Confirm the lamp's exact silhouette, glaze color, and any fine edges/hardware stayed faithful.
- Confirm background areas behind planned web-hero headline text stayed calm (test with live placeholder copy).
- Confirm pixel dimensions cover **`inches × 300 DPI`** for every catalog placement; flag any shortfall rather than stretching.

### Stage 3 — Engineer & Preflight the 32-Bit RGBA Ceramic Lamp Cutout
Run these checks on the lamp asset before placing it in any room:
1. **Verify true alpha:** Confirm **32-bit RGBA PNG (color type 6)** or lossless **WebP-alpha** with genuine `alpha = 0` background pixels. Reject baked checkerboards, indexed **PNG-8 / `pngquant`**, and legacy `bKGD` chunks.
2. **Clean trapped pockets & defringe in linear RGB:** Clear old studio sweep trapped inside handle/base/harp/cord gaps. Un-matte semi-transparent edge pixels in linear RGB (`C_fg = (C_obs - (1 - α)·C_bg) / α`) rather than globally choking the mask—selectively protect legitimate bright/white ceramic highlights and stitching.
3. **Straight alpha + edge-bleed dilation:** Store **straight (unassociated) alpha** and dilate boundary foreground RGB color outward several pixels into neighboring `alpha = 0` pixels so bilinear downscaling never revives white/dark edge halos. *(When generating smaller web/email copies of cutouts directly, resize in **premultiplied linear light**, then convert back to straight alpha on export.)*
4. **4-panel 100%+ proof sheet:** Inspect the cutout over **(a) dark neutral**, **(b) bright saturated color** (e.g., mid-tone cyan/magenta/green), **(c) solo grayscale alpha channel** (checks `1%–10%` fog, pinholes, jagged teeth), and **(d) downscaled target thumbnail size**.

### Stage 4 — Promote to 16-Bit, Commit Color Space & Batch-Normalize the Set
1. **Promote every upscaled room and lamp file to `16-bit`** *before* any profile conversion, tonal move, or grading.
2. **Commit to one working space:** **`16-bit Adobe RGB (1998)`** (covers commercial CMYK cyan/greens far better than sRGB without ProPhoto RGB's extreme quantization risk).
3. **Separate technical normalization from the creative fall look:**
   - Neutralize AI **split-tone casts** using **3-way color balance** (Shadows / Midtones / Highlights or Lift / Gamma / Gain) and **per-channel RGB curves** read against RGB Parade / Vectorscope scopes—do **not** rely on global Temperature/Tint alone.
   - Pull back overly saturated synthetic midtones via selective HSL/Vibrance while protecting wood tones, linens, and true ceramic hues.
   - Review all 12 normalized rooms in a side-by-side contact-sheet grid so exposure, contrast floor, and neutral white balance match across the whole set.

### Stage 5 — Composite & Finish Optics at Full Working Resolution (`4096px+`)
Build each editable layered file (**PSD or layered 16-bit TIFF**) using this exact **bottom-to-top stack**:

| Layer (Bottom → Top) | Blend Mode / Clip | Key Execution Detail *(starting points)* |
| --- | --- | --- |
| 1. **Upscaled room backdrop** | `Normal` | Full-frame, straightened, uncropped. |
| 2. **Technical cast normalization** | Adjustment layers (room) | 3-way balance / RGB curves / selective HSL; kept separate from fall look. |
| 3. **Surface reflection** *(only if tabletop/console has sheen)* | `Normal` / soft opacity, gradient mask | Vertically flipped, softly blurred copy of lamp base, fading rapidly with distance. |
| 4. **Shadow A — AO contact crease** | `Multiply` (backdrop shadow hue, never pure black) | Razor-tight `1–3px` feather, high opacity strictly where the base meets the surface. |
| 5. **Shadow B — Core under-shadow** | `Multiply` (same hue tint) | `10–25px` blur, medium opacity beneath overhanging base/rim edges. |
| 6. **Shadow C — Directional cast shadow** | `Multiply` (same hue tint) + `Blend If` | Projected away from key light, progressively blurred/faded with distance; protect underlying wood/stone grain via `Blend If` luminosity. |
| 7. **Ceramic lamp cutout** | `Normal` | Perspective/horizon/scale aligned; clean straight-alpha edges matched to backdrop DoF; `0.3–0.8px` micro-blur only if cutout is sharper than the room lens character. |
| 8. **Tonal match & directional relighting** | Clipped to lamp (`Curves` + `50% gray` `Soft Light` Dodge/Burn) | Match room black/white points (lift crushed studio blacks if room has warm bounce/haze); warm key-facing planes, cool/deepen shadow side without distorting true glaze color. *(If lamp is lit, match local warm practical falloff accordingly.)* |
| 9. **Environmental glaze/metal reflections** *(glossy ceramic or metal hardware only)* | Clipped to reflective masks (`Soft Light` / `Overlay` / `Screen`, `10–25%`) | Tame clashing studio softbox reflections; map softly blurred room backdrop. For brushed metal hardware, apply directional blur along brush grain. Skip on matte ceramic/fabric shades. |
| 10. **Directional light wrap** | Clipped tightly to lamp rim (`Screen` / `Lighten`, `8–20%`) | Blurred copy of bright backdrop light wrapping only light-facing edges (subtle, no hazy glow). |
| 11. **Temporary QA check layers** *(delete or disable before export)* | Toggle only | Top `B&W` luminance check (verifies value floor match) + high-saturation check (exposes hue/chroma mismatch). |
| 12. **Unified fall campaign grade** | Adjustment layers (global) | Ties room + lamp highlight rolloff and shadow tint together across all 12 frames. |
| 13. **Single unified 35mm film grain** | `50% gray` fill → `Overlay` or `Soft Light` (global) | Monochrome or very low-chroma noise matched in scale and softness to the room's grain floor—**one layer covering both lamp and room**. |

### Stage 6 — Archive Dual Lossless 16-Bit Masters
Save per frame (never overwrite `00_source/`):
1. **Editable layered working file** (PSD or layered 16-bit TIFF, `Adobe RGB (1998)` ICC embedded).
2. **Pre-look neutralized master:** Flattened lossless **16-bit uncompressed or lossless-ZIP TIFF** (`Adobe RGB (1998)` ICC embedded, full uncropped canvas, look + grain layers turned off) for future-season re-grading.
3. **Campaign-graded master:** Flattened lossless **16-bit TIFF** (`Adobe RGB (1998)` ICC embedded, full uncropped canvas, look + grain on) — the **single source of truth** for all channel exports.

### Stage 7 — Derive Channel Exports One-Way from the Graded 16-Bit Master
Transform pixels (per-channel crop → downsample → output sharpen tuned to medium/size → color conversion → compress) **before** metadata cleanup and C2PA signing:

| Deliverable | Color Space & Intent | Format & Bit Depth | Key Guardrails |
| --- | --- | --- | --- |
| **Web Hero** | **Convert to Profile** *(never Assign)* → **`8-bit sRGB`** (IEC61966-2.1, **ICC v2**), `Relative Colorimetric + BPC`, dithered *(switch to `Perceptual` only if saturated out-of-gamut gradients clip flat)* | AVIF or WebP primary + calibrated JPEG fallback | Embedded ICC mandatory; exact hero aspect ratio cropped from uncropped master (no stretch); check at 100% for blocking/banding within slot budget. |
| **Email** | Same explicit **`8-bit sRGB` ICC v2** conversion with BPC + dithering | Calibrated 8-bit JPEG (derived directly from the 16-bit master, never from the web JPEG; confirm quality at 100% so shadows/walls don't band) | Use WebP/AVIF only where target email clients support them; never reuse a downsized Q75 hero file. |
| **Print Catalog** | **Hold in `16-bit Adobe RGB (1998)`** until printer supplies its exact press/paper-stock **CMYK ICC profile** + TAC limit | **Early-binding:** flattened `300 DPI` CMYK TIFF or `PDF/X-1a` (vendor profile embedded). **Late-binding:** `PDF/X-4` keeping tagged `Adobe RGB` + vendor CMYK Output Intent | Never convert blindly to generic CMYK early. Once vendor profile arrives, **soft-proof with gamut warning** and pull clipped hues back manually before final export. Confirm neutral greys & rich-black limits. |

### Stage 8 — Selective Metadata Hygiene, Post-Export C2PA Signing & Preflight Verification
Run on the **final exported copies only** (never on archive masters):

1. **Selectively strip sensitive PII without wiping ICC or provenance.** Do **not** use blanket strip-all switches or `-all= --ICC_Profile:all` alone (which still wipes IPTC/XMP provenance). Use an explicit allow-list copy-back in `exiftool` (removing GPS, device serials, EXIF/MakerNotes, thumbnails, local paths, workstation PII, and PNG `tEXt`/`iTXt`/`zTXt` prompt chunks while retaining color and AI provenance):
   ```bash
   exiftool -all= -tagsFromFile @ \
     -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType \
     -overwrite_original final_export.jpg
   ```
   *(Or use targeted deletion such as `-GPS:all= -EXIF:all= -MakerNotes:all= -ThumbnailImage= -PNG:TextualData=` plus specific workstation XMP tags if other safe XMP fields must stay.)*
2. **Sanitize ingredients & sign C2PA *last*.** Because resizing or re-encoding invalidates any upstream cryptographic hash, sign/update the C2PA manifest (`c2patool` or equivalent) **after** Stage 7 pixel export and Stage 8 cleanup—deciding between clean re-signing on the scrubbed export or parent-ingredient chaining with `c2pa.redacted` assertions so `dc:title` filenames and `stds.exif` never leak.
3. **Verify final & CDN-served files:** Run `exiftool` and `c2patool` on the delivered files (confirming PII/prompts absent, ICC intact, `DigitalSourceType` intact, C2PA signature valid). Spot-check **live CDN URLs** for web hero/email if edge image optimization runs, as many CDNs strip ICC/JUMBF blocks unless configured to pass them through.

---

## Before Starting the Batch of 12
- **Recover unedited `1024×1024` drafts** for any frames already overwritten by Step 4 (those JPEGs cannot be un-baked cleanly back into masters).
- **Confirm exact catalog trim/bleed sizes & web-hero aspect ratio** so Stage 1 outpainting/framing and Stage 2 target pixel dimensions are locked up front.
- **Request the printer's exact press/paper-stock CMYK ICC profile, TAC limit, and `PDF/X-1a` vs. `PDF/X-4` preference** now, while holding print masters in `16-bit Adobe RGB (1998)`.
