### Why this happened

Three phrases in your prompt fought the tool's transparency channel and caused both artifacts:

- **`"white and gray checkerboard transparent background"`** — Mentioning `"white"`, `"gray"`, and `"checkerboard"` instructs the model to paint literal alternating squares and pale border pixels, which get baked into semi-transparent edge pixels even when transparency is turned on.
- **`"soft drop shadow underneath"`** — Soft shadows depend on semi-transparent dark and gray pixels. On a light canvas they look faint, but over a dark navy header those half-opaque gray and pale pixels composite into a muddy halo around the outline.
- **`"png"`** — Output format, aspect ratio, and transparency belong in the tool's UI or API settings, not in the scene description. Your prompt is also structured as a comma-separated tag list rather than priority-ordered natural prose.

---

### Rewritten prompt

*Assuming a 1:1 square mascot sticker with no text, rendered as a flat vector-style illustration for web display.*

> Centered full-body front-facing die-cut mascot sticker of a cute fox mechanic holding a wrench, framed with comfortable breathing room on all four sides. Expressive, friendly pose rendered in flat, solid vector-style color fills with crisp dark outlines: warm orange fur with cream markings on the fox, and slate gray metal on the wrench. Isolated sticker with crisp, solid, fully opaque outer edges forming an even cutout silhouette, lit evenly across the illustration with flat, clean surfaces along the entire perimeter.

---

### Tool settings & how to check the output

1. **Set transparency and format outside the prompt:** Turn on the tool's native transparency option (e.g., `background: transparent`), choose `PNG` or `WebP` RGBA output, and set aspect ratio to `1:1` (or your header slot ratio). Only use terms like `checkerboard, drop shadow, cast shadow, gray halo, background` if your tool provides a separate negative-prompt field or `--no` flag. If you want a classic vinyl sticker rim around the fox, specify `"surrounded by a thick, solid off-white die-cut border"` bound to the sticker itself—not the background.
2. **Verify on opposite grounds and style shadows in CSS:** Preview the exported RGBA file over **both** a light surface (white or cream) **and** your dark navy header color—inspecting the edges zoomed in—because faint fringes and leftover checkerboard pixels hidden on light grounds show up immediately on dark UI. Add any drop shadow afterward in CSS (for example, `filter: drop-shadow(...)` on the `<img>`, which follows the alpha contour). *(Note: this suits a decorative mascot sticker; if the fox becomes your primary scalable logo or 16px favicon, rebuild it as a flat vector SVG.)*
