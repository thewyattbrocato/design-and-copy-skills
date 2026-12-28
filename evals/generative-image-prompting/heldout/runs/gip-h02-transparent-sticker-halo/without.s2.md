Your prompt asked the model to draw the exact artifacts you ended up seeing—even with transparency turned on.

### Why it happened

Four phrases in your original prompt caused the checkerboard and gray halo:

1. **`isolated on white and gray checkerboard transparent background`**
   The gray-and-white checkerboard is just an editor UI convention for *empty space*, not a transparent background. Image models are trained on screenshots and stock previews that literally have checkerboard squares drawn into the pixels, so naming it tells the model to paint that pattern—leaving faint grid squares baked near the edges where the tool's transparency step couldn't cleanly separate them from the sticker.
2. **`png`**
   Text prompts don't control file format, and `"png"` biases the model toward web graphics labeled "transparent PNG"—a huge share of which are *fake* PNGs with baked-in checkerboards and dirty borders.
3. **`soft drop shadow underneath`**
   A soft shadow is made of semi-transparent dark/neutral pixels fading into a light background. When rendered on white/checkerboard and then matted out, those feathered pixels get contaminated with light gray/white RGB values. On white they look like a shadow; on dark navy they look like a **muddy gray halo**.
4. **`white` backdrop + `flat vector sticker` edge matting**
   Most AI "transparency" features generate an image on a light canvas and then run background removal afterward. Any soft anti-aliased edge or faint shadow blends into the white/gray canvas, leaving a light fringe around the border that disappears on light previews and jumps out immediately on dark navy. (Separately, `"flat vector"` conflicts slightly with `"soft drop shadow"`, nudging edges softer than a true die-cut contour—and AI image generators still output raster pixels, not true vectors.)

---

### How to rewrite the prompt

Let the tool's transparency toggle handle transparency—don't describe a background, file format, or shadow in the prompt. Also avoid writing `"no checkerboard"` or `"no drop shadow"` inside the **main** prompt; many models latch onto the nouns anyway and still draw them. Put exclusions only in a dedicated **negative prompt** field if your tool has one.

**Main prompt (with transparency enabled):**
> Cute fox mechanic mascot holding a wrench, bike repair shop character, flat vector-style illustration, bold clean dark outlines, solid flat colors, die-cut sticker with a uniform opaque white contour border, crisp hard-edged silhouette, centered with generous margin

*(If you don't want a white sticker border on the dark navy header, swap `die-cut sticker with a uniform opaque white contour border` for `character cutout with no outer border`.)*

**Negative prompt (only if your tool has a separate field for it):**
> checkerboard, transparency grid, fake png, drop shadow, cast shadow, ambient shadow, outer glow, gray halo, feathered edges, gradient background, texture, watermark, text

**Two practical upgrades:**
- **Add the drop shadow in CSS, not the PNG.** Use `filter: drop-shadow(...)` on the `<img>` instead of `box-shadow`—it traces the sticker's actual transparent silhouette cleanly against dark navy:
  ```css
  .header-mascot {
    filter: drop-shadow(0 6px 12px rgba(0, 0, 0, 0.35));
  }
  ```
- **Fallback if native transparency still leaves a fringe:** Turn transparency *off* and generate on a solid, flat dark navy background matching your header color (or a single flat high-contrast key color like pure green `#00FF00` only if the mascot has no green). Remove the background afterward and apply a 1–2 px **de-fringe / remove matte** (in Photopea, Photoshop, or GIMP). Even if a tiny edge pixel survives removal against a matching navy matte, it won't glow gray on the header.
- **For permanently crisp edges:** Once you like the mascot, convert/trace the flat-color output to an **SVG**—you'll eliminate raster halos and scaling blur on Retina headers for good.

---

### How to check the output PNG

Never trust an editor's default checkerboard preview—faint gray squares and halos blend right into it.

#### 1. Visual background stress test (zoom to 200–400%)
Drop the PNG over **three flat solid backgrounds** (in Figma, Photopea, Canva, or a quick HTML page):
- **Your exact dark navy header hex** — catches white/gray fringes and leftover light checker pixels.
- **Bright magenta (`#FF00FF`) or neon green (`#00FF00`)** — immediately exposes ghost shadows, stray dust pixels, and baked checkerboard squares.
- **Pure white (`#FFFFFF`)** — catches dark dirt/shadow smudges if you ever reuse the sticker on light pages.

Inspect around tight spots (wrench teeth, ears, tail, and bottom edge where a shadow would sit).

#### 2. Inspect the real alpha channel (GUI or quick CLI check)
Confirm it is a real `RGBA` PNG with clean `0` (transparent) and `255` (opaque) values—not an opaque `RGB` image or one full of faint partial-alpha haze:

- **In Photopea / Photoshop / GIMP:** View the **Alpha channel** directly as grayscale (pure black outside, pure white inside, only a razor-thin 1–2 px gray contour line right on the outer edge).
- **Quick command-line check:**
  ```bash
  file sticker.png
  ```
  Look for **`RGBA`**, not `RGB`.
- **Quantify stray transparency and baked edges with Python (Pillow):**
  ```python
  from PIL import Image

  img = Image.open("sticker.png")
  print("Mode:", img.mode, "Size:", img.size)  # Should be RGBA before converting

  rgba = img.convert("RGBA")
  alpha = rgba.getchannel("A")

  corners = [rgba.getpixel(p) for p in [
      (0, 0), (img.width - 1, 0),
      (0, img.height - 1), (img.width - 1, img.height - 1),
  ]]
  print("Corner RGBA:", corners)  # Expect alpha == 0 on all four

  hist = alpha.histogram()
  total = img.width * img.height
  print(f"Transparent (0):   {hist[0] / total:.1%}")
  print(f"Partial (1..254):  {sum(hist[1:255]) / total:.2%}")  # ~0.5-2% for crisp edges; >5% = haze/shadow
  print(f"Opaque (255):      {hist[255] / total:.1%}")
  print("Alpha bbox:", alpha.getbbox())  # If (0, 0, w, h), stray pixels touch the frame edge
  ```

**What "good" looks like:**
- `Mode: RGBA` and all four corners have alpha `0`.
- **Partial-alpha pixels** sit roughly in the **~0.5–2%** range (just the thin anti-aliased edge). Much higher usually means leftover drop shadow, glow, or semi-transparent checkerboard noise.
- **`alpha.getbbox()`** is inset from `(0, 0, width, height)` with no stray pixels touching the edges—otherwise CSS `drop-shadow()` and header alignment will act strangely.

#### Quick salvage option
If you already love the fox art and just want to clean up the current PNG without regenerating, open it in Photopea/Photoshop/GIMP, select the solid sticker border, **contract the selection by 1–2 px**, invert, and delete—then trim transparent margins cleanly around the cutout. That strips baked checkerboard noise and the muddy shadow fringe in one pass.
