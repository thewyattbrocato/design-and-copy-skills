All three issues were likely masked on the `#F3F4F6` product cards because white fringes, grey-and-white checkerboards, and milky white plastic blend into a light neutral surface. Dropping them onto `#14171A` exposes every alpha and RGB-contamination defect at once.

---

### 1. Root-Cause Diagnosis

#### A. Jagged 2px bright white halo (trail shoes — laces & sole)
Two defects are compounding along the boundary:
- **White matte / color contamination (the halo):** The cutouts were captured or rendered against a white studio backdrop. Edge pixels along anti-aliased rubber soles, fabric mesh, and laces still store blended foreground + white RGB values:
  $$C_{\text{obs}} = \alpha C_{\text{fg}} + (1 - \alpha) C_{\text{bg}}$$
  When placed over `#14171A` with straight alpha, that leftover white component glows brightly around the perimeter. The same white halo also appears if an image was resized or downsampled while transparent pixels contained `(255, 255, 255, 0)` using **non-premultiplied interpolation** (which bleeds transparent white into neighboring edge pixels).
- **Hard/binary masking or under-choked mask (the jagged 2px ring):** A stair-stepped 2px lip points to a hard threshold, magic-wand/color-key selection with anti-aliasing disabled, or export through **indexed PNG-8 with 1-bit binary transparency**. Automated keyers struggle on shoes because white laces and midsoles are close in luminance to the white backdrop—either eating into the shoe or stopping 1–2px too far out.

#### B. Baked grey-and-white checkerboard (two backpacks)
- **No transparency plane exists at all:** The files are almost certainly **24-bit RGB (PNG color type 2)**—or **32-bit RGBA where every pixel has `alpha = 255`**. The grey-and-white grid is literally painted into the RGB pixels.
- **Why this happens:**
  1. **Generative image model output** prompted for a "transparent background": raster generators output opaque RGB images and hallucinate the familiar editor checkerboard pattern they learned from preview screenshots.
  2. **Preview capture / copy-paste:** Someone saved a screenshot, copied from an app/browser preview showing the transparency grid, or exported through a flattened intermediate format (JPEG/opaque PNG) before re-saving as `.png`.
- Note: Checking the `.png` extension—or even confirming "it's RGBA"—will **not** catch an all-opaque (`alpha = 255`) file.

#### C. Flat, milky clear cap with chopped-off hard edges (water bottle)
Two separate failures hit translucent plastic:
- **Un-decontaminated background trapped at high alpha (flat & milky):** Clear plastic transmits the studio background through the cap. Standard opaque-object cutout tools treat the cap as solid foreground (`alpha = 255`, or near it) without unmixing the bright backdrop color—locking a layer of opaque white haze into the RGB buffer. Over `#14171A`, it looks cloudy instead of letting the charcoal banner read through.
- **Clipped/quantized alpha (chopped-off hard edges):** Intermediate alpha values (`1–254`) were crushed to `0` or `255` (via mask contrast/levels curves, aggressive segmentation cutoffs, or 1-bit/low-bit transparency export). Smooth gradients across rounded rims, threads, and specular falloff snapped into hard stair-stepped cutoffs.

---

### 2. How to Catch These Before Handoff

#### A. Mandatory Visual QA Proof Sheet
Before accepting any batch, require a single contact sheet rendering **every** cutout over four backgrounds, inspected at **100%** and **200–400% zoom** on laces, zipper pulls, mesh, soles, and clear caps:
1. **`#14171A` (charcoal hero target):** immediately exposes white halos, milky caps, and baked checkerboards.
2. **`#F3F4F6` (light card target):** exposes dark fringes, clipped white laces, and missing specular edges.
3. **High-chroma key color (e.g., `#FF00FF` or `#00C853`):** reveals *both* light and dark semi-transparent fringes and stray dust pixels outside the silhouette.
4. **Non-matching tinted checkerboard (e.g., teal/slate 16px tiles):** makes a baked grey-and-white grid jump out immediately because it won't align with the real viewer grid.

#### B. Automated Pre-Handoff Validation Checks
Run these programmatically (e.g., Python `Pillow`/`NumPy` or ImageMagick) as a delivery gate on the PNG folder:

