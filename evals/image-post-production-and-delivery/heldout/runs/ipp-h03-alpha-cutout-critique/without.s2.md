On light grey (`#F3F4F6`), white edge bleed, bright matte residue, and flat milkiness blend right into the card background. Dropping the same assets onto dark charcoal (`#14171A`) exposes every flaw in alpha coverage and edge RGB values immediately.

| Failure | Likely Pixel / Channel State | Why `#14171A` Exposed It | Fix or Replace? |
| :--- | :--- | :--- | :--- |
| **Trail shoes: jagged 2px bright white halo** | Opaque white rim (`A = 255`) or un-decontaminated semi-transparent pixels (`0 < A < 255`) still holding `#FFFFFF` RGB; often paired with hard/1-bit masking | White residue disappears into `#F3F4F6` but glows sharply against `#14171A` | **Re-export / fix** from master (careful on thin laces) |
| **2 backpacks: baked grey/white checkerboard** | Opaque RGB image (`RGB` color type `2`, or `RGBA` with `A = 255` everywhere); grid drawn into color pixels | Checkerboard sits directly in the image frame with zero transparency | **Reject & regenerate / re-export** from source |
| **Water bottle: flat, milky cap + chopped edges** | Translucent region clipped to hard binary alpha (`0`/`255`), trapping white/grey studio background inside RGB | Solidified light backdrop turns clear plastic chalky; clipped low-alpha rim disappears abruptly | **Reject & re-extract / re-render** with soft alpha matting (or dark-matched variant) |

---

### 1. Root-Cause Diagnosis

#### A. Jagged 2px bright white halo (trail shoes)
Two stacked issues usually produce *both* the brightness and the jaggedness:
1. **Un-decontaminated white matte (color bleed):** Straight-alpha compositing follows $C_{\text{out}} = C_{\text{fg}}\alpha + C_{\text{bg}}(1 - \alpha)$. When a shoe is shot or generated on `#FFFFFF` and masked without removing the background color, edge pixels keep blended bright RGB (`C_obs` instead of `C_fg`). On `#F3F4F6` (luminance ~0.91), that mismatch is invisible; on `#14171A` (luminance ~0.01), those edge pixels render far brighter than both the shoe and the banner.
2. **Hard/thresholded mask or JPEG-to-cutout ringing (the "jagged 2px" width):**
   - A binary alpha mask (hard threshold `0/255`, un-antialiased selection, or **PNG-8 / indexed `tRNS`** 1-bit transparency) snaps semi-transparent pixels to hard stair-steps, leaving 1–2px of *fully opaque* white pixels clinging to high-frequency geometry like laces and lugged soles.
   - If the source went through JPEG compression before background removal, compression ringing pushes white halos 1–2px outward into dark edges before masking even runs.
   - Secondary cause during delivery: downscaling a straight-alpha PNG with RGB left as `#FFFFFF` in `A = 0` pixels bleeds white back into anti-aliased edges during resizing.

#### B. Baked grey-and-white checkerboard (two backpacks)
- **Fake transparency:** The files are ordinary opaque rasters (either 24-bit RGB `color_type = 2`, or 32-bit RGBA `color_type = 6` with every alpha byte set to `255`) displaying a visual preview pattern instead of an alpha channel.
- **How it happens:** Most commonly, an image-generation model asked for a "transparent background" *paints* the checkerboard convention into RGB because it lacks a native alpha output—or someone screenshotted/saved a flattened web viewer preview instead of exporting from a layered master. Because the file still ends in `.png` (and can even report an RGBA header), surface-level checks miss it.

#### C. Flat, milky water-bottle cap with chopped-off hard edges
- **Binary mask vs. continuous translucency:** Clear or frosted plastic does not have a crisp foreground/background boundary—its body belongs in intermediate alpha values (typically `A = 20–200`). Standard segmentation/auto-cutout tools tuned for opaque products crush low alpha to `0` (chopping off thin rims and reflections) and snap mid-to-high alpha to `255` (turning clear plastic solid).
- **Trapped backdrop color ("milky"):** Even where partial alpha survives, photographing or generating clear plastic over white/light grey leaves that light backdrop baked into the cap's RGB. Placing high-alpha, white-biased RGB onto `#14171A` blocks the charcoal from showing through, reading as opaque chalk instead of translucent plastic.
- **Physical limit of a single PNG:** Real refraction and bright specular highlights behave differently over `#14171A` than over `#F3F4F6`. A single flat straight-alpha layer rarely looks right on both extremes without intentional color separation or surface-matched exports.

