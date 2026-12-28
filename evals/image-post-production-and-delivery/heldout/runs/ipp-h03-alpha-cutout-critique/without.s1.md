Here is what caused each defect, how to catch all three before assets hit the storefront, and the exact cleanup and export spec to hand back to your creative/production team.

---

### 1. Diagnosis: What Went Wrong

#### Shoes: Jagged 2px bright white halo around laces and sole
Two defects are stacked together:
1. **Un-decontaminated white matte in edge RGB.** The shoes were shot or generated on a white background (`#FFFFFF`). Edge pixels blend foreground color and white background: $C_{\text{obs}} = \alpha C_{\text{fg}} + (1 - \alpha) C_{\text{bg}}$. When those pixels are kept without un-mixing the white background (either at partial alpha or pulled inside an overly loose mask at `α = 255`), compositing over charcoal `#14171A` leaves an unwanted white ring proportional to $\alpha(1 - \alpha)(255 - C_{\text{bg}})$. On light cards (`#F3F4F6`), the difference from `#FFFFFF` is tiny (~11 levels), so the halo stayed invisible until dropped on `#14171A`.
2. **Binary or crushed alpha edge (the jaggedness).** The smooth anti-aliased alpha transition was destroyed—typically from a hard threshold/levels adjustment, an unfeathered magic-wand/color-select mask, exporting as **PNG-8 / 1-bit palette transparency** (`color type 3`), or nearest-neighbor selection around fine laces and tread lugs.

*(Secondary contributor if masters looked clean: resizing a **straight-alpha** PNG whose `α = 0` pixels contain white RGB without premultiplying first bleeds white back into edges during downsampling.)*

#### Backpacks: Baked-in grey-and-white checkerboard
These files have **no functional transparency**—either `color type 2` (RGB only, no alpha channel) or `color type 6` (RGBA) with every pixel set to `α = 255`. The checkerboard grid is literally painted into the RGB pixels. Common causes:
- **AI image generator output:** Asked for a "transparent background" PNG, most image generators emit opaque RGB and hallucinate a stock-site checkerboard.
- **Screenshot / preview capture:** Saving a browser preview, editor canvas, or web thumbnail flattens the UI's transparency grid into RGB.
- **Flattened export:** Exporting with Transparency unchecked or a preview checkerboard layer left visible.

It passes casual review because an opaque checkerboard looks identical to real transparency inside viewer thumbnails, light UIs, and editors that draw the exact same grid behind transparent layers.

#### Water bottle: Flat, milky clear plastic cap with chopped-off hard edges
Standard background-removal tools and binary keying fail on clear dielectric materials (plastic/glass):
1. **Milky/opaque fill:** Clear plastic transmits the background (low alpha body) while adding crisp specular reflections. Segmentation models mistakenly classify the cap interior as mostly opaque (`α ≈ 200–255`) while keeping the captured **white/light-grey studio backdrop** inside its RGB. Over `#14171A`, high-alpha pale grey reads as frosted milkiness instead of clear plastic.
2. **Flatness:** Keying/masking merges low-opacity transmission and high-brightness specular rim highlights into a single uniform layer, killing contrast between clear body and glossy reflections.
3. **Chopped-off hard edges:** Aggressive alpha thresholding, contrast curves, or palette-alpha quantization clips away low-alpha Fresnel edges and subtle falloff (`α` values in `1–200`), collapsing gradual optical transitions into abrupt hard silhouettes.

---

### 2. How to Catch These Before Handoff