| Check | What to Measure | Fail Condition / Flag | Catches |
| :--- | :--- | :--- | :--- |
| **Color type & bit depth** | PNG IHDR mode | Not `RGBA` (PNG color type 6, 8-bit or 16-bit/ch); reject RGB (type 2), indexed PNG-8 (type 3), or renamed JPEG | No alpha channel, binary/quantized PNG-8 transparency |
| **Real alpha presence** | `alpha.min()` & fraction of `alpha == 0` | `alpha.min() > 0`, or `< 5%` (or `> 99%`) of canvas is `alpha == 0` | All-255 opaque RGBA, baked checkerboard, blank/empty exports |
| **Border transparency** | Outer 2px border & 4 corner patches | Corners or majority of border have `alpha > 0` | Flattened images, baked checkerboards, accidental background fill |
| **Baked checkerboard scan** | Inside opaque border/background regions (`alpha == 255`): alternating two-tone neutral RGB blocks | High periodic contrast (e.g., repeating neutral grey ~`#CCCCCC` / `#FFFFFF` squares at fixed tile pitch) | Baked checkerboards even if surrounded by a trimmed transparent margin |
| **Edge alpha continuity** | Ratio of mid-alpha (`1 ≤ α ≤ 254`) pixels within the silhouette edge band | Near `0%` intermediate alpha along the contour | Hard-thresholded masks, aliased/jagged cutouts, 1-bit `tRNS` |
| **Translucent SKU interior alpha** | For `_translucent` tagged assets: distribution of `10 ≤ α ≤ 240` inside the object interior (not just 1px border) | Interior is nearly 100% `α = 255` or `α = 0` | Flat/milky or clipped clear plastic/glass |
| **Halo / fringe spike** | Mean luminance of semi-transparent ring (`1 ≤ α ≤ 220`) vs. adjacent interior (`α = 255`, eroded 2–4px) | Semi-transparent ring significantly brighter than adjacent interior (white fringe) or darker (black fringe) beyond tolerance | 2px white matte halo around dark soles/uppers (review manually when interior itself is white) |
| **Stray dust / hidden white** | Disconnected components with low alpha (`1 ≤ α ≤ 15`) outside main mask; dominant RGB in `α = 0` | Stray low-alpha islands far from product; uniform `(255, 255, 255, 0)` fill on non-white objects | Leftover masking dust; white-bleed risk during scaling |
| **Color profile & framing** | ICC / `sRGB` chunk; bounding-box touch check | Missing/CMYK/Adobe RGB profile; opaque pixels unexpectedly touching canvas edge | Color shifts on web cards; clipped rims/laces |

> Tip: Keep the halo luminance check as a **flagged manual review** rather than a hard auto-reject on white sneakers so legitimate white midsoles don't trigger false positives.

#### C. Intake Policy Guardrail
- Never accept screenshots, saved web thumbnails, or raw generative-AI outputs as final cutouts. Require **original layered source files** (PSD/TIFF with editable masks) or clean studio captures alongside the exported PNGs.

---

### 3. Cleanup Rules by Failure Mode

#### A. Trail Shoes (white halo / jagged 2px edge)
- **Preferred — re-extract from high-res master/photo:**
  - Use a smooth, anti-aliased **pen/vector path** along crisp rubber soles and midsoles, combined with soft **alpha matting** for textured mesh, eyelets, and frayed laces.
  - Perform **color decontamination in linear RGB** along the edge band (solving for foreground color: $C_{\text{fg}} = \operatorname{clamp}((C_{\text{obs}} - (1 - \alpha)C_{\text{bg}}) / \alpha, 0, 1)$, clamping/damping where $\alpha < 0.05$ to avoid amplifying noise).
  - **Protect white laces and outsoles:** apply decontamination and defringing strictly to the **masked outer contour band**, never globally across the shoe (global "remove white" will turn white laces grey or translucent).
  - Do **not** fix a halo simply by choking the mask 2px inward—over-choking clips rubber tread geometry and leaves soft corners looking melted. Only apply a gentle `0.3–1.0px` inward contraction if the true edge clearly sits inside the white fringe.
- **Fallback (only if original masters are lost — lossy rescue):**
  - Gently soften stair-stepped binary alpha (`0.5–0.8px` anti-aliasing feather, tuned with a smooth curve—never a hard threshold), run contour-restricted matte removal/defringing, and verify laces and tread texture at 200% zoom on both `#14171A` and `#F3F4F6`.

#### B. Backpacks (baked checkerboard)
- **Reject and re-source.** Do **not** ship a magic-wand or color-key rescue of a checkerboard-baked pack as production imagery. Neutral grey and white tiles contaminate mesh pockets, dark fabric weave, webbing shadows, and metal buckles, leaving blotchy holes and scalloped straps.
- **Correct fix:** Re-export from the original layered master with background layers hidden, or re-shoot/re-extract from a clean solid-background master. If using generative imagery, prompt for a **solid uniform studio background** (never ask the model for "transparent background" or "no background") and run proper alpha extraction afterward.

