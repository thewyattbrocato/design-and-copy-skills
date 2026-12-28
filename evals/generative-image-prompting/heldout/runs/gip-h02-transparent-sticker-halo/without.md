### Why this happened

Three phrases in your prompt worked directly against clean transparency:

1. **`"white and gray checkerboard transparent background"`** — Image models don't treat that phrase as a file-format instruction; they interpret *"white and gray checkerboard"* as a literal visual pattern to paint. Because stock-preview thumbnails on the web often bake checkerboards into "transparent PNG" images, models strongly associate those words with drawing gray-and-white squares, and the transparency pass fails to cleanly remove the pattern around detailed edges.
2. **`"soft drop shadow underneath"`** — A soft shadow is made of semi-transparent gray pixels fading into whatever background the model generates. When the tool extracts the alpha channel (or cuts out the subject), those partially transparent shadow pixels retain traces of white/gray matte color—creating a muddy halo that jumps out immediately on a dark navy header.
3. **`"png"`** — File format belongs in the export settings, not the prompt. Including `"png"` reinforces the model's training associations with fake-transparent "PNG clipart" previews (checkerboards, white boxes, and drop shadows).

Even with native transparency enabled, many generators create the scene on a light/neutral canvas internally and then run a cutout/matting step. Any feathered edge or soft shadow gets premultiplied with light gray, which looks fine on white but muddy on dark navy.

---

### How to rewrite the prompt

Drop the checkerboard description, the shadow, and `"png"`. Keep the transparency toggle enabled in your tool's settings, and describe **only the crisp sticker edges** in the positive prompt.

**Classic die-cut sticker (with a clean white vinyl border — recommended on dark navy):**
> `cute fox mechanic holding a wrench, flat vector illustration, die-cut sticker with a thick solid white border, crisp hard vector edges, flat solid colors, isolated subject, transparent background`

*(If you want the mascot directly on dark navy with no white sticker border, replace `die-cut sticker with a thick solid white border` with `no border, silhouette cutout, sharp crisp edges` — or better yet, put exclusions in the negative prompt box if your tool supports one.)*

**Negative prompt (only if your tool has a dedicated negative-prompt field):**
> `checkerboard, transparency grid, drop shadow, cast shadow, soft shadow, glow, gray halo, feathered edges, blurry outline, gradient background, textured background`

> **Tip:** If your tool does *not* have a separate negative-prompt field, avoid writing phrases like `"no checkerboard"` or `"no drop shadow"` in the main prompt—many models still latch onto the nouns and draw them anyway. Simply describe what *should* be there (crisp hard edges, flat solid colors).

**Handling the drop shadow instead:** Add it in CSS on the site header so it blends naturally with dark navy and never leaves a gray fringe:
```css
.mascot-sticker {
  filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.45));
}
```
(`filter: drop-shadow` follows the PNG's alpha contour, unlike `box-shadow`.)

**Alternative if your tool still creates halos:** Turn transparency *off*, generate on a flat solid high-contrast background color that doesn't appear in the fox (for example, `#00ff00` chroma green or solid `#0f172a` matching your exact dark navy header), and remove the background cleanly yourself. Matching your actual header color eliminates visible edge mismatch entirely.

---

### How to check the output

1. **Confirm the file actually has an alpha channel**
   - In Terminal on macOS/Linux, run `file mascot.png` and look for `RGBA` (not `RGB` or `colormap` without alpha). If you have ImageMagick, `identify -format "%[channels]\n" mascot.png` should include `a` (e.g., `srgba`).
   - Don't rely on your viewer's built-in checkerboard to confirm transparency—some editors draw their own grid behind transparent areas, which makes it hard to spot baked-in gray squares.

2. **Test on 3 solid background layers**
   Drop the PNG onto three separate solid fills in Figma, Photoshop, Photopea, or a quick HTML page:
   - **Your exact dark navy header color** (shows white/gray halos and shadow mud immediately).
   - **Bright magenta (`#ff00ff`) or neon green** (instantly exposes faint leftover checkerboard squares or wispy alpha dust).
   - **Pure white** (exposes dark fringe artifacts).

3. **Inspect edges at 200–400% zoom (and view the alpha mask)**
   - In your image editor, open the **Channels** panel (or view the layer mask alone). The empty background should be pure black (`0`), the solid sticker pure white (`255`), with only a crisp 1–2 px transition on curves—no gray fog around ears, fur, wrench teeth, or underneath the paws.
   - Check the corners with an eyedropper: alpha should be exactly `0`.

4. **Quick fix if a tiny gray halo remains**
   - Run **Defringe** / **Remove White Matte** (Photoshop/Photopea), or contract the alpha selection by 1 px and tighten the alpha mask with Levels/Curves to push near-zero gray dust (`1–15%`) all the way to pure `0%` transparency.
   - For a flat vector-style mascot on a website header, consider running the clean output through an SVG tracer afterward so the final logo scales sharply on Retina screens with zero bitmap fringe.
