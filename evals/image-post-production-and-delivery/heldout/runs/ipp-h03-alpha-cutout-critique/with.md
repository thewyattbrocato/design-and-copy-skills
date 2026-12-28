*Scope assumption:* these rules cover **16-bit RGBA working masters** exported to **8-bit sRGB web/storefront delivery** for your `#14171A` hero banner and `#F3F4F6` product cards (no print CMYK deliverables are specified).

---

### 1. Diagnosis of the three failures

All three defects are classic alpha-engineering failures that hide on light product cards (`#F3F4F6`) and immediately break on dark charcoal (`#14171A`).

| Asset | Symptom on `#14171A` | Root cause | Why it looked worse on `#14171A` |
|---|---|---|---|
| **Trail shoes** (laces & sole) | Jagged ~2px bright white halo | **Uncleaned white-matte contamination** in semi-transparent edge pixels (`0 < α < 1`), often paired with **aliased/thresholded masks or PNG-8 palette quantization** (stair-stepping) and **dirty white RGB sitting inside `α = 0` pixels**. | Semi-transparent pixels still hold blended backdrop color: `C_obs = α·C_fg + (1 − α)·C_bg`. Leftover `#FFFFFF` vanishes against `#F3F4F6` but lights up as a bright ring on `#14171A`. Even edges that look fine at 100% regain a halo when a browser/CDN bilinearly downscales hidden white `α = 0` pixels into the visible edge. |
| **Two backpacks** | Grey-and-white checkerboard baked into pixels | **No real alpha channel.** Either an image generator literally painted a checkerboard into opaque RGB pixels (common when prompted for "transparent background"), or a broken export step flattened the preview grid into a 24-bit RGB PNG (color type 2) or round-tripped through JPEG. | Preview thumbnails and light UIs make a painted grid mimic transparency chrome. The corner pixels are opaque (`α = 255`, or there is no alpha channel at all). |
| **Water bottle** (clear plastic cap) | Flat, milky haze with chopped-off hard edges | **Binary hard-edge masking** (`α` pushed to `0` or `255` instead of continuous partial alpha) with bright background tone trapped inside the clear plastic pixels. | Trapped light backdrop RGB looks plausible against `#F3F4F6`, but reads as opaque grey fog over `#14171A` because none of the charcoal banner transmits through the cap. Hard thresholding simultaneously clips smooth optical curves and threading. |

---

### 2. How to catch these before handoff

Run **both** an automated preflight script on every exported file and a 4-panel visual proof sheet at ≥100% zoom. Do not trust Finder/Explorer thumbnails or light-mode previews.

#### A. Automated preflight gate (run on all 20 files)
Fail or flag any file that trips these checks:

1. **Container & bit depth:** Must be **PNG color type 6** (true 32-bit RGBA: 8-bit R, G, B, A) or **lossless WebP with alpha**. Reject color type `2` (opaque RGB), `0` (grayscale), and `3` (indexed/palette PNG-8 from `pngquant` or similar).
2. **Legacy chunks:** Flag/reject `bKGD` (embedded background color) and `tRNS` (single-color/indexed transparency hack).
3. **Color profile:** Verify an embedded `iCCP` profile (preferred: ICC v2 sRGB; note if a tool only emits an `sRGB` chunk instead).
4. **Genuine transparency & opaque corners (catches baked checkerboards):** Confirm `alpha.min() == 0` and corner patches (e.g., 4×4px at all 4 corners) are `α = 0`.
5. **Dirty `α = 0` RGB edge-band warning (catches downscale halo bombs):** Inspect RGB values of `α = 0` pixels sitting within 2px of the cutout edge. Flag high shares of pure `(255,255,255)` or `(0,0,0)` for manual review (note: a *properly edge-bled* white midsole or white lace legitimately puts white in adjacent `α = 0` pixels, so treat this as a **review warning**, not a blind hard fail—verify against the dark downscaled card preview).
6. **Binary-mask warning (catches chopped translucent SKUs):** Flag files with zero (or nearly zero) mid-alpha pixels (`10 < α < 245`), especially any SKU marked as glass, mesh, or clear plastic.

