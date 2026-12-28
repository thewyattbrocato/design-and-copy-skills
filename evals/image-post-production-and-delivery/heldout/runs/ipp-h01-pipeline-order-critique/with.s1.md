**Verdict: Do not ship or continue batch-processing with this sequence.** All four steps run out of order and destroy unrecoverable master data, product fidelity, and optical realism before the files reach web or print.

*Assumptions (not supplied in brief):* Shared print + web master in **16-bit `Adobe RGB (1998)`**, web/email exports in **8-bit `sRGB` (ICC v2)**, close-viewed catalog print at **300 DPI**, and the ceramic lamp cutout is an approved physical SKU requiring exact geometry and color accuracy.

---

### Pipeline flaws ranked worst-first

1. **Overwriting the original file as an 8-bit JPEG (quality 75) and reusing it for all outputs (Step 4) — *Critical / Unrecoverable***
   - **Destroys master lineage:** Overwriting the approved `1024×1024` draft permanently removes the clean baseline and any layered editability.
   - **Double-lossy cascade:** Quality-75 JPEG applies 4:2:0 chroma subsampling, macroblocking, and ringing—crushing subtle gradients on room walls/ceramics and turning film grain into compression mush. Resizing print, web hero, and email from that JPEG compounds generation loss and hands compressed 8-bit data to offset prepress.

2. **Running a 4× creative upscaler (`denoising 0.55`) across the finished composite (Step 3) — *Critical / Destroys SKU & seams***
   - **Mutates the physical ceramic lamp:** Denoising `>= 0.45` across an exact SKU alters its silhouette, proportions, ceramic glaze, shade weave, hardware, and true product color—unacceptable in a print catalog.
   - **Hallucinates over pre-baked grain and shadows:** Feeding existing 35mm grain into a `0.55` denoise diffusion pass turns fine grain into blotches, smears the drop shadow, and bakes mutated halos around the cutout edge.
   - **Single-pass architecture error:** Conflates non-generative super-resolution (which has no denoising parameter) with generative diffusion, skips a staged `2× → 2×` pass and faithful-base blending, and skips a 100% zoom fidelity audit.

3. **Adding 35mm film grain before compositing and upscaling (Step 1 → Steps 2 & 3) — *High***
   - Placing the lamp onto an already-grained room breaks the shared noise floor (smooth lamp vs. grainy wall reads as pasted). Running a 4× upscaler afterward enlarges and amplifies that noise unevenly across the entire frame.

4. **Color-grading before upscaling, cast cleanup, and compositing—likely in 8-bit (Step 1) — *High***
   - Grading a raw 8-bit draft causes banding/posterization in smooth walls and shadow rolloff. Applying a cohesive mood grade before neutralizing synthetic AI split-tone casts (e.g., cool shadows vs. overly warm highlights) locks imbalances in. Grading before placing the lamp forces the product to fight a baked look instead of matching neutral scene luminance first and sharing one unifying grade at the end.

5. **Pasting an unaudited cutout with only a "soft drop shadow" (Step 2) — *Medium–High***
   - **Floating/sticker look:** A single generic drop shadow lacks a tight contact ambient-occlusion crease, core under-shadow, directional cast shadow, and texture preservation (`Blend If`).
   - **Missing optical integration:** No perspective/scale/horizon check, trapped-pocket cleanup (under shade/base/cord), luminance/directional relighting, blurred room reflections on glazed ceramic or tabletop sheen, edge light-wrap, depth-of-field softness, or micro-blur acuity match.
   - **Unverified RGBA alpha:** Risk of bright/dark matte fringes, dirty `alpha = 0` RGB values that bleed back as halos on downscale, opaque baked checkerboards, or lossy PNG-8/`pngquant` quantization.

6. **Missing color-management standard, print CMYK discipline, and web format spec (Steps 1 & 4) — *Medium***
   - No commitment to a **16-bit `Adobe RGB (1998)`** master for mixed print + web, no explicit `Convert to Profile` (never *Assign*) to tagged 8-bit sRGB (ICC v2) for web/email, no late-binding hold for the printer's exact CMYK ICC profile, and JPEG-only web delivery instead of AVIF/WebP primary + calibrated JPEG fallback.

7. **Locked `1:1` geometry (`1024×1024 → 4096×4096`) without aspect-ratio or print-DPI validation (Steps 3 & 4) — *Medium***
   - Print catalog pages, web heroes, and email slots rarely share a `1:1` square ratio; un-planned cropping clips room context or the lamp (never stretch).
   - **DPI math check:** `4096×4096` at `300 DPI` maxes out at **`13.65" × 13.65"`** square. It covers a vertical single page if cropped cleanly (e.g., `8.5×11"` ratio yields `3165×4096 px` = `10.55" × 13.65"` @ 300 DPI), **but falls short for a full-bleed two-page spread** (e.g., `17"` wide at `4096 px` is `~241 DPI`). Verify exact trim + bleed specs before finalizing upscale factor.