#### A. Automated Pre-Handoff Gate (run before committing/uploading)
Check the **raw PNG header** (don't trust visual tools that silently convert modes) plus pixel statistics:

| Check | Fails when | Catches |
|---|---|---|
| **IHDR color type & bit depth** | Not `color type 6` (RGBA) and `bit depth 8` (flags RGB `2`, Grayscale `0`, indexed PNG-8 `3`, 16-bit bloat) | Baked checkerboards, 1-bit transparency |
| **Outer frame / corner alpha** | Corner pixels or outer 2px border have `α > 0`, or `min(α) > 0` | Opaque files, baked checkerboards, tight edge crops |
| **Baked-checkerboard check** | `min(α) == 255`, *or* high density of repeating low-saturation square edges (`#FFF` / `#CCC` / `#E0E0E0` / `#808080`) in opaque regions | Checkerboards even inside a trimmed outer alpha border |
| **Edge alpha continuity** | Semi-transparent pixels (`0 < α < 255`) are near zero (`< 1%` of boundary pixels) | Jagged/binary thresholds, chopped-off hard edges |
| **Translucent SKU alpha spread** | For tagged clear/glass SKUs, alpha is bimodal (only `0` and `255`) instead of populating `10–200` | Over-opaque milky caps |
| **Edge luminance / white halo** | Outer 2px band (both `0 < α < 255` and 2px inward from the `α = 0` border) has far higher near-white fraction (`R,G,B > 220`, low sat) than the interior band 4–8px deeper | 2px white halos—including *opaque* `α = 255` fringes |
| **Hidden RGB under `α = 0`** | Pixels within 1–3px *outside* the silhouette have `α = 0` with pure white (`255,255,255`) or pure black (`0,0,0`) RGB | Future resize/GPU filtering halos |
| **Interior ghost opacity** | Opaque-tagged SKUs (shoes/packs) contain large interior regions at `α = 240–254` | Accidental background bleed-through on `#14171A` |
| **Color profile** | Missing sRGB ICC / `sRGB` chunk (e.g., untagged Display P3 or Adobe RGB) | Color shifts between dark banner and light cards |

Quick raw-header check:
```bash
file *.png
# Expect: "8-bit/color RGBA, non-interlaced" (reject "RGB", "colormap", or "1-bit")
```

Starter Python gate (`pip install pillow numpy`; tune the heuristic thresholds against your actual white-shoe vs. dark-shoe SKUs so white leather sneakers aren't false-flagged):
```python
import struct, sys
from pathlib import Path
import numpy as np
from PIL import Image

def check_cutout(path: Path, is_translucent: bool = False) -> list[str]:
    issues = []
    raw = path.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n" or raw[12:16] != b"IHDR":
        return ["Not a valid PNG"]

    bit_depth, color_type = struct.unpack(">BB", raw[24:26])
    if (bit_depth, color_type) != (8, 6):
        issues.append(f"Bad IHDR: bit_depth={bit_depth}, color_type={color_type} (need 8, 6 RGBA)")

    im = Image.open(path)
    if "icc_profile" not in im.info and "srgb" not in im.info:
        issues.append("Missing sRGB ICC profile / sRGB chunk")

    arr = np.asarray(im.convert("RGBA"))
    rgb, a = arr[:, :, :3].astype(np.float32), arr[:, :, 3]

    if a.min() > 0 or a[0, :].max() > 0 or a[-1, :].max() > 0 or a[:, 0].max() > 0 or a[:, -1].max() > 0:
        issues.append("Opaque pixels on outer border or min(alpha) > 0 (missing cutout / baked BG?)")

    def erode(m: np.ndarray, steps: int = 1) -> np.ndarray:
        out = m.copy()
        for _ in range(steps):
            p = np.pad(out, 1, constant_values=False)
            out = p[1:-1, 1:-1] & p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
        return out

    visible = a > 0
    semi = (a > 0) & (a < 255)
    perimeter_2px = visible & ~erode(visible, 2)
    edge_band = semi | perimeter_2px

    # Binary / jagged alpha check
    if perimeter_2px.any() and semi.sum() / perimeter_2px.sum() < 0.08:
        issues.append("Near-binary alpha edge (jagged / thresholded cutout)")

    # Translucent SKU check
    if is_translucent and visible.any():
        mid_frac = ((a >= 15) & (a <= 200)).sum() / visible.sum()
        if mid_frac < 0.10:
            issues.append(f"Low mid-alpha coverage ({mid_frac:.1%}) for translucent SKU (flat/milky risk)")

    # White halo heuristic (compare 2px edge vs deeper interior)
    interior = erode(visible, 4) & ~erode(visible, 8)
    near_white = (rgb.min(axis=2) > 220) & ((rgb.max(axis=2) - rgb.min(axis=2)) < 20)
    if edge_band.any() and interior.any():
        e_w = near_white[edge_band].mean()
        i_w = near_white[interior].mean()
        if e_w > 0.25 and (e_w - i_w) > 0.15:
            issues.append(f"Possible white halo: {e_w:.0%} near-white in edge vs {i_w:.0%} interior")

    # Hidden white/black RGB just outside silhouette (resize bleed risk)
    def dilate(m: np.ndarray, steps: int = 2) -> np.ndarray:
        out = m.copy()
        for _ in range(steps):
            p = np.pad(out, 1, constant_values=False)
            out = p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
        return out

    outer_ring = dilate(visible, 2) & ~visible
    if outer_ring.any():
        pure_white = (rgb.min(axis=2) > 250)[outer_ring].mean()
        if pure_white > 0.50:
            issues.append(f"White RGB baked under transparent edge ring ({pure_white:.0%}; resize halo risk)")

    return issues

for p in sys.argv[1:]:
    errs = check_cutout(Path(p), is_translucent="bottle" in p.lower())
    print(f"{'FAIL' if errs else 'PASS'}  {p}", *([f"\n      - {e}" for e in errs] or []))
```
*(Note: for white-soled shoes, suppress the white-halo warning only after visual review—the comparison against `interior` already avoids flagging white panels that continue inward, but pure white rubber sidewalls narrower than 4px still warrant a visual check.)*

#### B. Visual Proofing: Mandatory 4-Panel Contact Sheet
Never approve cutouts on a checkerboard or white canvas. Auto-generate one proof sheet per asset containing:
1. **Target dark hero (`#14171A`)** — reveals white halos, baked checkerboards, milky caps.
2. **Target light card (`#F3F4F6`)** — reveals dark halos, over-choked edges, erased white stitching/laces.
3. **High-contrast magenta (`#FF00FF`)** — exposes *both* white and black fringes, floating dust speckles, and un-cut holes (lace loops, backpack strap gaps).
4. **Raw alpha mask (grayscale)** — opaque = white, transparent = black, semi-transparent = grey. Immediately catches solid-white missing alpha (backpacks), pure black/white stair-stepping (shoes), and solid-white clear plastic (bottle).

Inspect every sheet at **100% and 200% zoom** on high-risk zones (laces, lugs, webbing, clear caps) and at **actual downscaled card/thumbnail size** to catch resampling bleed.

---

### 3. Concrete Cleanup Rules (Fix vs. Reject)

| Defect | Action | Concrete Steps |
|---|---|---|
| **Shoes (2px white halo + jagged edge)** | **Re-cut from master** (preferred) or **repair** | • **From source RAW/full-res:** Rebuild mask with soft anti-aliasing (`0.5–1px` transition on hard rubber soles; edge-refinement/matting brush on laces and mesh) and run **Color Decontaminate**.<br>• **If only PNG exists:** Un-matte semi-transparent edge RGB (*Photoshop: Layer → Matting → Remove White Matte / Defringe 1–2px*, or invert $C_{\text{fg}} = (C_{\text{obs}} - (1 - \alpha)C_{\text{bg}})/\alpha$ clamped to `[0, 255]`). Because a *jagged 2px* white ring is often baked at `α = 255`, defringing alone won't clear it—apply a gentle **1–2px inward mask contract + 0.5–1px feather** on soles, and **paint/clone lace pigment outward** manually on thin cords (global choke will snap laces).<br>• **Edge RGB bleed (dilation):** Extend adjacent foreground RGB `4–8px` into `α = 0` border pixels so future bilinear filtering never pulls white back in. |
| **Backpacks (baked checkerboard)** | **Reject & replace** | **Do not** attempt to magic-wand or color-key the checkerboard out—grey/white squares collide with buckles, reflective logos, stitching, and neutral fabric, chewing holes in the product and leaving fringe noise. Request a re-export from the layered master (PSD/TIFF/RAW), a clean re-cut, or a re-shoot on a solid sweep. Ban screenshots and preview saves. |
| **Water bottle (clear plastic cap)** | **Rebuild as optical layers** | Standard object-segmentation masks cannot handle clear plastic.<br>• **Mask separately:** Treat opaque bottle body and translucent cap as distinct layers.<br>• **Reconstruct the cap:** Strip the baked white backdrop. Use a **low-alpha tinted base** (`α ≈ 10–35%`, denser at threads/thickened rims) + **clean neutral-white specular/Fresnel highlights** (`α ≈ 40–90%`) on top + smooth 8-bit anti-aliased edges (no hard threshold).<br>• **Photo extraction fallback:** Use luminance/channel-based extraction (isolating bright highlights and edge refraction from a neutral mid-grey or dark backdrop) rather than salient-object segmentation.<br>• **Dual-background note:** A single PNG using normal `source-over` blending cannot simultaneously apply *Screen* (highlights) and *Multiply* (refraction/shadow) cleanly across radically different backgrounds. If a single master looks slightly off on either `#14171A` or `#F3F4F6`, ship **two variants** (dark-hero tuned vs. light-card tuned) or composite separate reflection/shadow layers in the storefront. |

---

### 4. Export & Pipeline Spec for Northwind Gear RGBA Cutouts

Hand this directly to designers, photographers, and vendors:

| Setting | Required Rule | Disallowed |
|---|---|---|
| **Format & PNG type** | **PNG-24 + Alpha** (`color type 6`, 8 bits/channel = 32-bit RGBA), non-interlaced | PNG-8 / indexed palette (`color type 3`), 1-bit transparency, RGB-only (`color type 2`), JPEG renamed to `.png` |
| **Alpha encoding** | **Straight (unassociated) alpha**, per PNG spec; continuous `0–255` 8-bit ramp | Premultiplied RGB written into PNG; global threshold/posterize/binary edge clipping |
| **Color space** | **8-bit/channel sRGB** with embedded **sRGB ICC profile** (convert from P3 / Adobe RGB before export) | Untagged files, Display P3 / CMYK / Adobe RGB, 16-bit masters shipped to web |
| **Edge cleanliness** | **Color-decontaminated** edge RGB (no white/grey matte); **`4–8px` foreground color dilation** into adjacent `α = 0` pixels | White/black matte left in semi-transparent pixels; pure `#FFFFFF` or `#000000` fill directly bordering the silhouette |
| **Interior & margin** | Solid product areas strictly `α = 255`; consistent transparent padding frame (e.g., `24–48px` or `2–5%`) with **zero** stray speckles (`α > 0`) | Cropped flush to `α > 0` edge; semi-transparent pinholes inside opaque gear; floating dust pixels |
| **Shadows** | **No baked ground shadows** on hero cutouts (pure `#000000` soft shadows disappear on `#14171A`). Handle card shadows in CSS or deliver a separate shadow PNG | Baked grey drop shadows or painted sweeps |
| **Sizing & resampling** | Export master at **2× largest displayed size** (lossless). When creating smaller widths: **premultiply RGB by α → resize (Lanczos/Bicubic) → un-premultiply back to straight RGBA** | Resizing straight RGBA directly (creates white/dark halos) |
| **Compression / optimization** | **Lossless optimization only** on masters (e.g., `oxipng`, `zopflipng`) **with flags that preserve RGB under transparent edge pixels** (do **not** enable `oxipng --alpha` / zero-out-transparent-RGB flags). Derive WebP/AVIF for web delivery from the PNG master with high-quality/lossless alpha (`alpha_q 100` on WebP) and re-proof on `#14171A` and `#F3F4F6` | Lossy 256-color quantization (`pngquant`, TinyPNG-style palette conversion) on hero or translucent SKUs |
| **AI-generated assets** | Keep native layered masters (PSD/TIFF/RAW). If AI is used, generate on a clean solid backdrop and run a dedicated alpha-matting + decontamination pass (manual review for clear parts) | Prompting an RGB image generator for a "transparent background" PNG |
| **Handoff package** | Clean RGBA PNG + layered source file + **4-panel proof sheet** (`#14171A`, `#F3F4F6`, `#FF00FF`, alpha mask) + passing automated gate log | Standalone PNGs dropped straight into storefront CMS |