Minimal runnable check (`pip install pillow numpy`):

```python
import struct, sys
from pathlib import Path
import numpy as np
from PIL import Image

def inspect_png_chunks(path: Path) -> dict:
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return {"is_png": False}
    info = {"is_png": True, "chunks": set()}
    pos = 8
    while pos + 8 <= len(data):
        length, ctype = struct.unpack(">I4s", data[pos:pos + 8])
        pos += 8
        chunk = data[pos:pos + length]
        pos += length + 4  # skip CRC
        info["chunks"].add(ctype.decode("ascii", errors="ignore"))
        if ctype == b"IHDR" and length == 13:
            w, h, bit_depth, color_type = struct.unpack(">IIBB", chunk[:10])
            info.update(width=w, height=h, bit_depth=bit_depth, color_type=color_type)
    return info

def dilate_8(mask: np.ndarray, steps: int = 2) -> np.ndarray:
    out = mask.copy()
    for _ in range(steps):
        p = np.pad(out, 1, mode="constant", constant_values=False)
        out = (
            p[:-2, :-2] | p[:-2, 1:-1] | p[:-2, 2:]
            | p[1:-1, :-2] | p[1:-1, 1:-1] | p[1:-1, 2:]
            | p[2:, :-2] | p[2:, 1:-1] | p[2:, 2:]
        )
    return out

def check_cutout(path: Path) -> list[str]:
    issues = []
    meta = inspect_png_chunks(path)
    if not meta["is_png"]:
        return ["FAIL_FORMAT: not a PNG file"]
    if meta.get("color_type") != 6 or meta.get("bit_depth") != 8:
        issues.append(f"FAIL_FORMAT: color_type={meta.get('color_type')} bit_depth={meta.get('bit_depth')} (need 6 / 8)")
    if "bKGD" in meta["chunks"] or "tRNS" in meta["chunks"]:
        issues.append(f"FAIL_CHUNK: legacy chunk(s) present: {meta['chunks'] & {'bKGD', 'tRNS'}}")
    if "iCCP" not in meta["chunks"]:
        tag = "sRGB chunk only" if "sRGB" in meta["chunks"] else "untagged"
        issues.append(f"WARN_COLOR: no embedded iCCP profile ({tag})")

    im = Image.open(path)
    if im.mode != "RGBA":
        return issues + [f"FAIL_ALPHA: Pillow mode={im.mode}"]

    arr = np.asarray(im)
    rgb, alpha = arr[:, :, :3], arr[:, :, 3]
    if alpha.min() > 0:
        issues.append("FAIL_ALPHA: no alpha=0 pixels (baked checkerboard or unmasked)")

    h, w = alpha.shape
    c = min(4, h, w)
    corners = np.concatenate([
        alpha[:c, :c].ravel(), alpha[:c, -c:].ravel(),
        alpha[-c:, :c].ravel(), alpha[-c:, -c:].ravel(),
    ])
    if (corners > 0).any():
        issues.append(f"FAIL_CORNERS: {(corners > 0).mean():.0%} of corner pixels have alpha > 0")

    edge_bg = dilate_8(alpha > 0, steps=2) & (alpha == 0)
    if edge_bg.any():
        brgb = rgb[edge_bg]
        white_frac = np.all(brgb >= 250, axis=1).mean()
        black_frac = np.all(brgb <= 5, axis=1).mean()
        if white_frac > 0.25:
            issues.append(f"WARN_BLEED_WHITE: {white_frac:.0%} of alpha=0 edge band is near-white (confirm not un-dilated matte)")
        if black_frac > 0.25:
            issues.append(f"WARN_BLEED_BLACK: {black_frac:.0%} of alpha=0 edge band is near-black (confirm not un-dilated matte)")

    if int(((alpha > 10) & (alpha < 245)).sum()) == 0:
        issues.append("WARN_BINARY_MASK: zero semi-transparent pixels (missing AA or translucency)")
    return issues

for p in sorted(Path(sys.argv[1]).glob("*.png")):
    print(p.name, "->", check_cutout(p) or ["OK"])
```

