### Why it happened

Three parts of your prompt fought the tool’s transparency channel:

- **`isolated on white and gray checkerboard transparent background`** — Naming `"checkerboard"`, `"white"`, and `"gray"` tells the image model to *paint* literal grid squares and pale background bleed into the canvas and semi-transparent edge pixels.
- **`soft drop shadow underneath`** — Shadows rely on semi-transparent dark or gray pixels. Against a dark navy header, those pixels combine with pale background bleed and read as a muddy gray halo.
- **`png` (and comma-separated tag soup)** — Output format and transparency belong in tool/API settings, not scene prose. Bare tags also leave edge sharpness, lighting flatness, and the sticker’s outer boundary ambiguous.

---

### Rewritten prompt

*Assumes a `1:1` square decorative mascot sticker with no added text or extra props.*

> Centered straight-on view of a cute fox mechanic holding a brushed steel wrench, illustrated as a flat vector-style die-cut mascot sticker with solid uniform color fills, bold clean ink outlines, and crisp geometric shapes. The entire figure sits cleanly inside a tight, opaque die-cut border with crisp, sharply cut solid outer edges. Isolated single subject with flat even illumination and sharp edge-to-edge clarity.

**Pair with these tool/API settings (outside the prompt):**

- **Aspect ratio:** `1:1` (or match your header slot)
- **Background:** `transparent` (enable native RGBA transparency in the UI/API)
- **Format:** `PNG` or `WebP` with RGBA alpha
- **Negative prompt** *(only if your tool has a separate negative-prompt field or `--no` flag)*: `checkerboard, transparent grid, white background, gray backdrop, drop shadow, cast shadow, outer glow, fuzzy halo, background scenery, text, watermark`

---

### How to check the output

1. **Test on opposite grounds:** Place the exported PNG over both a light surface (white or cream) and your actual dark navy header (or dark charcoal). Semi-transparent fringes and faint checkerboard remnants disappear on light backgrounds and show up immediately on dark navy.
2. **Inspect curved and tight edges at 200–400% zoom:** Check around ears, fur tufts, and wrench teeth to verify edges cut cleanly from solid artwork to empty transparency with zero stray grid squares, gray haze, or soft glow.
3. **Add the shadow afterward:** Once the cutout is clean, apply any drop shadow in CSS (`filter: drop-shadow(...)`, which follows the alpha silhouette rather than the rectangular box) or in your design editor.

---

**Two quick notes:**

- **Custom border or shop colors:** If you want exact brand hues or a visible rim on dark navy, bind each hex code directly to one surface in the prompt (for example, `a crisp, opaque #FFFFFF die-cut border` or `mechanic coveralls in #...`) rather than appending a loose palette list at the end.
- **Sticker vs. primary logo:** This raster workflow works for a decorative site mascot sticker, but if the fox will double as your bike shop’s scalable primary logo, signage mark, or 16px favicon, rebuild it as a true flat vector SVG so it stays razor-sharp at every size and supports clean one-color/reversed versions.
