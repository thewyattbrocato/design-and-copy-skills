All three defects stem from upstream masking, flattening, or PNG export errors that a light `#F3F4F6` card conceals and a dark `#14171A` hero exposes. *(Assumption: these are 8-bit/channel sRGB web delivery PNGs derived from a lossless 16-bit working master—`Display P3` for digital-only or `Adobe RGB (1998)` if shared with print.)*

---

### 1. Root-Cause Diagnosis

| Asset & Symptom | What Went Wrong | Why `#14171A` Exposed It |
| --- | --- | --- |
| **Trail shoes:** jagged 2px bright white halo on laces and sole | Three compounding issues: **(1) Uncleaned matte contamination**—semi-transparent edge pixels (`0 < α < 1`) retain blended white studio/generation background RGB (`C_obs = α·C_fg + (1 - α)·C_bg`). **(2) Dirty `α = 0` RGB**—fully transparent pixels outside the silhouette still store `#FFFFFF`, so browser/CDN bilinear downscaling averages white back into the border. **(3) Stepped/quantized mask**—hard thresholding, low-res mask upscaling, or PNG-8 palette quantization (`color type 3` + 1-bit `tRNS`) breaks anti-aliased ramps into jagged 1–2px teeth across thin laces and sole lugs. | On `#F3F4F6`, residual white `(1 - α)·C_bg` blends in nearly invisibly. Over `#14171A`, both matte contamination and downscale bleed pop as a hard bright outline. |
| **Backpacks (2 files):** grey-and-white checkerboard rendered as solid pixels | No alpha channel exists. Either an image generator painted a faux transparency grid straight into opaque RGB pixels, or an export/conversion step flattened a transparent source onto a preview checkerboard layer (`PNG color type 2`, JPEG re-saved as `.png`, or copy-paste from a viewer). | Preview thumbnails in Finder, Slack, or CMS grids mimic real transparency; placing the file on `#14171A` (or `#F3F4F6`) displays the literal opaque tile. |
| **Water bottle:** flat, milky clear plastic cap with chopped-off hard edges | A binary hard-edge mask treated refractive clear plastic as solid or absent: either forcing `α = 100%` (trapping flat hazy white/grey background inside the cap) or cutting `α = 0%` (chopping smooth molded edges and losing optical translucency). | `#F3F4F6` mimics the trapped light background; `#14171A` makes the trapped haze read as a cloudy opaque slab instead of letting the charcoal surface show through. |

---

### 2. How to Catch These Before Handoff

Pair a **scriptable preflight gate** (blocks broken files automatically) with a **four-panel 100%+ zoom proof sheet** (catches visual/optical defects scripts miss).

#### A. Automated Preflight Gate (run on every PNG)
Reject any file that fails these checks:
- **Chunk & encoding check:** PNG `IHDR` must be **color type `6` (`RGB with Alpha`)**, **bit depth `8`** (32-bit RGBA for web; `16` for archival masters). Reject color type `2` (opaque RGB), color type `3` (indexed PNG-8/`pngquant`), and legacy `bKGD` chunks. Also verify an embedded `ICC_Profile` exists and flag leftover generation-prompt chunks (`tEXt`/`iTXt`/`zTXt`).
- **Real transparency check:** Verify all four corners have `α == 0` (immediately catches baked checkerboards and solid fills).
- **Binary-mask check (for translucent SKUs like bottles):** Flag cutouts whose alpha histogram contains only `{0, 255}` with near-zero intermediate values (`1 < α < 254`).
- **Dirty `α = 0` RGB check:** Compare exact pure-white/pure-black rates in the 4px `α == 0` outer ring against the adjacent opaque foreground border (`α > 200`). Flag if the transparent ring spikes to pure white or pure black far above the actual foreground edge color (prevents false positives on legitimate white laces while catching un-dilated white backgrounds).

Quick CLI spot-check with ExifTool:
```bash
exiftool -n -PNG:ColorType -PNG:BitDepth -PNG:BackgroundColor -ICC_Profile:ProfileDescription *.png
```
*(Expect `ColorType: 6`, `BitDepth: 8`, no `BackgroundColor`, and an sRGB `ProfileDescription`.)*