#### B. Four-panel visual proof sheet (≥100% zoom, 200–300% on laces/straps/caps)
Composite every asset onto a single 4-panel sheet before approving the batch:

1. **Dark charcoal (`#14171A` — your actual hero banner):** Exposes bright white halos, stair-stepped edges, trapped white islands inside lace loops/eyelets/strap gaps, and faint dust pixels.
2. **Bright saturated mid-tone (e.g., `#00B8D9` cyan or `#E6007E` magenta), plus a quick pass on `#F3F4F6`:** Exposes **dark** fringes, smoky grey/white haze trapped inside the water-bottle cap, and smudged remnants invisible on both charcoal and near-white.
3. **Solo grayscale alpha channel (`α = 255` white, `α = 0` black):** Exposes `1%–10%` opacity fog floating around shoes, unintended pinholes inside dark backpack fabrics/logos, jagged mask teeth, and immediately reveals if the clear bottle cap is a flat white slab instead of mid-grey partial alpha.
4. **Target downscaled card preview on `#14171A` and `#F3F4F6`:** Renders the asset at actual storefront card/thumbnail width to verify that bilinear browser/CDN downscaling does not re-ignite edge halos.

---

### 3. Concrete cleanup rules (by asset class)

#### Trail shoes (white halo on laces & sole)
- **Do not globally choke/contract the mask.** Shrinking the whole matte by 1–2px chews away tread lugs, eyelets, and legitimate white laces, contrast stitching, and midsoles.
- **Un-matte and decontaminate in linear RGB** along only the narrow semi-transparent fringe (`0 < α < 1`, ~1–3px):
  - Convert sRGB to **linear light** first (unmixing in gamma-encoded sRGB creates tinted/darkened seams), then invert the matte equation:
    `C_fg = clamp((C_obs − (1 − α)·C_bg) / α, 0, 1)`
    *(For near-zero `α`, e.g. `α < 0.05`, avoid raw division—it amplifies quantization noise; clamp or pull color from the nearest confident opaque edge pixel instead.)*
  - Equivalently, use dedicated edge color-decontamination (`Select and Mask → Decontaminate Colors` or matte-removal tools on a masked copy).
  - **Protect legitimate white product features** (white laces, white rubber midsoles, printed logos, specular eyelets) with a selective protection mask so decontamination only removes backdrop contamination along the outer rim.
  - Clear trapped white interior islands inside lace loops, webbing, and sole cutouts.
  - Replace jagged binary edge bands with clean anti-aliased edge transitions—do not blur sharp rubber lug corners.
- **Dilate/bleed foreground RGB into `α = 0` pixels:**
  - Leave alpha untouched (`α` stays `0`), and bleed the decontaminated edge RGB outward **4–8px+** into adjacent transparent pixels (nearest-neighbor / distance-transform dilation or an edge-extend / solidify filter). Now `α = 0` behind dark rubber holds dark rubber RGB, and behind white laces holds lace RGB—eliminating white-matte resurrection on downscale.
- **Downscale in premultiplied linear light:**
  - When generating smaller card/thumbnail PNGs from the master cutout, convert to **linear-light premultiplied alpha**, resample (Lanczos/bicubic), and un-premultiply back to **straight alpha** before encoding.

