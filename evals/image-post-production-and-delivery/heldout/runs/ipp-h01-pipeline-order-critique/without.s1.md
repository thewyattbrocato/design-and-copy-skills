The current sequence has two fatal compounding failures: it uses an aggressive AI upscaler to mutate the real ceramic lamp SKU, and it destroys both the approved source files and every edit layer by saving an 8-bit Q75 JPEG over the originals. Every downstream print, web hero, and email asset inherits baked-in product distortion, artifacts, and generation loss.

---

### Pipeline Flaws (Ranked Worst-First)

1. **Critical — Running a 4× creative upscaler (denoising `0.55`) over the finished composite**
   - **Why it's #1:** At `0.55` denoise, a creative upscaler effectively re-generates pixels. Running it over the **real ceramic lamp cutout** alters its silhouette, glaze texture, shade weave, hardware, and color—falsifying the actual retail SKU in a print catalog (returns, brand mismatch, legal/accuracy risk).
   - **Compounding damage:** It also drifts already-approved room elements away from stakeholder sign-off, smears the drop shadow, and interprets the pre-applied 35mm grain as real surface detail—turning it into crispy, blotchy AI artifacts.

2. **Critical — Overwriting the original file (zero master / zero recoverability)**
   - Destroys the approved `1024×1024` source drafts and eliminates all layers, masks, adjustment stacks, and Smart Objects. You cannot reposition a lamp, swap a SKU, adjust a color cast for press, re-crop for a banner, or trace/reproduce edits without starting over.

3. **Critical — Using an 8-bit lossy JPEG (Quality 75) as the master for all derivatives**
   - Bakes in 8×8 DCT blocking, ringing/mosquito noise around crisp ceramic edges, chroma subsampling (typically 4:2:0), and 8-bit tonal banding in smooth walls and soft shadows—*before* resizing and re-compressing again for web hero, email, and print (compounding generation loss).

4. **High — Compositing the lamp onto a `1024×1024` plate before upscaling**
   - Forces the high-resolution studio lamp cutout down to `1024 px` (throwing away real optical detail and crisp masking) only to synthesize fake detail back later during upscaling.

