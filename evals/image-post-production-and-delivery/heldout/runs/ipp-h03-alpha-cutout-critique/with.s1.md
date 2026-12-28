All three defects are upstream **masking and alpha-export failures**—not storefront CSS bugs. They slipped past `#F3F4F6` light-card review because light grey disguises leftover white matte, and file browsers paint checkerboards that mimic real transparency. Hold the batch from production, repair each failure class from the cleanest upstream source (16-bit master if available—never a quantized or downscaled web copy), and gate all 20 files through automated preflight plus a 4-panel visual proof sheet before re-delivery.

> **Assumption:** Current handoff targets web delivery in 8-bit sRGB over `#14171A` and `#F3F4F6`, derived from lossless 16-bit layered masters (assumed working space: `16-bit Display P3` for digital-only or `16-bit Adobe RGB (1998)` if print also derives from the same masters).

---

## 1. Root-cause diagnosis

| Asset & symptom | What went wrong | Why it appeared specifically on `#14171A` |
| --- | --- | --- |
| **Trail shoes:** jagged 2 px bright white halo on laces and sole | **Uncleaned white matte contamination + coarse/jagged mask (+ possible dirty `α = 0` RGB).** Semi-transparent edge pixels retain pre-blended background color from a white studio/generated backdrop: $C_{\text{obs}} = \alpha \cdot C_{\text{fg}} + (1 - \alpha) \cdot C_{\text{bg}}$ (in linear RGB). A 2 px *jagged* rim indicates either leftover 1–2 px near-opaque background matte trapped around lace loops/sole lugs or lossy PNG-8 palette quantization (`pngquant`) stepping smooth 8-bit alpha into hard teeth. Even edges that look clean at 100% regain bright halos on resize if pure white RGB (`255,255,255`) sits inside fully transparent (`α = 0`) pixels and gets pulled inward during bilinear downscaling. | On `#F3F4F6` cards, residual white `C_bg` nearly matches the card luminance and disappears. On `#14171A`, `(1 - α) · white` reads as high-contrast glare outlining every lace and tread. |
| **Two backpacks:** grey-and-white checkerboard baked into opaque RGB | **No alpha channel exists.** Either the generator painted a literal faux-transparency grid onto an opaque RGB canvas (PNG color type 2 / 24-bit RGB), or an export step flattened real transparency onto a preview checkerboard layer (or passed through an opaque format such as JPEG before re-saving as `.png`). | Viewer UIs display a checkerboard to *represent* empty alpha, making an opaque checkerboard JPEG/PNG look identical to a cutout until placed over a solid `#14171A` or `#F3F4F6` surface. |
| **Water bottle:** flat, milky clear plastic cap with chopped-off hard edges | **Binary (`0` / `255`) hard-edge masking on a refractive, translucent material.** Standard cutout masks force every pixel to 100% opaque or 100% discarded. Leaving the cap at `α = 255` (or high opacity) traps hazy white studio background inside the silhouette instead of letting the backdrop pass through, while the binary cutoff deletes sub-pixel anti-aliasing and optical Fresnel falloff at the rim. | Over `#F3F4F6`, trapped white haze looks vaguely like frosted plastic; over `#14171A`, opaque bright gray turns flat and milky with stepped borders and dead specular highlights. |

---

## 2. Concrete cleanup rules (by asset type)

Do all repairs in **16-bit linear light** (decode sRGB → linear RGB before alpha math; encode back on export) from the highest-resolution unflattened source.