Batch Python preflight (`pip install pillow numpy`):
```python
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

def check_cutout(path: Path, expect_translucent: bool = False) -> list[str]:
    issues = []
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return ["NOT_PNG"]
    bit_depth, color_type = data[24], data[25]
    if color_type != 6:
        issues.append(f"BAD_COLOR_TYPE_{color_type}_EXPECTED_6")
    if bit_depth != 8:
        issues.append(f"BAD_BIT_DEPTH_{bit_depth}_EXPECTED_8")

    pos, chunks = 8, set()
    while pos + 8 <= len(data):
        length = int.from_bytes(data[pos:pos + 4], "big")
        chunks.add(data[pos + 4:pos + 8])
        pos += 12 + length
    if b"bKGD" in chunks:
        issues.append("LEGACY_bKGD_CHUNK")
    if chunks & {b"tEXt", b"iTXt", b"zTXt"}:
        issues.append("HAS_PNG_TEXT_CHUNKS_AUDIT_FOR_PROMPTS")
    if color_type != 6 or bit_depth != 8:
        return issues

    im = Image.open(path)
    if "icc_profile" not in im.info:
        issues.append("MISSING_ICC_PROFILE")

    rgba = np.asarray(im)
    rgb, alpha = rgba[:, :, :3], rgba[:, :, 3]
    h, w = alpha.shape
    if any(alpha[y, x] != 0 for y, x in [(0, 0), (0, w - 1), (h - 1, 0), (h - 1, w - 1)]):
        issues.append("NON_TRANSPARENT_CORNER_OR_BAKED_BG")

    if expect_translucent:
        mid = np.count_nonzero((alpha > 5) & (alpha < 250))
        fg = np.count_nonzero(alpha > 5)
        if fg == 0 or (mid / fg) < 0.02:
            issues.append("BINARY_ALPHA_ON_TRANSLUCENT_SKU")

    fg_near = np.asarray(Image.fromarray((alpha > 0).astype(np.uint8) * 255)
                         .filter(ImageFilter.MaxFilter(9))) > 0
    zero_near = np.asarray(Image.fromarray((alpha == 0).astype(np.uint8) * 255)
                           .filter(ImageFilter.MaxFilter(5))) > 0
    bg_ring = (alpha == 0) & fg_near
    fg_border = (alpha > 200) & zero_near
    if np.any(bg_ring) and np.any(fg_border):
        bg_w = np.mean(np.all(rgb[bg_ring] >= 254, axis=1))
        fg_w = np.mean(np.all(rgb[fg_border] >= 254, axis=1))
        if bg_w > 0.30 and (bg_w - fg_w) > 0.20:
            issues.append(f"DIRTY_WHITE_ALPHA0_RGB ({bg_w:.0%} ring vs {fg_w:.0%} edge)")
        bg_k = np.mean(np.all(rgb[bg_ring] <= 1, axis=1))
        fg_k = np.mean(np.all(rgb[fg_border] <= 1, axis=1))
        if bg_k > 0.30 and (bg_k - fg_k) > 0.20:
            issues.append(f"DIRTY_BLACK_ALPHA0_RGB ({bg_k:.0%} ring vs {fg_k:.0%} edge)")
    return issues
```

#### B. Four-Panel Visual Proof Sheet (inspect at 100%+ zoom)
Render every SKU across four panels side by side before approval:
1. **Dark neutral (`#14171A`):** exposes white/light matte halos, jagged laces, milky cap haze, and stray bright edge dust.
2. **Bright / high-contrast saturated surface** (e.g., mid-tone cyan `#00C2FF` or magenta `#FF00FF`, plus a spot check on **`#F3F4F6`**): exposes dark fringes, residual translucent haze, and faint grey smudges invisible on both charcoal and white.
3. **Solo grayscale alpha-channel view:** exposes `1%–10%` background fog/ghost boxes, accidental pinholes inside soles/straps, binary cuts on clear plastic, and stepped mask teeth.
4. **Target downscaled preview:** actual rendered hero and product-card widths using your live browser/CDN resizer, confirming bilinear scaling does not revive edge halos.

---

### 3. Concrete Cleanup Fixes

Work in **16-bit lossless** with **straight (unassociated) alpha** during cleanup; promote any 8-bit source drafts to 16-bit before edge math to avoid banding.

