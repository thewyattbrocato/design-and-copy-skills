### Why it happened

Three parts of the original prompt fought the transparency output directly:

- **`"white and gray checkerboard transparent background"`** — Image models read scene words literally. Mentioning `"white"`, `"gray"`, and `"checkerboard"` tells the model to paint pale squares and gray pixels into the artwork and along semi-transparent border pixels, which bakes faint grid fragments into the PNG edge.
- **`"soft drop shadow underneath"`** — Drop shadows rely on semi-transparent dark and gray pixels feathering outward. Placed over a dark navy header (especially mixed with anti-aliased pale edge pixels), those pixels render as a muddy gray halo.
- **`"png"` (and tag-list phrasing)** — Putting output format inside the prompt spends prompt attention on format words instead of using the tool's transparency and framing settings, while comma-separated keywords leave edge hardness, framing, and lighting loose.

---

### Rewritten prompt

*Assumed `1:1` square asset for a web header sticker with a classic opaque vinyl die-cut border; drop the border sentence below if you want the fox outline directly on the navy bar.*

> Centered front-facing cute fox mechanic holding a wrench, rendered as a flat 2D illustration for a die-cut sticker. Crisp, bold ink outlines and solid flat color fills define the fox and wrench with clean geometric shapes and flat, even illumination. A uniform, fully opaque white die-cut border hugs the entire silhouette with sharp, hard outer edges, surrounded by generous empty margin on every side of the frame.

*(For a rimless cutout directly on dark navy, replace the last sentence with: `Crisp, solid outer outlines trace the entire silhouette cleanly, surrounded by generous empty margin on every side of the frame.`)*

**Pair with tool/API settings (keep these out of the prompt text):**
- **Background:** `transparent` (enable the tool's native transparency toggle/parameter)
- **Format:** RGBA `PNG` (or `WebP` with alpha)
- **Aspect ratio:** `1:1`

---

### How to check the output

1. **Test on opposite backgrounds.** Place the exported PNG over both a **light surface** (white or cream) and your **actual dark navy header** (or charcoal) at 100% and zoomed to 200–400%. Semi-transparent fringes and leftover grid pixels that disappear on light backgrounds jump out immediately on dark navy.
2. **Verify true alpha and edge pixels.** Open the PNG in an image editor (or inspect its channels) to confirm it is RGBA with fully transparent (`alpha = 0`) corners, no clipped border on any side, and a crisp edge transition rather than feathered gray pixels. If a 1 px halo remains from the tool's automatic matting, apply a light defringe/decontaminate pass or tighten the alpha mask slightly, then re-test on both light and dark grounds.

---

### Two quick notes

- **Add the shadow in CSS, not in the prompt:** Once the clean PNG is on the header, use `filter: drop-shadow(...)` so the shadow follows the alpha silhouette cleanly against the navy bar (avoid `box-shadow`, which draws a rectangle).
- **Raster vs. vector:** A transparent PNG works well for a decorative mascot sticker, but if you reuse this mark as a scalable primary logo, favicon (16 px), or single-color UI icon, recreate it as a flat SVG instead.
