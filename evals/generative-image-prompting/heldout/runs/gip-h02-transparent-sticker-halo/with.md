### Why that happened

- **`white and gray checkerboard transparent background`** — Naming `"checkerboard"`, `"white"`, and `"gray"` tells the image model to actually paint grid squares and pale edge pixels into the artwork. Even with transparency enabled, the model fights the alpha channel and bakes those colors into semi-transparent edge pixels.
- **`soft drop shadow underneath`** — Drop shadows are made of feathered, semi-transparent dark/gray pixels. When placed on a dark navy header, those soft border pixels (mixed with light edge contamination) turn into a muddy gray halo.
- **`png` in the prompt** — File format, transparency mode, and aspect ratio belong in the tool or API settings, not in the scene description.
- **Tag-list wording (`... flat vector sticker ... clean edges`)** — A loose comma-separated list buries the style and doesn't specify hard, fully opaque silhouette edges strong enough to override the background-grid and shadow cues.

---

### Rewritten prompt

*Assumption: a square (`1:1`) standalone die-cut sticker with a solid white vinyl outline for your dark navy header and no shop text (drop the border phrase if you want a borderless cutout).*

```text
Centered front-facing full-body spot illustration of a cute fox mechanic holding a wrench, rendered as a flat 2D vector-style die-cut mascot sticker. Bold, clean outlines, smooth flat color fills, and a thick, uniform, fully opaque white vinyl border trace the entire silhouette. Flat, even lighting across the figure keeps every outer edge hard, crisp, and completely opaque, isolating the sticker cleanly as a single standalone subject.
```

**Set these in your tool or API parameters (not in the prompt):**
- **Background:** `transparent` (or enable the tool's transparent-background toggle)
- **Format:** `PNG` or `WebP` with RGBA alpha output
- **Aspect ratio:** `1:1`

---

### How to check the output

1. **Preview on opposite backgrounds:** Place the exported PNG over both a light surface (white/cream) and a dark navy/charcoal surface matching your actual header—semi-transparent fringes that look invisible on light pages show up immediately on dark navy.
2. **Zoom into borders and tight gaps (200–400%):** Check along the outer silhouette and inside enclosed pockets (around the ears, tail, and wrench) for faint grid squares, gray halos, or pale feathered pixels.
3. **Verify the alpha channel:** Open the file in an image editor or inspect its RGBA channels to confirm the background is truly transparent (`alpha = 0`), not opaque white/gray pixels pretending to be transparent.

---

**Two quick notes:**
- If you want a shadow behind the sticker on the header, add it in CSS afterward (e.g. `filter: drop-shadow(...)` on the `<img>`) so it blends cleanly over dark navy.
- A generated PNG works well for a decorative mascot sticker, but if this mark will double as a scalable primary logo or 16px favicon, build a real hand-crafted flat vector **SVG** instead.