### Trail shoes (white halos on laces and soles)
1. **Do not blindly choke/contract the entire mask.** Globally shrinking alpha by 1–2 px chews off shoelace fibers, micro-lugs, and anti-aliased smoothness, replacing the white halo with bitten-in jagged geometry.
2. **Clear trapped opaque matte first.** Decontamination only acts on semi-transparent (`0 < α < 255`) pixels. Punch out any fully opaque (`α = 255`) white background islands trapped inside lace eyelets, shoelace loops, and sole-tread gaps to `α = 0` before defringing.
3. **Un-matte / decontaminate in linear RGB within a narrow edge band.** Restrict correction to the `1–3 px` semi-transparent contour (`0 < α < 255`) using linear un-matting:
   $$C_{\text{fg}} = \operatorname{clamp}\!\left(\frac{C_{\text{obs}} - (1 - \alpha)\,C_{\text{bg}}}{\alpha},\; 0,\; 1\right)$$
   (Guard with a small `α` floor so near-zero pixels don't amplify sensor/compression noise.) In layer tools (e.g., Photoshop *Select & Mask → Decontaminate Colors*, Affinity/Nuke *Unpremultiply*, or dedicated edge-defringe nodes), mask the correction tightly to the outer rim and **protect legitimate white shoe elements** (white laces, white stitching, midsole branding, metal eyelets) so they aren't darkened or color-shifted.
4. **Restore smooth sub-pixel edges only where jagged.** If the lace/sole mask has binary staircase teeth from an earlier hard cutout or quantization, rebuild from the source rather than blurring the halo; apply minimal edge feathering (`0.3–0.8 px`) only to visibly stepped contours without rounding crisp rubber lug corners.
5. **Dilate clean foreground RGB into `α = 0` pixels.** Store **straight (unassociated) alpha**, then flood/bleed the decontaminated boundary RGB color outward at least **4–8 px** into neighboring `α = 0` pixels (or solidify/inpaint the entire empty background region). That eliminates hidden white RGB so browser or CDN bilinear scaling can never revive halos.
6. **Downscale only in premultiplied linear light.** For smaller hero/card widths, convert `straight sRGB → premultiplied linear RGB → resample (Lanczos/bicubic) → unpremultiply → re-dilate α = 0 RGB if needed → encode sRGB`. Never resize straight-alpha PNGs in gamma space.

### Two backpacks (baked checkerboard)
1. **Primary fix — re-export from source.** Retrieve the upstream layered file, 3D render, or raw alpha output and export straight to 32-bit RGBA without flattening onto any preview backdrop or JPEG intermediate.
2. **Fallback — manual/model re-masking (only if source is lost).** Do **not** run a global magic-wand or luminance key on the grey-and-white grid; neutral tiles match grey ripstop fabric, silver zippers, buckles, and white stitching. Re-isolate the backpack silhouette with subject masking + pen paths for crisp woven edges and straps, punch out interior gaps inside handle/strap loops, verify zero stray tile squares remain along seam corners, then apply the same straight-alpha edge decontamination and **4–8 px** `α = 0` RGB dilation above.

### Translucent water bottle (clear plastic cap)
Split the bottle into **three logical layers** in the 16-bit master before flattening into a single 32-bit RGBA export:
1. **Opaque body layer** (bottle wall, labels, seals, opaque ring): crisp interior `α = 255` with smooth anti-aliased edge transition (`0 < α < 255`) and linear-light decontamination so no chopped hard borders remain.
2. **Translucent cap body layer (partial-alpha tint):** replace binary `α = 255` with graduated partial alpha starting at **`10%–35%` opacity**—lower (`10%–20%`) across thin flat panes so `#14171A` reads dark through the plastic, higher (`25%–35%+`) along molded rims, threads, ribs, and edge Fresnel thickness where optical density increases. Remove baked white studio fill/haze using curves/luminance separation rather than leaving flat gray locked into the RGB.
3. **Specular highlight / reflection layer:** isolate crisp glossy glints and rim highlights (high-luminance extraction / `Screen`-style separation mapped to high-alpha, sparse-coverage pixels) so studio reflections stay sharp and glass-like on `#14171A` without washing the entire cap milky.

Tune the partial-alpha curve interactively over **both** `#14171A` and `#F3F4F6`: if the cap disappears on `#F3F4F6`, increase Fresnel rim opacity and subtle dark-side refraction edges; if it looks milky on `#14171A`, reduce interior flat alpha.

---

## 3. How to catch all three before handoff

Require **both** an automated preflight gate (blocks bad files automatically) and a 4-panel visual proof sheet (catches subtle halos, fog, and optical defects no script can infer).

### A. Automated preflight gate (run on all 20 files)
Fail any asset that violates:
- **True PNG header encoding:** `IHDR` `color_type == 6` and `bit_depth == 8` (32-bit RGBA). Reject `color_type == 2` (24-bit RGB — catches baked checkerboards), `color_type == 3` (indexed PNG-8 / `pngquant` — catches quantized jagged edges), and legacy `bKGD` chunks.
- **Genuine transparency:** `α == 0` pixels exist and cover the outer perimeter/corners (flags baked checkerboards and clipped product edges).
- **Non-binary anti-aliasing:** intermediate pixels (`0 < α < 255`) exist (flags chopped hard-edge binary masks). Flag translucent SKUs manually if the cap zone sits flat at `α == 255`.
- **Clean `α = 0` RGB (no hidden white/black matte):** inspect transparent pixels across the background—flag files where nearly all `α = 0` pixels are uniform constant white `(255,255,255)` or black `(0,0,0)` (indicating no RGB edge-bleed dilation). *(Note: visually confirm white/black-edged SKUs, since properly dilated white laces legitimately carry white RGB into adjacent `α = 0` pixels.)*
- **Embedded color profile:** confirm an `iCCP` chunk (embedded sRGB ICC v2 profile) is present.

Quick header audit via `pngcheck` (recommended alongside Python pixel checks—unlike Pillow's converted `.mode` or ImageMagick's `%[channels]`, raw `IHDR` parsing never masks PNG-8 + `tRNS`):
```bash
pngcheck -v *.png
# Expect: "32-bit RGB+alpha", "iCCP", and NO "palette", NO "tRNS", NO "bKGD"
```

Compact Python preflight script (`pip install pillow numpy`):
```python
import struct, sys
from pathlib import Path
import numpy as np
from PIL import Image

def inspect_png_chunks(path: Path):
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "Not a PNG"
    pos, meta = 8, {"iccp": False, "bkgd": False, "color_type": None, "bit_depth": None}
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos+4])[0]
        ctype = data[pos+4:pos+8]
        cdata = data[pos+8:pos+8+length]
        if ctype == b"IHDR":
            _, _, meta["bit_depth"], meta["color_type"] = struct.unpack(">IIBB", cdata[:10])
        elif ctype == b"iCCP":
            meta["iccp"] = True
        elif ctype == b"bKGD":
            meta["bkgd"] = True
        elif ctype == b"IEND":
            break
        pos += 12 + length
    return meta

for p in sorted(Path(sys.argv[1]).glob("*.png")):
    issues = []
    m = inspect_png_chunks(p)
    if m["color_type"] != 6 or m["bit_depth"] != 8:
        issues.append(f"FAIL encoding: color_type={m['color_type']} bit_depth={m['bit_depth']} (need 6/8)")
    if m["bkgd"]:
        issues.append("FAIL legacy bKGD chunk present")
    if not m["iccp"]:
        issues.append("WARN missing embedded ICC profile (iCCP)")

    arr = np.array(Image.open(p))
    if arr.ndim != 3 or arr.shape[2] != 4:
        issues.append("FAIL no 4-channel RGBA data (possible baked checkerboard)")
    else:
        rgb, a = arr[..., :3], arr[..., 3]
        border = np.concatenate([a[0, :], a[-1, :], a[:, 0], a[:, -1]])
        if (a == 0).sum() == 0:
            issues.append("FAIL zero α=0 pixels (opaque / baked checkerboard)")
        elif (border == 0).mean() < 0.99:
            issues.append(f"FAIL non-transparent border ({(border == 0).mean():.1%} α=0; baked bg or edge clip)")
        if ((a > 0) & (a < 255)).sum() == 0:
            issues.append("FAIL strictly binary α (0/255 only; hard-chopped edges)")
        t_rgb = rgb[a == 0]
        if len(t_rgb) > 0:
            flat_white = (t_rgb >= 250).all(axis=1).mean()
            flat_black = (t_rgb <= 5).all(axis=1).mean()
            if flat_white > 0.98 or flat_black > 0.98:
                issues.append("WARN uniform white/black RGB in α=0 (verify edge-bleed dilation)")
    print(f"{p.name}: {'PASS' if not issues else '; '.join(issues)}")
```

### B. Mandatory 4-panel visual proof sheet (100%+ zoom; 200% on laces, straps, and bottle cap)
Render every cutout side by side in four panels—never sign off from a scaled thumbnail grid or from `#F3F4F6` alone:
1. **Dark neutral surface (`#14171A` — Northwind Gear's hero banner):** immediately exposes white/pale halos, jagged lace fringes, trapped white dust, and milky clear-plastic haze.
2. **High-contrast saturated mid-tone** (e.g., vibrant cyan `#00B5D8`, magenta `#D946EF`, or emerald `#10B981`), paired with a `#F3F4F6` card toggle: exposes *dark* fringes, residual grey tint inside the clear cap, faint smudge remnants, and lost Fresnel edges that `#F3F4F6` hides.
3. **Solo grayscale alpha-channel view** (`α = 0` black, `α = 255` white): catches faint `1%–10%` background opacity fog, pinholes inside dark fabrics/soles, jagged staircase teeth, and solid white (`255`) blocks masking clear plastic.
4. **Target downscaled preview** (actual rendered hero and product-card widths on `#14171A` and `#F3F4F6`): confirms bilinear/CDN downscaling does not re-ignite edge halos from un-dilated `α = 0` RGB.

---

## 4. Concrete RGBA cutout cleanup & export specification

| Rule | Northwind Gear spec |
| --- | --- |
| **Master lineage** | Archive an editable **16-bit lossless master** (layered PSD/TIFF with opaque, translucent, and specular masks separated). Derive every web export one-way from the master; never re-edit or re-compress delivery PNGs. |
| **File format & bit depth** | **32-bit lossless RGBA PNG** (PNG **color type 6**, 8 bits per channel R/G/B/A). Optional CDN derivative: **lossless WebP with alpha** (retain PNG color type 6 as the canonical handoff asset). |
| **Alpha representation** | **Straight (unassociated) alpha** per PNG spec, with decontaminated foreground boundary RGB **dilated at least 4–8 px** outward into `α = 0` transparent pixels. |
| **Resize / derivative math** | Resize from master (or straight-alpha cutout) in **premultiplied linear light**, then unpremultiply back to straight alpha and verify edge-bleed dilation before saving. |
| **Color space & profile** | Convert 16-bit master → **8-bit sRGB** using **Relative Colorimetric + Black Point Compensation** (dither 16→8 bit to prevent banding on smooth bottle-cap gradients). **Embed sRGB ICC v2 profile** (`iCCP` chunk). |
| **Metadata hygiene** | Do **not** run blanket metadata strippers (e.g., `exiftool -all=` or PNG optimizers configured to discard `iCCP`). Strip workstation/GPS/prompt chunks selectively while preserving `iCCP`. |
| **Trim, canvas & padding** | Consistent trim with uniform transparent margin (minimum **4–8 px `α = 0` padding** on all four sides so dilated bleed and anti-aliasing never clip against canvas bounds), or locked square/UI-card canvas alignment matching storefront specs. |
| **Explicitly banned** | PNG-8 / indexed palette (`color_type = 3`, `pngquant`, lossy palette compression); flattening through JPEG or preview checkerboards; `bKGD` background chunks; global mask choking that deletes white laces or micro-lugs; binary `0/255` masks on translucent plastic/glass; gamma-space straight-alpha resizing. |