- **Trail shoes (white halo + jagged laces/sole):**
  1. **Do not blindly choke/contract the global mask**—choking chews off thin laces, mesh loops, and contrast stitching.
  2. **Rebuild clean anti-aliased edges** if the current mask is quantized or jagged (re-derive from the highest-resolution unquantized mask/source rather than blurring the edge, which turns laces mushy).
  3. **Un-matte in linear light** across the narrow semi-transparent fringe band (e.g., `0.02 < α < 0.98`), not gamma-encoded sRGB:
     $$C_{\text{fg}} = \operatorname{clamp}\!\left(\frac{C_{\text{obs}} - (1 - \alpha)\,C_{\text{bg}}}{\alpha},\ 0,\ 1\right)$$
     *(Roll off/clamp correction where `α` is very small so quantization noise does not blow up; equivalently, use a dedicated Color Decontamination / Remove White Matte pass tuned strictly to the fringe.)*
  4. **Selectively protect legitimate whites:** mask out white laces, white foam midsoles, logos, and specular highlights from defringing so they stay crisp and solid.
  5. **Dilate foreground RGB outward into `α = 0`:** bleed edge foreground color at least `4–8 px` outward (or full Voronoi/pull-push bleed) into neighboring transparent pixels so downscaling never mixes dead white into edges.

- **Backpacks (baked checkerboard):**
  1. **Quarantine both files immediately**—do not ship them or attempt quick magic-wand/thresholding hacks (grey/white tiles collide with neutral zippers, buckles, mesh, and piping).
  2. **Recover the unflattened master** (layered PSD/TIFF/original alpha export) and re-export as true 32-bit RGBA.
  3. If no layered master exists, **re-isolate or re-generate on a clean, solid, contrasting studio backdrop** (never a checkerboard), then run linear decontamination and `α = 0` RGB edge-bleed dilation. Keying out a baked grid is strictly a last resort and requires manual mask reconstruction on neutral hardware.

- **Water bottle (milky clear plastic cap):**
  Rebuild the cutout in three layers before exporting to flat 32-bit RGBA:
  1. **Opaque body layer (`α = 100%`):** bottle body, opaque collar/lid rings, printed graphics—clean anti-aliased edge, decontaminated, edge-bleed dilated.
  2. **Translucent plastic layer (graduated partial alpha):** smooth soft-edged mask over the clear cap starting at **`10%–35%` opacity** (tuned to frosting/thickness, slightly denser along curved sidewalls and threads for realistic Fresnel rim weight), with trapped white/grey background color neutralized/removed.
  3. **Specular highlight / reflection layer:** isolate crisp glossy glints and rim highlights (luminance/`Screen`-derived highlight extraction) at higher brightness/alpha over the translucent base without pulling midtone milky haze along with them.
  - Validate on `#14171A`, `#F3F4F6`, and a saturated mid-tone background so the cap stays optically clear on dark banners without vanishing on light cards.

---

### 4. Concrete RGBA Export & Delivery Rules

| Rule | Specification |
| --- | --- |
| **Delivery format** | True **32-bit lossless RGBA PNG** (color type `6`, 8 bits per channel) or **lossless WebP-alpha**. **Ban:** flattening through JPEG, PNG-8 / indexed palette quantizers (`pngquant`, color type `3` + `tRNS`), and legacy `bKGD` chunks. |
| **Alpha representation** | **Straight (unassociated) alpha** on disk, with **RGB edge-bleed dilation** populating neighboring `α = 0` pixels (minimum `4–8 px` outward; full bleed preferred). |
| **Downscaling rule** | Derive every storefront width one-way from the lossless master. Resize in **premultiplied linear light** (`RGB_premul = RGB_lin × α` → resample → divide by `α` → re-encode sRGB → re-run edge-bleed dilation → dither to 8-bit). Never bilinear-resize straight-alpha gamma-encoded PNGs directly. |
| **Color space & bit depth** | Convert from the 16-bit working master to **8-bit sRGB** with embedded **ICC v2 profile**, using **Relative Colorimetric + Black Point Compensation**, dithered down to 8-bit. |
| **Canvas, trim & padding** | Trim consistently with uniform transparent padding (or locked card aspect-ratio canvas per storefront grid spec) so SKUs share predictable alignment and anti-aliased edges/bleed margins never touch canvas bounds. |
| **Metadata hygiene** | **Do not use blanket strip-all flags** (they erase ICC profiles and provenance). Selectively strip GPS, device serials, local paths, workstation PII, EXIF thumbnails, and **PNG generation-prompt chunks** (`tEXt`/`iTXt`/`zTXt`) while keeping `ICC_Profile` and any required `IPTC`/`XMP-iptcExt:DigitalSourceType` tags:<br>`exiftool -all= -tagsFromFile @ -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType -overwrite_original file.png`<br>If C2PA provenance manifests are required, sign **after** final pixel resizing/encoding and verify the final CDN-served file. |