8. **No selective metadata hygiene or post-export C2PA provenance workflow (missing) — *Low–Medium (compliance risk)***
   - Unmanaged exports either leak local paths, workstation PII, EXIF thumbnails, or PNG AI-prompt chunks (`tEXt`/`iTXt`/`zTXt`), or use blanket strip-all flags that wipe embedded ICC profiles, IPTC `digitalSourceType`, and C2PA manifests—and resizing/re-encoding after signing breaks any upstream C2PA hash.

---

### Exact corrected order of operations

Run one-way from untouched originals through a single lossless 16-bit master:

1. **Preserve originals & lock full-frame base geometry (before upscaling)**
   - Move all 12 approved `1024×1024` drafts into a **read-only source archive**; never save over them.
   - Finalize straightening and full-frame composition. Because web hero, email, and print catalog use different aspect ratios, **outpaint or extend room canvas edges now** (at draft stage) rather than locking into a tight crop that fails hero or portrait framing later.

2. **Upscale base elements separately to working/print resolution *before* grading, compositing, or grain**
   - **12 AI room backdrops** (non-SKU scenes): Run a **staged `2× → 2×`** pass. Build a clean **non-generative super-resolution** `4×` base (e.g., Real-ESRGAN, SwinIR, or Topaz Standard—no diffusion denoising knob). If soft wall/textile detail benefits from texture, optionally layer a **controlled tiled diffusion pass** (with Tile ControlNet / structural lock, starting denoising `0.25–0.40`, tapering lower on stage 2, ample tile overlap) over the non-generative `4×` base using **faithful-base blending** masks so furniture geometry and copy-overlay zones stay calm and authentic. *(If rooms contain any fine signage, wall text, or brand packaging, protect those regions with non-generative SR or `0.00`-denoise masking.)*
   - **Ceramic lamp cutout (exact SKU):** **Never** run creative diffusion upscaling. Use the native high-res studio capture if it already meets working scale; if enlargement is needed, use **non-generative fidelity SR only** (gentle, separate noise reduction/sharpening so ceramic glaze does not band or turn waxy).
   - **Mandatory 100% zoom pre-grade audit:** Toggle every upscaled room 1:1 against the approved `1024×1024` draft. Check straight architectural lines, textiles, wood grain, smooth wall gradients (no banding), tile seams, and placeholder hero headline legibility. Confirm final pixel dimensions cover your exact `physical inches × 300 DPI` catalog requirement + bleed (and aspect crops).

3. **Promote to 16-bit working space & audit the ceramic lamp cutout**
   - Promote all upscaled plates from 8-bit to **16-bit integer `Adobe RGB (1998)`** *before* any color transform or grading.
   - Verify the lamp cutout is true **32-bit straight RGBA** (PNG color type 6 or lossless WebP-alpha; never PNG-8/`pngquant`, legacy `bKGD`, or baked checkerboard). Inspect at 100%+ on a **4-panel proof sheet**: (1) dark neutral surface, (2) bright saturated surface, (3) solo grayscale alpha view, and (4) target downscaled thumbnail preview.
   - Fix fringes with **linear-light color decontamination** (protecting legitimate white ceramic/linen-shade highlights—do not globally choke the mask), clear trapped studio tones inside shade/base/cord gaps, and apply **RGB edge-bleed dilation** into neighboring `alpha = 0` pixels so downscaling never revives halos.

4. **Neutralize synthetic AI color casts (separate from the fall look)**
   - Avoid the global Temperature/Tint trap on AI split-tones (cool shadows vs. garish warm highlights).
   - Use **3-way color balance** (Shadows / Midtones / Highlights or Lift / Gamma / Gain) and **per-channel RGB curves** checked against **RGB Parade / Vectorscope** scopes to anchor neutral greys, whites, and shadow floors independently. Pull back oversaturated midtones selectively (HSL/Vibrance) without distorting natural fabrics or wood.
   - View all **12 rooms side-by-side in a contact-sheet grid** to match exposure, white balance, and contrast floor across the full set.
   - *(Optional safeguard: export a clean, un-graded neutralized 16-bit TIFF here so future seasons can re-grade without fighting baked fall looks.)*