5. **High — Color-grading and adding 35mm film grain *before* compositing (and before upscaling)**
   - **Cutout mismatch:** Because the room is already graded and grained before placement, the clean lamp cutout misses the matching color cast, black level, and grain structure—making it look pasted on.
   - **Grain corruption:** Adding grain before upscaling feeds random noise into the upscaler (see #1).
   - **Locked-in grain:** Baking heavy grain permanently into the base image hurts web/email compression (noisy files bloat or turn muddy) and cannot be adjusted for coated vs. uncoated catalog paper stock.

6. **Medium-High — Using a generic "soft drop shadow" instead of physically grounded shadows**
   - A uniform floating drop shadow breaks realism in a 3D lifestyle room. A lamp on a table or floor needs perspective/scale alignment, a tight contact shadow, a directional cast shadow matching the room's key light, ambient occlusion, and subtle bounce/light wrap.

7. **Medium-High — Skipping channel-specific color management, sizing/bleed, and output prep**
   - Resizing directly out of one unmanaged/sRGB Q75 JPEG skips **CMYK ICC conversion, soft-proofing, and ink-limit checks** for print (unpredictable color shifts and crushed shadows on press), skips per-channel sharpening and grain control, and ignores modern web/email formats and weight targets.
   - **Resolution/crop math risk:** A `4096×4096` square at 300 PPI is **13.65" × 13.65"**. That clears a single full-bleed US Letter page (`8.75" × 11.25"` with `0.125"` bleed → `2625×3375 px`, ~364 PPI after a ~22% horizontal crop), **but falls short for a 2-page spread** (`17.25" × 11.25"` → needs `5175×3375 px`; a square crop only delivers ~237 PPI) and loses ~44% vertically on a `16:9` web hero crop.

8. **Medium — Missing cross-set consistency and physical-SKU QA gates**
   - Grading each room standalone before compositing doesn't guarantee a cohesive 12-photo set once mixed with studio lamp lighting, and without a calibrated comparison to the physical ceramic sample, creative grading can quietly push product color off-SKU.

---

### Exact Corrected Order of Operations

1. **Archive originals as read-only inputs**
   - Copy all 12 approved `1024×1024` drafts (plus any prompt/seed/provenance metadata) and the native high-resolution ceramic lamp cutouts into a locked `01_SOURCE` folder. Never overwrite these files.

2. **Plan target aspect ratios, safe zones, and print bleed first**
   - Confirm whether any hero image needs a 2-page spread (`5175×3375 px` @ 300 PPI with `0.125"` bleed) or wide `16:9` web hero crop.
   - If a square `1024×1024` draft cannot crop cleanly to the widest/tallest deliverable with the lamp inside a shared safe zone, **outpaint/extend the background plate** before upscaling.

3. **Upscale the *background room plates only***
   - Run upscaling **without** the lamp cutout, **without** film grain, and **without** creative color grading.
   - Use a faithful, structure-preserving super-resolution upscaler (or a diffusion upscaler at **low denoising, ~`0.15–0.30`**, not `0.55`) to reach the final canvas size required by the largest deliverable (`4096×4096` minimum, or larger if needed for spreads).

4. **Check upscaled plates for drift against approved drafts**
   - Toggle each upscaled plate against its original `1024×1024` approved draft to confirm furniture, architecture, props, and lighting didn't shift. Clean up minor AI glitches/artifacts on a separate retouch layer.

5. **Open a 16-bit working master & neutralize the 12 plates**
   - Work in a **16-bit** wide-gamut RGB working space (e.g., Adobe RGB or Display P3; moving 8-bit AI drafts into 16-bit doesn't invent dynamic range, but prevents rounding errors and banding across later edits, gradients, and conversions).
   - Balance baseline exposure, white balance, and black/white points across all 12 rooms so the set starts from a consistent baseline.

6. **Place the native high-resolution ceramic lamp cutout non-destructively**
   - Import the lamp as a **Smart Object / linked layer** at full native studio resolution (no creative AI upscaling on the SKU; if slightly undersized, use only gentle non-generative scaling).
   - Refine mask edges, clean fringes/halos, match camera angle/scale/perspective, and match slight depth-of-field blur to the surface plane where it sits.

7. **Build physically grounded light and shadow integration**
   - Replace the generic drop shadow with separate non-destructive layers:
     - Tight **contact shadow** right under the base.
     - Directional **cast shadow** matching the room's key light angle, softness/falloff, and ambient shadow hue (never pure `#000000`).
     - Soft **ambient occlusion** and subtle **surface reflection / bounce / edge light wrap** where the lamp interacts with nearby walls, windows, or tabletops (plus practical glow only if the lamp is switched on).

8. **Color-match the lamp cutout to the room**
   - Use clipped adjustment layers on the lamp (exposure, color temperature, curves, contrast) so it feels physically photographed inside that specific room—checking that real glaze hues remain faithful.

9. **Apply the unified set color grade *above* the composite**
   - Add a shared adjustment stack or LUT on top of **room + shadows + lamp** across all 12 masters so the whole campaign shares one cohesive fall palette.
   - Add subtle masked SKU protection (e.g., Hue/Sat or selective color tweak / lowered opacity mask) if the global grade pushes the ceramic lamp away from its real-life color.

10. **Add 35mm film grain *last* on a live, toggleable layer**
    - Place resolution-matched grain on its own non-destructive layer at the top of the stack (e.g., 50% gray Overlay/Soft Light layer or editable smart noise filter) so grain spans both the room and the lamp uniformly—and can be dialed down or toggled off per output channel.

11. **Run a 12-image contact-sheet QA and SKU check**
    - View all 12 composites side by side to verify unified mood, contrast, and shadow density.
    - Inspect at 100–200% for mask halos, shadow gaps, and residual AI artifacts.
    - Verify ceramic lamp color against the **physical product sample** (or calibrated studio reference) on a calibrated monitor.

12. **Save the versioned lossless layered master**
    - Save to `02_MASTERS` as a **16-bit layered PSD/PSB or layered TIFF** (lossless, embedded working-space ICC profile, live Smart Objects/masks/grade/grain layers, versioned filenames). Keep originals untouched.

13. **Export channel-specific derivatives directly from the master** (never from a JPEG)

| Output | Color / Bit Depth | Resolution & Crop | Grain & Sharpening | Format & Delivery Notes |
| --- | --- | --- | --- | --- |
| **Layered Master** | 16-bit Adobe RGB or Display P3 (embedded ICC) | Full native master canvas (covers largest print trim + bleed) | Live, editable grain layer; no output sharpening | Versioned layered **PSD/PSB** or **TIFF** (lossless) |
| **Print Catalog** | Soft-proof first, then convert to printer's exact **CMYK ICC profile** (verify TAC/ink limit) | **300 PPI** at final trim + **0.125" bleed** (crop from master) | Grain tuned for stock (lighter on uncoated, adjusted for coated); mild halftone output sharpening | **TIFF (LZW/ZIP)** or **PDF/X-4** per printer spec; order a **contract/hard proof** before press |
| **Web Hero** | **8-bit sRGB** (embedded ICC) | Exact responsive widths (e.g., 1×/2× `srcset` cropped to hero ratio; never serve raw 4096 px) | Grain reduced/off so lossy compression stays clean; light screen sharpening | **AVIF / WebP** primary + **JPEG fallback (Q80–85)**; strip bloat EXIF, keep required rights/IPTC |
| **Email** | **8-bit sRGB** (embedded ICC) | Exact display width at 2× Retina (typically ~**1200–1320 px** wide for a 600–660 px layout) | Grain minimal/off to prevent noisy gradients and oversized files; light screen sharpening | Optimized **JPEG (Q75–82)** targeting email weight budgets (commonly <150–250 KB/image) |

> **Optional ops check:** Preserve internal AI-generation provenance (drafts, prompts, seeds, edit history) alongside your archive to cover any internal brand, legal, or marketplace AI-disclosure policy.
