### Pipeline Flaws (Ranked Worst-First)

1. **Overwriting the source file with an 8-bit JPEG Q75 and deriving every channel from it (Step 4)** — *Irreversible / destroys ops & all outputs*
   - Permanently deletes the approved raw AI generation (zero backup, zero edit history, broken AI-provenance record).
   - Flattens every layer, mask, cutout, shadow, and grade—so any art-direction note, SKU swap, or press color fix forces a full rebuild.
   - Quality 75 applies aggressive DCT compression and 4:2:0 chroma subsampling, baking blocking into smooth walls/shadows and ringing around ceramic edges. Resizing print, web hero, and email copies *from that JPEG* locks in generational loss everywhere.
   - Ships an RGB JPEG to print instead of a color-managed CMYK print file (TIFF or PDF/X-4 via the printer's ICC profile).

2. **Running a 4x creative upscaler at `0.55` denoising over the finished composite (Step 3)** — *Corrupts the real product SKU & invalidates approval*
   - `0.55` denoising heavily re-synthesizes pixels rather than faithfully enlarging them. Running it over the ceramic lamp mutates silhouette, glaze pattern, hardware/cord, texture, proportions, and color—creating a catalog-accuracy and return-rate problem.
   - It also risks drifting the approved room's furniture, decor, and lighting away from what leadership signed off on.

3. **Compositing the lamp onto a `1024×1024` draft before upscaling (Step 2 before Step 3)** — *Throws away real photographic resolution*
   - Placing a high-resolution studio cutout into a 1024px canvas downsamples genuine ceramic glaze detail and crisp edges, then forces an upscaler to guess them back.

4. **Color-grading before compositing the lamp (Step 1 before Step 2)** — *Breaks scene cohesion*
   - Because the lamp enters after the grade, it misses the room's white balance, contrast curve, and shadow/highlight roll-off—making it read instantly as a pasted cutout. *(Conversely, a heavy warm fall grade applied blindly later can skew the lamp's real SKU glaze color, so global grading needs SKU protection checks.)*

5. **Adding 35mm film grain before upscaling and before compositing (Step 1)** — *Turns texture into mush/digital noise and excludes the lamp*
   - A `0.55` denoising upscaler strips grain unevenly or hallucinates blotchy, wormy artifacts. Even with a faithful upscaler, grain drawn at 1024px scales 4× into coarse noise at 4096px.
   - Applying it before Step 2 leaves the lamp suspiciously cleaner than the room behind it.
   - One baked-in grain pass also doesn't suit every channel: heavy grain bloats web/email compression and can fight halftone dot gain in offset print.

6. **Relying only on a generic "soft drop shadow" (Step 2)** — *Makes a heavy ceramic lamp look floating*
   - A uniform soft drop shadow ignores both surface contact and the room's actual key light direction, temperature, and hardness.
   - It also skips perspective/scale matching, clean de-fringed edges, ambient bounce/table color spill, specular reflections, depth-of-field match, and practical light spill (if the lamp is switched on).