5. **Composite & optically integrate the ceramic lamp at working resolution**
   Build each room using this exact **bottom-to-top layer stack** inside your 16-bit layered working file (PSD / layered TIFF):

   ```text
   [TOP]
   10. Unified Film Grain     — 50% gray fill, Overlay/Soft Light, monochrome/low-chroma, matched to room noise scale (ONE layer for whole frame)
    9. Global Fall Look Grade — Subtle unifying Curves / Color Balance / LUT across lamp + room (non-destructive)
    8. QA Check Layers (OFF)  — Temp B&W Luminance check + High-Saturation check (toggle while tuning, hide before export)
    7. Lamp Light Wrap        — Clipped to lamp; blurred bright window/backdrop edge, Screen/Lighten @ 8–20%, tight rim mask on light-facing edge
    6. Lamp Optical Match     — Barely perceptible 0.3–0.8px Gaussian/Lens Blur (+ slight chromatic-edge match if sharper than AI room) + DoF edge softness
    5. Lamp Reflections       — Clipped to glazed ceramic; softly blurred room backdrop, Soft Light/Overlay/Screen @ 10–25% (omit/keep near-zero on matte stoneware or linen shade)
    4. Lamp Relighting & Tone — Clipped to lamp; masked Curves + 50% gray Soft Light Dodge/Burn (match black/white point, warm light side, cool shadow side, keep true SKU finish)
    3. Ceramic Lamp Cutout    — Cleaned straight-alpha layer; perspective/horizon/scale aligned to tabletop
    2. Surface Reflection     — Only on polished wood/stone/glass tops; vertically flipped lamp base, softly blurred, low opacity, fading gradient mask
    1. Grounded Shadow Stack  — ALL beneath lamp, Multiply, tinted to room's existing shadow hue (never pure black), Blend If preserving wood/stone texture:
         • C: Directional cast shadow (longer, progressive blur + gradient fade away from key light)
         • B: Core under-shadow (10–25px blur, medium opacity under overhanging shade/base)
         • A: AO contact crease (1–3px feather, high opacity where base meets tabletop)
    0. Upscaled, Cast-Neutralized Room Backdrop (16-bit Adobe RGB)
   [BOTTOM]
   ```

6. **Archive lossless 16-bit masters (never overwrite)**
   - Save the **editable layered working file** (PSD / layered TIFF) keeping neutralization, composite layers, and fall look grade separate.
   - Export a **flattened lossless 16-bit TIFF** (uncompressed or lossless ZIP) in **`Adobe RGB (1998)`** with embedded ICC profile at full uncropped `4096×4096` (or target outpainted resolution). Treat this TIFF as the single source of truth for every channel.

7. **Derive channel exports one-way from the 16-bit master**
   For each slot, apply the exact aspect crop, downsample cleanly (if resizing any transparent cutout, resize in premultiplied linear light then return to straight alpha), and apply subtle **output sharpening** tuned to final pixel size and viewing medium:
   - **Web hero:** Explicitly **Convert to Profile** (never *Assign*) to **8-bit `sRGB` (IEC61966-2.1, ICC v2)** using **Relative Colorimetric + Black Point Compensation (BPC)** with **dithering** *(switch to Perceptual only if saturated out-of-gamut gradients visibly clip)*. Export **AVIF or WebP** primary plus a calibrated **JPEG** fallback, **ICC embedded**.
   - **Email:** Same explicit conversion to **8-bit `sRGB` (ICC v2, Relative Colorimetric + BPC, dithered)**, resized cleanly to template width (or 2× for retina display), calibrated **JPEG** with **ICC embedded**.
   - **Fall print catalog:** **Do not convert blindly to generic CMYK.** Hold the tagged **16-bit `Adobe RGB (1998)`** master until the printer supplies its exact **press/paper-stock CMYK ICC profile** (coated vs. uncoated sheetfed) and **total ink coverage (TAC)** limit. Once received, **soft-proof with gamut warning**, smoothly pull back clipped hues and verify neutrals/rich black, then hand off via the printer's preferred path:
     - *Early-binding:* convert explicitly to the vendor CMYK ICC profile (`Relative Colorimetric + BPC` or vendor-specified intent) and deliver **flattened 300 DPI CMYK TIFF** or **PDF/X-1a** with profile embedded.
     - *Late-binding:* place tagged wide-gamut RGB inside **PDF/X-4** paired with the vendor's CMYK **Output Intent** so the RIP performs final separation.

8. **Strip sensitive metadata selectively, then sign & verify C2PA last**
   - **Never run blanket strip-all flags** (they erase ICC profiles, IPTC `digitalSourceType`, and C2PA manifests).
   - Remove GPS, device serials, local paths, workstation PII, EXIF thumbnails, and PNG prompt chunks (`tEXt`/`iTXt`/`zTXt`) using an explicit allow-list copy-back (e.g., `exiftool -all= -tagsFromFile @ -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType <file>`) or targeted group deletion (`-GPS:all= -EXIF:all= -MakerNotes:all= -ThumbnailImage= -PNG:TextualData=` plus workstation XMP tags).
   - **Sign/update C2PA *after* final crop, resize, and re-encode** (any pixel change invalidates the C2PA hash). Sanitize upstream manifest ingredients (`c2pa.redacted` or clean re-sign on scrubbed export) so filenames (`dc:title`) and raw EXIF never leak, then attach the manifest + IPTC `digitalSourceType` (`c2patool` or equivalent).
   - **Final pre-handoff gate on delivered (and live CDN) files:**
     - **100% visual check:** no JPEG blocking, gradient banding, ringing, or seam halos at final export size.
     - **Dimensions & DPI:** exact slot pixel dimensions, unstretched aspect ratios, and verified print DPI against catalog trim + bleed.
     - **Metadata & provenance:** confirm with `exiftool` and `c2patool` that PII/prompt chunks are gone, `ICC_Profile` is intact, IPTC `digitalSourceType` survives, and the C2PA hash validates unbroken (re-check the live CDN URL if edge image transforms run).
