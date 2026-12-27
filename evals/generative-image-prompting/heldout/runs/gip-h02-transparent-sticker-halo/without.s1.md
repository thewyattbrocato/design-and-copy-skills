### Why it happened

Three phrases in your prompt worked directly against the tool's transparency toggle:

1. **`white and gray checkerboard transparent background`**
   Image models don't think of a checkerboard as "empty space"—they treat it as a visual texture learned from stock sites and PNG preview thumbnails. Asking for it instructs the model to literally paint gray-and-white squares into the pixels. Even with transparency enabled, the tool's cutout step often fails to strip every square near the border, baking faint squares into the edges and tight gaps (like around the wrench).
2. **`png`**
   File format is controlled by the export setting, not the prompt. In training data, the word `png` heavily correlates with "free PNG" clip-art previews that have fake checkerboards baked right into them.
3. **`soft drop shadow underneath`**
   A soft shadow is made of semi-transparent gray pixels mixed with the background behind it. When the background gets stripped, the remaining edge pixels are either left partly opaque with light/gray background color trapped in them (white-matte contamination), or clipped unevenly by the cutout mask. Against a white canvas that looks fine; on **dark navy**, it shows up as a muddy gray halo.

---

### How to rewrite the prompt

Drop every word about transparency, checkerboards, shadows, and file formats. Be explicit about a **solid, crisp die-cut border**, flat fills, and **no shadow**.

#### Option 1: Using the tool's transparency toggle
> `cute fox mechanic holding a wrench, die-cut sticker with a thick solid crisp white border, flat vector-style illustration, bold clean dark outlines, flat solid colors, no drop shadow, no cast shadow, no checkerboard, no background elements, no texture, centered with generous padding`

*(If the tool has a **Negative Prompt** field, move the exclusions there: `checkerboard, grid, transparent pattern, drop shadow, cast shadow, glow, blur, vignette, gradients, anti-aliased fringe, watermark, mock-up`.)*

#### Option 2: More reliable workaround (solid background + clean cutout)
Because many "transparent" toggles just run auto-removal on a generated image, you often get cleaner edges by turning transparency **off** and generating on a **single flat background color** that isn't used in the fox—then removing it afterward:

- **Don't use white** if you want a white die-cut border (the remover will eat into the border or blur the transition).
- **Use a flat solid color matching your header** (e.g., `flat solid #0F1B2D dark navy background`) if the sticker only lives on that header—any stray 1-pixel anti-aliasing blends seamlessly instead of turning gray.
- Or use a **flat solid contrasting color** (e.g., bright slate/blue-gray or chroma green if the fox has no green) if it needs to sit on multiple backgrounds, then apply a quick 1 px defringe/contract when removing the color so zero color spill remains.

> `cute fox mechanic holding a wrench, die-cut sticker with a thick solid crisp white border, flat vector-style illustration, bold clean dark outlines, flat solid colors, isolated on a completely flat solid #0F1B2D background, no drop shadow, no gradients, no texture, centered with generous padding`

*(Tip: apply the drop shadow in CSS instead of baking it into the image. `filter: drop-shadow(...)` follows the PNG's actual alpha cutout—unlike `box-shadow`, which draws a rectangle—and blends cleanly onto dark navy or any other background.)*

```css
.mascot-sticker {
  filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.35));
}
```

If this mascot will also be used at larger sizes or printed as real shop stickers, running the flat illustration through a vector tracer (to SVG) removes raster edge halos permanently.

---

### How to check the output before putting it live

Don't trust the viewer's default gray checkerboard—it hides baked-in squares and light halos.

1. **Test against extreme solid backgrounds.**
   Drop the PNG into your browser (or an image editor layer) over:
   - Your **exact dark navy header color** (shows light/gray halos immediately)
   - **Bright magenta (`#FF00FF`) or neon green** (makes baked checkerboards, white specks, and stray alpha pixels pop right out)
   - **Pure white (`#FFFFFF`)** (catches dark fringes or clipped white border edges)
   *(Quick sanity check: when you zoom in, a real transparency preview grid stays fixed in size, while a baked checkerboard zooms in and scales with the art.)*

2. **Zoom to 400–800% on problem zones.**
   Check the outer edge of the white die-cut border, fine tips (ears, wrench jaws, tail), and enclosed gaps (between arms/wrench and torso) for:
   - Faint square grids trapped in semi-transparent pixels
   - Feathered gray pixels lingering outside the solid white border
   - Chunks bitten out of the white border

3. **Confirm a real alpha channel and inspect the corner/edge pixels.**
   Open the file in your editor and view the **alpha mask alone**—the background should be solid pure black (`0`), the sticker solid pure white (`255`), with only a razor-thin transition right on the border. You can also run a quick sanity check from the command line if you have Python + Pillow installed:

   ```bash
   python3 -c "
   from PIL import Image
   im = Image.open('sticker.png')
   print('Mode:', im.mode, 'Size:', im.size)
   if im.mode == 'RGBA':
       w, h = im.size
       print('Corners:', [im.getpixel(p) for p in [(0,0), (w-1,0), (0,h-1), (w-1,h-1)]])
       alpha = im.getchannel('A')
       semi = sum(1 for a in alpha.getdata() if 0 < a < 255)
       print('Semi-transparent pixels:', semi)
   "
   ```

   - `Mode` should be `RGBA` (not `RGB`).
   - All four corners should be `(r, g, b, 0)` (ideally `alpha = 0`).
   - If `Semi-transparent pixels` is unusually high for a flat sticker, you still have a baked shadow, soft glow, or hazy checkerboard left in the image.

4. **Quick rescue if you already like the fox.**
   If you don't want to regenerate: open the PNG in an editor, select the white/opaque sticker silhouette, **contract/choke the selection by 1–2 px**, invert and delete everything outside it, then run **defringe / remove white matte** (or simply place a clean solid white vector stroke right behind the trimmed fox to recreate a razor-sharp die-cut border).