---

### 2. How to Catch These Before Handoff

Require **both** a visual proof sheet and an automated pre-flight check before any cutout enters the CMS/storefront.

#### Visual QA Proofing Matrix (Required Per Asset)
Never approve cutouts solely on a checkerboard or on `#F3F4F6`. Auto-generate a single contact sheet per SKU displaying the asset at **100%** (plus a **200–400% zoom crop** on laces, straps, lugs, or clear caps) across five views:

| Proof Tile | What It Catches Immediately |
| :--- | :--- |
| **Northwind Dark Hero (`#14171A`)** | White halos, milky translucency, harsh chopped edges, dirty grey shadows |
| **Northwind Light Card (`#F3F4F6`)** | Dark fringes, over-erased light rims, unintended translucent holes |
| **Pure Black (`#000000`) & Pure White (`#FFFFFF`)** | Worst-case extreme contrast matte bleed on both ends |
| **High-chroma key (`#FF00FF` magenta or `#00FFFF` cyan)** | Baked grey/white checkerboards, lingering neutral background ghosts, thin grey fringes |
| **Alpha channel only (grayscale) + Unmasked RGB (`A = 255`)** | Fake opaque PNGs (solid white alpha rectangle), binary stepped edges (no grey ramp), hard-clipped translucent caps, and un-decontaminated white RGB bleeding past the silhouette |

#### Automated Pre-Flight Gate (Scriptable Before Upload)
Run these checks on every incoming cutout and block ingestion on failures (route borderline halo hits on white-sole SKUs to manual review rather than silent rejection):

| Check | Pass Condition | Failure Caught |
| :--- | :--- | :--- |
| **PNG header & bit depth** | `IHDR color_type == 6` (RGBA), 8-bit/channel, sRGB. Reject `color_type == 2` (RGB) and `3` (indexed PNG-8 / 1-bit `tRNS`). | Binary transparency, stripped alpha, JPEG renamed `.png` |
| **Alpha actually used** | `min(A) <= 5`, `max(A) == 255`, corner/border patches mostly transparent (`mean(A) < 5` unless intentionally edge-cropped), and `< 99%` of pixels at `A == 255`. | Baked checkerboard / fully opaque fake PNGs |
| **Periodic checkerboard check** | No alternating neutral-luminance (low-saturation) square grid in border/opaque-background regions (or check `mean(A[corners]) < 5` — catches full-frame baked grids with near-zero false positives). | Baked checkerboard even if a partial inner crop accidentally passed alpha variance |
| **Edge anti-aliasing** | Very low count of adjacent `A <= 5 ↔ A >= 250` pixel jumps relative to perimeter (require smooth `0 < A < 255` transition ramp). | Jagged binary masks, PNG-8 exports, un-antialiased selections |
| **Outer-ring white halo check** | Flag when semi-transparent edge pixels (`10 <= A <= 245`) or the outer 1–2px opaque rim have low saturation and much higher luminance than pixels 3–6px deeper inside the product. | 2px white matte halos on dark shoes/straps *(whitelist genuinely white soles via quick human review)* |
| **Translucency check (tagged SKUs)** | For SKUs flagged `translucent=true`, verify meaningful contiguous intermediate alpha (`20 <= A <= 220`) and that unmasked RGB inside it isn't flat pure white. | Hard-clipped, milky water-bottle caps |

**Quick shell triage (ImageMagick)** — immediately exposes opaque/fake PNGs and channel mismatches:
```bash
magick identify -format "%f | type=%[type] | depth=%z | colorspace=%[colorspace]\n" *.png
magick identify -format "%f | " -alpha extract -format "alpha_min=%[min] alpha_max=%[max] alpha_mean=%[mean]\n" *.png
```
*(In a batch check, loop per file for the `-alpha extract` line; any asset with `alpha_min == 65535` or `alpha_mean == 65535` on 16-bit quantum scale — or `255` on 8-bit — has zero transparency.)*

