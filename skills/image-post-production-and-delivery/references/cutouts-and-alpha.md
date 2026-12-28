# Cutouts and 32-bit RGBA alpha engineering

## Diagnosing common cutout failures

1. **Bright/white halo on dark surfaces (uncleaned matte contamination):** When an object is masked off a bright or white background, semi-transparent anti-aliased edge pixels still hold blended background color (`C_obs = α·C_fg + (1 - α)·C_bg`). Placed on a dark background, that leftover white RGB reads as a bright jagged halo. Even if edges look clean at 100%, hidden white RGB sitting inside fully transparent (`alpha = 0`) pixels bleeds back into visible halos during browser/CDN bilinear downscaling.
2. **Baked-in checkerboard pixels:** Some generators or broken export steps flatten transparency into an opaque RGB image painted with a grey-and-white grid, with zero alpha channel.
3. **Flat, milky translucent parts (glass, clear plastic, smoke):** Binary hard-edge masks treat translucent materials as either 100% opaque or 100% cut away, trapping hazy background tone inside clear plastic/glass and chopping smooth optical edges.

## Cleanup and edge-engineering fixes

- **Un-matte and decontaminate in linear RGB (don't blindly choke the mask):** Restore foreground edge color (`C_fg = (C_obs - (1 - α)·C_bg) / α` or dedicated color-decontamination/defringe tools) along the narrow semi-transparent edge band rather than crudely shrinking the whole mask—blind global choking chews away fine details and legitimate white elements (such as white laces, stitching, or specular highlights). Protect white subject areas selectively when defringing.
- **Use straight (unassociated) alpha + RGB edge-bleed dilation:** Store cutouts with **straight alpha** and dilate/bleed foreground boundary RGB color outward into neighboring `alpha = 0` transparent pixels (at least several pixels out). When resizing cutouts down for web thumbnails, resize in **premultiplied linear light** (converting back to straight alpha on export) so downsampling never mixes dead white/black transparent pixels into edges.
- **Rebuild translucent parts in layers:** For clear plastic, glass caps, or sheer fabrics, separate the opaque product body from translucent regions—give translucent areas graduated partial alpha (`10%`–`35%` body tint as a starting point) layered with preserved crisp specular highlights/reflections (via `Screen`/additive highlight separation or studio reflection compositing) so the material looks optically clear on both light and dark backgrounds.

## Multi-surface visual and automated preflight QC

Before handing off any cutout batch, run both automated preflight checks and visual 100%+ zoom inspection:

- **Automated preflight gate (scriptable check on every file):** verify true **PNG color type 6 (RGBA)** (or lossless WebP with alpha flag), verify an alpha channel exists with genuine transparent (`alpha = 0`) corner/background pixels (catching baked checkerboards automatically), reject indexed/palette PNG-8 (`pngquant`) and legacy `bKGD` chunks, and optionally inspect whether `alpha = 0` border pixels still contain pure white/black un-dilated RGB.
- **Three-view (or four-panel) 100%+ zoom proof sheet:**
  1. **Dark neutral surface** (exposes light/white halos and stray bright matte dust).
  2. **Bright or high-contrast saturated surface** (e.g., vibrant mid-tone cyan/magenta/green—exposes dark fringes, translucent haze, and leftover background smudges).
  3. **Solo grayscale alpha-channel view** (exposes faint `1%`–`10%` opacity fog, unintentional pinholes inside the subject, and jagged mask teeth invisible on normal backdrops).
  4. **Target downscaled preview** (checks that bilinear scaling at real card/thumbnail width does not re-ignite edge halos).

## RGBA export specification

- **Format:** true 32-bit lossless RGBA PNG (color type 6, 8 bits per channel) or lossless WebP-alpha; never flatten through JPEG, never run lossy PNG-8 palette quantizers (`pngquant`) on anti-aliased product edges.
- **Framing & color:** convert to 8-bit sRGB with embedded ICC profile; trim consistently with intentional uniform padding (or locked square canvas alignment per UI card spec).