#### C. Water Bottle (milky translucent cap with chopped edges)
- **Re-build transparency with continuous 8-bit alpha, separating optics from opaque body:**
  - Keep opaque bottle body, logos, and matte seals at `α = 255`.
  - Split clear/translucent plastic behavior into:
    - **Transmission / clear wall:** low alpha (roughly `10%–30%`, `α ≈ 25–75`) carrying decontaminated tint color so `#14171A` shows cleanly through the cap.
    - **Thicker ridges, threads, and rims:** mid alpha (`35%–70%`) to hold silhouette and refractive depth.
    - **Specular highlights / glossy glints:** bright neutral pixels at higher opacity (`70%–100%`) so the cap still catches light and looks three-dimensional on both `#14171A` and `#F3F4F6`.
  - If shooting in-house, capturing clear items on **both a white and a black/dark-grey sweep** enables true two-background difference matting; otherwise composite a separate tint/refraction pass and specular highlight pass in a layered PSD/TIFF before exporting.
- **Dark vs. light trade-off:** A single PNG with bright white speculars balanced for `#14171A` can read slightly faint on `#F3F4F6` (and vice versa). If one PNG looks compromised on either card, deliver a dedicated dark-hero variant rather than baking milky studio fill into the shared cutout.

---

### 4. Concrete RGBA Cutout Export Specification

1. **Format & Bit Depth:** PNG color type 6 (**Truecolor + Alpha, 32-bit RGBA**, 8 bits per channel = 256 alpha levels). Disallow PNG-8 / indexed palettes (especially 1-bit `tRNS`), 24-bit RGB PNG, JPEG, and SVG-wrapped bitmaps.
2. **Alpha Semantics:** **Straight (unassociated) alpha**, per the PNG specification—never store premultiplied RGB values in the PNG. Maintain smooth continuous 8-bit alpha (`0–255`) with zero hard thresholding.
3. **Resizing & Hidden RGB (`alpha = 0`) Hygiene:**
   - **All resizing must happen with premultiplied alpha in linear light** (multiply RGB by `α`, resample, then un-premultiply back to straight alpha) so downscaled thumbnails never develop light or dark halos.
   - Do **not** fill transparent pixels (`alpha = 0`) with `(255, 255, 255, 0)`. Instead, **dilate/bleed the nearest opaque foreground edge color outward by 4–8px** into `alpha = 0` pixels so GPU textures, CSS scaling, and naive mipmap filters never bleed white or black into edges.
4. **Color Space & Metadata:** Convert to **sRGB IEC61966-2.1** and embed the `sRGB` chunk/ICC profile. Strip unnecessary camera EXIF/XMP metadata while keeping the color profile intact.
5. **Optimization Guardrails:**
   - Use **lossless** optimization only (`oxipng`, `optipng`, etc.). **Ban lossy PNG quantizers** (e.g., default `pngquant` or TinyPNG) on master cutouts—palette reduction creates banding on clear caps and destroys fine lace edges.
   - Disable indexed-mode auto-downgrading and do **not** run dirty-alpha-clearing flags (such as `oxipng --alpha`) if your storefront relies on dilated edge-color bleed in `alpha = 0` pixels.
6. **Framing, Shadows & Backgrounds:**
   - Crop cleanly with consistent transparent safe padding (e.g., **4–8%** margin or standardized SKU canvas ratios) so no anti-aliased edge, lace, or cap rim touches the canvas edge.
   - No background fill, no checkerboard, and **no baked drop shadows or white glow** (apply drop shadows in CSS or deliver as a separate shadow asset so `#14171A` banners stay clean).
7. **Resolution & Deliverables:**
   - Export at **2× the largest rendered display size** (never upscaled).
   - Naming convention: `sku_view_cutout_rgba_vN.png` (tag clear/glass SKUs with `_translucent` so automated QA checks interior mid-alpha).
   - Handoff bundle: final RGBA PNGs + layered editable masters (PSD/TIFF with non-destructive masks) + QA proof sheet over `#14171A`, `#F3F4F6`, `#FF00FF`, and a tinted checkerboard.
8. **Storefront CDN Check (Downstream):** If your CDN auto-converts PNGs to WebP or AVIF, enforce **lossless alpha** (or WebP `alpha_quality` 90–100, never JPEG fallback on cutouts) and re-check the served hero image on `#14171A`—lossy re-encoding or white-fill resize proxies can reintroduce halos after clean handoff.