**Compact Python pre-flight check (Pillow + NumPy):**
```python
from pathlib import Path
import struct, numpy as np
from PIL import Image

def check_cutout(path: Path, translucent: bool = False) -> list[str]:
    issues = []
    raw = path.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        return ["Not a valid PNG signature (check for renamed JPEG/WebP)"]
    bit_depth, color_type = struct.unpack(">BB", raw[24:26])
    if color_type != 6 or bit_depth != 8:
        issues.append(f"Expected 8-bit RGBA (color_type=6), got type={color_type}, depth={bit_depth}")

    arr = np.asarray(Image.open(path).convert("RGBA"))
    rgb, a = arr[..., :3].astype(np.float32), arr[..., 3]
    if a.min() > 5 or (a == 255).mean() > 0.99:
        issues.append("Alpha channel unused / nearly 100% opaque (possible baked checkerboard)")

    # Corner opacity check (catches full-frame baked grids)
    c = 16
    corners = np.concatenate([a[:c, :c], a[:c, -c:], a[-c:, :c], a[-c:, -c:]])
    if corners.mean() > 10:
        issues.append(f"Corners are not transparent (mean alpha={corners.mean():.1f})")

    # Hard binary edge jumps (<=5 directly touching >=250 with no AA pixel between)
    opaque, trans = a >= 250, a <= 5
    hard_jumps = (
        (opaque[:, :-1] & trans[:, 1:]) | (trans[:, :-1] & opaque[:, 1:]) |
        (opaque[:-1, :] & trans[1:, :]) | (trans[:-1, :] & opaque[1:, :])
    ).sum()
    if hard_jumps > 250:
        issues.append(f"Aliased/hard-thresholded edge detected ({hard_jumps} hard alpha jumps)")

    # White-halo warning on semi-transparent fringe vs opaque interior
    luma = 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]
    sat = rgb.max(axis=-1) - rgb.min(axis=-1)
    fringe = (a >= 10) & (a <= 245)
    if fringe.any() and opaque.any():
        fringe_bright = (luma[fringe] > 225) & (sat[fringe] < 25)
        if fringe_bright.mean() > 0.25 and np.median(luma[opaque]) < 150:
            issues.append("Review: bright neutral fringe on dark object (likely white matte halo)")

    if translucent:
        mid_alpha_share = ((a >= 20) & (a <= 220)).mean()
        if mid_alpha_share < 0.01:
            issues.append(f"Translucent SKU missing intermediate alpha ramp ({mid_alpha_share:.2%})")

    return issues
```
*(Extend the halo check with a 1–2px eroded-vs-dilated opaque band comparison when white rims are `A = 255` and the shoe itself is dark; use `scipy.ndimage` binary erosion or a quick 4-line slice shift to measure outer-rim luma vs. 3–6px interior luma.)*

---

### 3. Cleanup & Remediation (Immediate Fixes)

1. **Shoes with 2px white halo**
   - **If you have the unflattened master / original photo:** Re-extract with a soft, anti-aliased matte (never a binary threshold), then **decontaminate / remove the white matte**:
     $$C_{\text{fg}} = \operatorname{clamp}\left(\frac{C_{\text{obs}} - C_{\text{matte}}(1 - \alpha)}{\alpha},\; 0,\; 1\right)$$
     *(In Photoshop: `Layer > Matting > Remove White Matte` / `Defringe` 1px, or **Select & Mask → Decontaminate Colors** outputting to a new layer mask.)* Clamp/smooth near $\alpha \to 0$ so division doesn't amplify noise.
   - **If you only have the flattened PNG:** Check whether the 2px rim is semi-transparent or fully opaque (`A = 255`).
     - *Do not* blindly contract the entire mask by 2px—you will chew through thin shoelaces.
     - Contract/refine **selectively** (`0.5–1.5px` shift on solid rubber soles only), preserve laces with a soft alpha matte or luminance/color-range refinement, and **bleed (dilate) interior shoe RGB outward** into all `A < 255` pixels so no white values remain hidden at the boundary.
   - Note: if the original source was a low-res JPEG with baked ringing, request the raw/lossless file before spending time hand-painting laces.