7. **8-bit, single-ratio (`4096×4096`), unmanaged color workflow for both print and web (Systemic)** — *Banding, bad crops, and under-res spreads*
   - **Bit depth:** Grading/compositing in 8-bit causes visible banding in smooth walls, lampshades, and shadow gradients.
   - **Aspect ratio & resolution:** `4096×4096` is a `1:1` square (`13.65"×13.65"` at 300 PPI). Print catalogs are typically portrait (e.g., `8.75"×11.25"` with 0.125" bleed = `2625×3375 px`) or wide spreads (`17.25"×11.25"` = `5175×3375 px` — *wider than 4096 px*, dropping to ~237 PPI). Cropping a square to a `16:9` web hero discards ~44% of the frame vertically (`2304 px` tall), and `21:9` discards ~57%.
   - **Color space:** Working/exporting unmanaged RGB risks washed-out or shifted press color and clipped shadows during CMYK conversion.

---

### Exact Corrected Order of Operations (Per Image, ×12)

1. **Archive untouched originals (read-only)**
   - Lock all 12 approved `1024×1024` raw AI room drafts (plus generation metadata/prompts/seeds if tracked) and all raw high-res ceramic lamp studio cutouts in a separate `/01_RAW_SOURCE/` folder. Never save over them.

2. **Lock target aspect ratios & framing before upscaling**
   - Confirm catalog trim sizes + bleed (e.g., `0.125"`) and web/email aspect ratios (`16:9` / `21:9` / portrait / square).
   - If any layout needs wider/taller framing than `1:1` (or wider than `4096 px` at 300 PPI for a spread), outpaint/extend the **room plate only** now so you don't run out of canvas later.

3. **QC and clean the AI room plate at draft stage**
   - Check for AI defects that become glaring at 300 PPI print (warped trim/chair legs, impossible shadows, bad outlets/cords, broken reflections, odd light directions). Fix them on the room plate before investing in upscaling and compositing.

4. **Upscale the *room plate only* (non-destructively)**
   - Save a new **16-bit** working copy in a wide RGB working space (e.g., **Adobe RGB 1998** for a print + web pipeline) — *not* 8-bit sRGB JPEG.
   - Upscale to at least the largest required pixel dimension + bleed at 300 PPI (e.g., `≥4096×4096` for square/single-page, `≥5175 px` wide for a full 2-page US Letter spread).
   - Use a **faithful/detail-preserving upscaler** (if diffusion-based, keep denoising low: **`0.15–0.30` max**, never `0.55`). Compare side-by-side against the approved `1024×1024` to confirm no layout/style drift; spot-clean artifacts at 100% zoom.

5. **Build the 16-bit layered working master (`PSD`/`PSB` or layered `TIFF`)**
   - Place the upscaled room plate on the base layer. All retouching, compositing, grading, and cleanup happen in non-destructive layers/masks/Smart Objects.

6. **Place and physically integrate the *native high-res* ceramic lamp cutout**
   - Import the real studio cutout as a **Smart Object** — **never** run it through a creative/generative upscaler.
   - Match scale, camera angle/horizon, perspective, edge softness/depth-of-field, and de-fringe the mask at 100–200% zoom.
   - Replace the single "soft drop shadow" with layered physical lighting:
     - **Contact shadow:** tight, dark ambient occlusion directly under the base.
     - **Cast shadow:** matched to the room's key light direction, softness, and color temperature (not flat gray/black).
     - **Environment integration:** subtle table/wall bounce color spill, specular reflections, and practical glow/falloff if the lamp is lit.

7. **Local-match the lamp to the room (protecting SKU accuracy)**
   - Use clipped non-destructive adjustment layers (white balance, black/white points, exposure, saturation) so the lamp sits naturally in the room's lighting—while keeping the unedited studio product photo open side-by-side so the true ceramic glaze color isn't misrepresented.

8. **Apply the unifying global color grade across the whole composite**
   - Stack non-destructive 16-bit adjustment layers/LUTs *above* both room and lamp so the entire image shares one cohesive fall palette.
   - Mask back/dial down hue shifts on the lamp if the mood grade pulls the glaze off-color.
   - Review all 12 images side-by-side as a contact sheet (and inspect smooth wall/shadow gradients for banding) to lock set consistency.

9. **Save the clean, grain-free 16-bit layered Master**
   - Save versioned masters (e.g., `LH_Fall26_Room01_Lamp_Master_v01.psb` or layered `.tif`) in `/02_MASTERS/` with **no baked-in grain** and **no final channel crop**.

10. **Export each deliverable independently from the Master** *(never from another JPEG)*
    - For **each** target, duplicate/export from the master in this exact sub-order: **crop/bleed → resize to exact final pixels → channel-tuned film grain (non-destructive, pixel-accurate scale) → output sharpening → color profile conversion → save**.
    - **Print Catalog:** Soft-proof with the printer's exact CMYK ICC profile (e.g., GRACoL / SWOP / FOGRA), check out-of-gamut colors & total ink limit, nudge non-destructively if needed, test/dial back grain for halftone dot gain, sharpen for paper stock (coated vs. uncoated), and export **300 PPI CMYK TIFF (uncompressed/LZW)** or place into InDesign and export **PDF/X-4** with bleed.
    - **Web Hero:** Crop/frame to target wide ratio, resize to responsive breakpoints (e.g., 1×/2× widths—don't ship 4096px), subtle grain tuned so compression stays clean, sharpen for screen, convert to **sRGB with embedded ICC**, export **WebP/AVIF** (plus progressive JPEG fallback at **Q80–85** if needed).
    - **Email:** Crop to email slot, resize to **`1200–1280 px` wide** (@2x for a `600–640 px` container), use minimal or zero grain (heavy grain spikes file size and turns muddy under compression), light screen sharpening, convert to **sRGB with embedded ICC**, export **JPEG Q78–85** checked for target file weight (typically `≤150–200 KB`).

11. **Final cross-channel QA**
    - Inspect all 12 sets for: SKU accuracy against the physical/studio lamp, 100% zoom on cutout edges & contact shadows, banding on walls/gradients, CMYK soft-proof match, email/web file weights, and any required AI-disclosure/provenance metadata.