#### Two backpacks (baked grey-and-white checkerboard)
- **Do not magic-wand or color-key the checkerboard out.** Alternating light-grey and white squares overlap too closely with steel zippers, reflective trim, ripstop highlights, and grey stitching.
- **Re-source cleanly based on where the flatten happened:**
  - *Layered source / PSD / studio RAW exists:* Re-export from the unflattened master with the background/preview layer hidden directly to true 32-bit RGBA PNG.
  - *Baked at generation time:* Re-generate or re-shoot on a **clean, uniform solid backdrop** with clear tonal separation from the backpack fabric (never prompt an image generator for a "transparent background" or "checkerboard"), then extract a proper anti-aliased alpha matte, decontaminate in linear RGB, and apply `α = 0` edge bleed.

#### Water-bottle cap (flat, milky, hard-edged)
- **Rebuild as three separated layers** in your 16-bit working master, then flatten once to 32-bit straight-alpha RGBA:
  1. **Opaque body:** Crisp anti-aliased `α = 255` mask covering the bottle body, collar, strap, and opaque logos—cleaned with linear decontamination and `α = 0` edge bleed.
  2. **Translucent plastic cap body tint:** Remove trapped hazy backdrop color and assign a **graduated partial-alpha matte** starting at roughly **`10%–35%` opacity (`α ≈ 25–90`)**. Keep the flat clear center closer to the lower end and gradually raise opacity along curved shoulders, thickened walls, and threading so it reads as physical plastic over `#14171A` and `#F3F4F6`.
  3. **Crisp specular highlights & rim reflections:** Isolate bright specular reflections (e.g., `Screen`/additive highlight separation or cleanly recreated studio rim highlights) at **higher opacity with bright RGB** over the low-alpha cap body. That way the flattened RGBA PNG preserves glossy dimensionality on dark charcoal without turning the whole cap milky.
- Restore smooth anti-aliased outer curves along the cap edge, rim, and threads. Confirm on `#14171A`, `#F3F4F6`, and a saturated mid-tone surface.

---

### 4. Deterministic RGBA export & handoff rules

| Setting | Required spec |
|---|---|
| **Working master** | Lossless **16-bit RGBA** (layered PSD/TIFF keeping opaque body, translucent cap, and edge-decontamination masks separate). Derive all web exports one-way from the master. |
| **Primary delivery format** | **True 32-bit lossless RGBA PNG** — PNG **color type 6**, 8 bits per channel (`R, G, B, A`). |
| **Optional modern derivative** | **Lossless WebP with alpha** (only if supported by the storefront/CDN; verify lossy-alpha presets on `#14171A` at ≥100% before allowing them). |
| **Alpha storage** | **Straight (unassociated) alpha** (required by the PNG spec), linear-RGB un-matted edges, **4–8px+ RGB edge-bleed dilation** into `α = 0` pixels. |
| **Resizing** | Perform any downscaling from the master in **premultiplied linear light**, then convert back to straight alpha on export. |
| **Color space & profile** | Convert from 16-bit master to **8-bit sRGB** (Relative Colorimetric + Black Point Compensation, dithered to 8-bit) with **embedded sRGB ICC profile** (ICC v2 `iCCP` chunk). Do **not** run blanket metadata-stripping flags (e.g., `-all=`) that delete `iCCP`. |
| **Canvas & trim** | Consistent trim with uniform safe padding (at least enough to preserve the edge-bleed band without clipping) or locked aspect-ratio canvas matching the storefront card slot across all 20 SKUs. |
| **Post-export / CDN check** | Run the automated script and 4-panel proof sheet on the **final exported and CDN-served** files to confirm no downstream optimizer re-quantizes them or resamples in naive straight alpha. |

**Explicit bans for all product cutouts:**
- No flattening through **JPEG**.
- No **PNG-8 / indexed-palette quantizers** (e.g., `pngquant`) on anti-aliased product edges.
- No baked checkerboards, no legacy `bKGD` or `tRNS` chunks, and no premultiplied PNG exports.
- No global 1–2px mask choking across white laces, stitching, or soles, and no binary hard masks on clear plastic or glass.