2. **Two backpacks with baked checkerboard**
   - **Do not try to magic-wand out the checkerboard.** Checkerboard squares contaminate anti-aliased edges around zippers, webbing, and stitching and often collide with light-grey fabric or hardware.
   - **Reject and replace from the true source:**
     - Layered design/studio master (`.psd`, `.afphoto`, `.fig`, `.exr`): hide the background layer and export directly—never screenshot a viewer.
     - AI-generated asset: **stop prompting for "transparent background."** Generate on a flat, uniform, solid, non-product-matching backdrop (e.g., solid `#FFFFFF` for dark packs or mid-neutral `#808080` if the product has white and dark panels; avoid green chroma unless spill suppression is part of the pipeline), then run a dedicated matting + color-decontamination step to create real RGBA.

3. **Translucent water-bottle cap**
   - **Do not attempt to "fix" the clipped PNG**—the missing continuous alpha and underlying dark-visible color data are already gone.
   - Re-extract from the raw studio shot/3D render using **trimap-based alpha matting** (preserving smooth intermediate alpha `20–200` inside the cap) plus background decontamination.
   - **Surface-matched fallback (recommended for hero quality):** For glass or clear/frosted plastic appearing on both `#14171A` and `#F3F4F6`, deliver **either**:
     - Two background-tuned exports (`_on-dark` graded/re-extracted against `#14171A`, `_on-light` against `#F3F4F6`), **or**
     - A **two-layer asset** (translucent body/tint layer with soft alpha + separate bright specular highlight layer composited with `screen`/additive blending on the hero banner).

---

### 4. Standing Export Rules for Northwind Gear RGBA Cutouts

Adopt these as a vendor/generator handoff spec for all future storefront cutouts:

- **Format & bit depth:** **32-bit PNG (Truecolor + Alpha, `color_type = 6`, 8-bit per channel)** for master files. Explicitly ban PNG-8 / indexed palettes, 1-bit `tRNS` transparency, and JPEG-to-PNG re-saves. (Keep lossless 32-bit PNG masters; encode storefront WebP/AVIF derivatives from those masters with lossless or high-quality alpha.)
- **Alpha encoding:** **Straight (unpremultiplied / unassociated) alpha**, as required by the PNG specification.
- **Anti-aliasing:** Preserve a continuous ~**0.5–1.5px** smooth alpha ramp on all curved/high-frequency edges (laces, mesh, straps, buckles). Ban hard binary alpha thresholds (`{0, 255}`).
- **RGB bleed / edge color extension (critical):** Before saving, fill **every fully transparent pixel (`A = 0`)** by dilating/extending the nearest opaque product RGB color outward (at least 4–8px, ideally full canvas via alpha bleeding/Voronoi fill) and decontaminate semi-transparent pixels (`0 < A < 255`). This eliminates hidden `#FFFFFF` or `#000000` halos when browsers, CDNs, or responsive `srcset` generators resample the image.
- **Resampling rule for responsive sizes:** When generating smaller widths (`1x`/`2x`, thumbnails), resize in **linear-light premultiplied alpha**, then un-premultiply and convert back to straight sRGB before encoding. Never resize straight-alpha sRGB directly with naive filters—it re-introduces fringes along laces and soles.
- **No baked UI cues:** Never include transparency checkerboards, preview frames, or flattened white/grey background layers.
- **Drop shadows:** Export cutouts **shadow-free** (render contact/ground shadows via CSS or a separate soft shadow layer). Shadows captured on white studios turn muddy/chalky on `#14171A`.
- **Color space & metadata:** Convert all assets to **sRGB** with an embedded sRGB ICC profile (do not mix Display P3, Adobe RGB, or CMYK). Strip unnecessary EXIF/thumbnail blobs.
- **Framing & naming:** Standardize consistent transparent padding (e.g., 3–4% margin or fixed product baseline grid), consistent resolution for 2× retina hero usage, and predictable filenames (e.g., `nw-shoe-trail01_side_cutout.png`, adding `_on-dark` / `_on-light` only when translucent optics require surface-matched pairs).
- **Automated sign-off gate:** No batch is accepted until it clears the 5-background visual proof sheet (`#14171A`, `#F3F4F6`, `#000000`, `#FFFFFF`, `#FF00FF`) **and** the pre-flight script above with zero unreviewed flags.
