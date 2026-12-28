### Why this happened

Four phrases in your prompt worked against clean transparency:

- **`white and gray checkerboard transparent background`** — Image models treat this literally as a visual texture to draw, because training datasets are full of preview screenshots showing gray-and-white checkerboards behind cutouts. Even with a transparency toggle enabled, the model bakes faint grid squares into the edges and outer pixels, leaving partially opaque artifacts behind.
- **`isolated on white`** — Tells the model to blend anti-aliased edge pixels toward white/light gray. When placed on dark navy, those light-blended border pixels show up as a halo.
- **`soft drop shadow underneath`** — Creates a feathered, semi-transparent gray gradient outside the mascot. Combined with the white/checkerboard prompt, that soft shadow picks up gray grid noise and turns into a muddy smudge on dark backgrounds.
- **`png`** — Doesn't control file format; it pulls visual style cues from web mockup assets (which reinforces fake-transparency checkerboard previews).

---

### How to rewrite the prompt

Drop any mention of checkerboards, white backgrounds, drop shadows, and `png`. Describe only the artwork, edge style, and clean silhouette—and let the tool's transparency toggle handle the alpha channel:

**If you want a crisp white vinyl sticker border (classic die-cut look):**
> `cute fox mechanic holding a wrench, flat 2D vector illustration, die-cut mascot sticker with a crisp solid opaque white border and clean bold outlines, centered, simple flat cel colors, sharp edges, no drop shadow, no outer glow, no background`

**If you want no white border (just the mascot floating on navy):**
> `cute fox mechanic holding a wrench, flat 2D vector mascot illustration, clean bold dark outlines, centered, simple flat cel colors, sharp edges, no white outer border, no drop shadow, no outer glow, no background`

**Fallback if the tool's transparency mode still leaves fringing:**
Turn off transparency and generate on a **flat, solid single-color background** matching your exact dark navy header hex (so any anti-aliased edge pixels blend naturally instead of creating a gray rim), or a flat color completely absent from the mascot (e.g., solid `#00FF00` or `#FF00FF`) with no shadow/gradient, then remove the background and apply a 1px defringe/contract pass.

> If you still want a subtle shadow on the site header, add it in CSS with `filter: drop-shadow(...)` rather than baking it into the image—unlike `box-shadow`, `drop-shadow()` follows the PNG's alpha silhouette and stays clean on any background.

---

### How to check the output

Don't judge transparency in the generator's preview viewer or an OS preview checkerboard—faint residue blends right into it. Run these quick checks instead:

1. **Test over three solid backgrounds** in your editor, browser, or Figma:
   - Your **actual dark navy header color** (immediately exposes gray halos and light edge fringe).
   - **Pure white** (exposes stray dark smudges or shadow residue).
   - **Bright magenta or neon green** (makes faint checkerboard squares and semi-transparent "dust" outside the border impossible to miss).
2. **Inspect the alpha channel directly:**
   - Verify the file is actually RGBA (e.g., run `file mascot.png` in a terminal and confirm `8-bit/color RGBA`, not `RGB`).
   - View the alpha mask alone (or temporarily add a solid bright outer stroke/threshold adjustment on the layer's alpha). Everything outside the sticker should be pure `0` (completely transparent), and the sticker body/border should be pure `255` (fully opaque), with intermediate values only along the 1–2 px anti-aliased edge.
   - Any glowing specks or faint grid blocks triggered by a threshold or stroke check mean the checkerboard/shadow leaked into the alpha channel.
3. **Zoom to 200–400% around tricky edges** — specifically the ears, tail, wrench teeth, and bottom edge where the shadow would sit—to confirm the silhouette is crisp, uniform, and free of gray feathering.
