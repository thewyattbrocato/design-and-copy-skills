### Pipeline Flaws, Ranked Worst-First

1. **Destructive overwrite + lossy 8-bit JPEG q75 "master" (Step 4)** — *Worst because it is irreversible and damages every output.*
   Saving over the approved `1024×1024` draft permanently destroys the source file (no rollback for art-direction changes, reprints, or re-upscaling). Using an 8-bit JPEG at quality 75 as the intermediate master bakes in permanent DCT compression blocking, chroma subsampling, and 8-bit quantization *before* resizing and RGB→CMYK conversion—causing shadow/wall banding in print and compounding generational loss across web, email, and print copies.

2. **Running a 4× creative upscaler (denoising `0.55`) over the finished composite (Step 3)** — *Worst for product integrity and legal/catalog accuracy.*
   At `0.55` denoise, a creative upscaler actively re-synthesizes pixels. Running it over the finished composite lets the model hallucinate changes to the **real ceramic lamp SKU** (silhouette, glaze finish, shade weave, hardware, color accuracy), distorts cutout edges and shadows, and turns Step 1's film grain into blotchy, stippled artifacts.

3. **Adding 35mm film grain *before* compositing, upscaling, and export (Step 1)**
   - **Feeds noise to the upscaler:** The denoiser in Step 3 either smears the grain into mush or interprets grain speckles as real surface detail and amplifies them.
   - **Breaks composite cohesion:** The lamp added in Step 2 has no grain, so it looks clinically pasted onto an analog-textured room.
   - **Bakes medium-specific noise into the master:** Print halftones, Retina web displays, and compressed email banners all react differently to grain (email compression turns heavy grain into blocky artifacts and bloated file sizes).

4. **Color-grading the raw room *before* compositing the lamp (Steps 1 → 2)**
   Grading the room first leaves the ungraded ceramic lamp with mismatched white balance, black point, and color cast—defeating the goal of a cohesive set. Pushing heavy color curves on a low-res, low-bit-depth draft also risks clipping and banding before upscaling magnifies them.

5. **Using a single generic "soft drop shadow" (Step 2)**
   A flat drop shadow makes the lamp read as floating or pasted. Realistic integration needs a tight contact shadow (ambient occlusion) at the base, a directional cast shadow matching the room's key light and ambient bounce tint, clean edge defringing/light-wrap, and matching surface reflections or depth-of-field.

6. **Missing aspect-ratio/bleed planning, color management, and resolution checks (Step 4 / omitted steps)**
   Resizing one `1:1` square (`4096×4096`) into a widescreen web hero, email header, and vertical print catalog page causes severe cropping (or cuts off the lamp). Check print math early too: `4096×4096` covers a single `8.5"×11"` page with `0.125"` bleed (`8.75"×11.25"` → needs `2625×3375 px` at 300 PPI; cropped from square that's `3185×4096`, ~364 PPI), **but falls short for a `17"×11"` full-bleed spread** (`17.25"×11.25"` needs `5175×3375 px`; `4096 px` wide is only ~237 PPI). No ICC color management or soft-proofing also risks unexpected RGB→CMYK color shifts at press.

*(Minor omission: no pre-upscale cleanup of raw AI defects—warped trim, extra legs, stray artifacts—so those flaws get scaled up and retouched too late.)*

---

### Exact Corrected Order of Operations

1. **Archive untouched sources (read-only).**
   Place all 12 approved `1024×1024` AI room drafts and the original high-res ceramic lamp cutouts/RAWs into a locked `01_SOURCE` folder. Work strictly from duplicates; never overwrite originals.

2. **Plan aspect ratios and clean the raw room plate (16-bit wide-gamut RGB).**
   - Open a duplicate in **16-bit Adobe RGB (1998)** (or ProPhoto RGB if heavy grading is planned).
   - If any placement needs a wide hero (`16:9`/`21:9`), email banner, or print spread, **outpaint/extend** the `1024×1024` room now so final crops keep comfortable margins and pixel density.
   - Fix obvious AI geometry flaws (warped molding, bad furniture legs, odd clutter where the lamp will sit) before scaling.

3. **Upscale the *background room only*—faithfully.**
   - Run a **structure-preserving/faithful upscaler** (or a creative upscaler at much lower denoise, ~`0.15–0.30`, not `0.55`) on the empty room plate to meet or exceed your largest deliverable at 300 PPI including bleed (`≥4096 px` for square/single-page portrait; `≥5175 px` wide for a full-bleed spread).
   - Spot-check and clean any upscaler artifacts (straight lines, repeating textures, smeared edges) before placing the product.
   - **Never run a generative/creative upscaler on the real ceramic lamp.**

4. **Composite the native-resolution ceramic lamp cutout non-destructively.**
   - Place the ungraded, full-res lamp cutout as a **linked/embedded Smart Object** (if slightly smaller than needed, use standard conservative resampling—never generative denoising).
   - Match perspective, scale, and focal-plane sharpness to the room.
   - Build grounded lighting instead of a single drop shadow: clean edges/subtle light-wrap, tight **contact shadow (ambient occlusion)** at the base, **directional cast shadow** matching the room's primary light source and shadow tint, and any surface reflections/glaze spill.
   - **Local match only:** Use clipped adjustment layers on the lamp to match exposure, white balance, black point, and contrast to the ungraded room—without altering the SKU's true color.

5. **Apply the global fall color grade across the *unified* composite.**
   - Add non-destructive 16-bit grade layers (curves, color balance, split toning/LUT) **above** the room + lamp + shadows so the entire scene shifts together.
   - Use gentle selective masks/HSL limits on the lamp if needed so a warm fall grade doesn't misrepresent the real glaze or shade color sold in the catalog.
   - Review all 12 images side-by-side on a calibrated display for set cohesion.

6. **Save a clean, un-grained layered 16-bit Master.**
   - Save in a separate `02_MASTERS` folder as a **16-bit layered `.PSD`/`.PSB` or layered `.TIFF`** with the working RGB ICC profile embedded.
   - Keep **35mm film grain out of the baked master** (leave it off or as a disabled toggle layer) so every channel gets the right grain level—or none—without fighting baked noise during future edits or reprints.

7. **Export each deliverable independently from a duplicate of the 16-bit Master.**
   For every channel, follow: **duplicate master → crop (with bleed if print) → resize to exact final pixels → color-convert/soft-proof → output sharpen *image detail* → apply uniform, medium-tuned 35mm grain *last* (so sharpening doesn't crunch the grain) → export**:
   - **Print catalog:** Soft-proof using the printer's exact CMYK ICC profile (e.g., GRACoL/SWOP/FOGRA39), adjust out-of-gamut colors/total ink limits, flatten and convert to **8-bit CMYK**, sharpen for paper stock (coated vs. uncoated), apply restrained uniform grain only if approved on a contract/press proof, and export **LZW/ZIP TIFF or PDF/X-4** with bleed and embedded profile.
   - **Web hero:** Convert to **8-bit sRGB** (embedded profile), resize to exact hero size (plus `2×` Retina), apply screen output sharpening, add subtle uniform film grain (light enough to avoid compression blocking), and export **AVIF/WebP** (with a high-quality JPEG fallback, e.g., q82–88).
   - **Email:** Convert to **8-bit sRGB** (embedded profile), resize to exact email display width (`2×`, typically `1200–1320 px` wide for a `600–660 px` template), apply light screen sharpening, **reduce sharply or omit film grain** (heavy compression makes grain muddy and inflates file size), and export optimized JPEG (typically q75–85 tuned to your payload budget)—fresh from the master, never from the web hero JPEG.
