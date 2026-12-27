### Why this happened

1. **You told the model to draw a checkerboard.** Image generators treat background wording as visual content, not file metadata. Because editing tools display transparency as a white-and-gray grid, `white and gray checkerboard transparent background` literally prompts the model to paint gray and white squares. Even with transparency mode turned on, residual squares get blended into the edge pixels and baked into the PNG.
2. **`png` reinforces the fake-transparency look.** Generators don't use the word `png` to choose a file format; in training data, "png" frequently co-occurs with stock "cutout" images that have baked-in checkerboards and messy knockouts.
3. **The baked drop shadow turns muddy on navy.** `soft drop shadow underneath` creates a cloud of semi-transparent gray pixels that look soft on white but read as a dull smudge over dark navy—and confuse automatic background-removal passes into keeping extra gray haze around the border.
4. **Light edge fringing (alpha halo).** When anti-aliased edges blend against a white/gray backdrop before being knocked out to alpha, the border keeps partially transparent light-gray/off-white pixels. Put over dark navy, that thin mixed band shows up as a muddy gray rim around the sticker.

*(Also note: `flat vector` produces a flat-shaded **style** in raster pixels, not an actual SVG, so edges are still anti-aliased pixels unless traced.)*

---

### How to rewrite the prompt

#### 1. Main prompt (with the tool's transparency toggle ON)
Remove `white and gray checkerboard`, `soft drop shadow underneath`, and `png`, and ask for crisp, opaque, hard-edged art with padding:

```text
cute fox mechanic mascot holding a wrench, flat 2D vector-style illustration, bold dark outlines, solid flat colors, thick solid white die-cut sticker border with crisp hard edges, centered with generous margin on all sides, isolated on a plain transparent background
```

- Remove `thick solid white die-cut sticker border` if you want the fox silhouette directly against the navy header with no white rim.
- **If the checkerboard still appears**, drop `isolated on a plain transparent background` completely and rely *only* on the tool's transparency toggle (some models still hallucinate a grid from the word `transparent`).

#### 2. Negative prompt field (only if your tool has a separate box)
Don't put "no X" clauses inside the main prompt—many generators ignore negation and end up drawing the thing you named. Put exclusions in a dedicated **Negative Prompt** field if available:

```text
checkerboard, transparency grid, drop shadow, cast shadow, soft shadow, outer glow, halo, feathered edges, gray border, textured background, cropped edges
```

#### 3. Add the shadow in CSS, not in the image
Apply the shadow directly in the browser so it composites cleanly against dark navy without baking gray pixels into the PNG. Use `filter: drop-shadow(...)` (not `box-shadow`, which draws a rectangle):

```css
.mascot-sticker {
  filter: drop-shadow(0 4px 8px rgba(0, 0, 0, 0.35));
}
```

#### 4. Fallback if native transparency keeps leaving halos
Turn **off** transparency generation and ask for a flat, uniform solid backdrop color that does *not* appear anywhere in the fox, wrench, or sticker border (for example, solid `#00FF00` green or `#FF00FF` magenta—avoid white if you have a white die-cut border, and avoid gray near a metal wrench). Then key out that single flat color with a 1–2 px choke/defringe pass—or trace the flat art to SVG for zero raster fringe at any size. *(If the sticker will only ever sit on your exact header, matching the header's navy hex also eliminates halos, though it won't be reusable on other backgrounds.)*

---

### How to check the output

1. **Test on three contrasting backgrounds at 200–400% zoom:**
   - **Your actual dark navy header hex** — exposes light-gray fringing, residual white pixels, and muddy shadow haze.
   - **Pure white (`#FFFFFF`)** — exposes dark halos and leftover shadow smudges.
   - **Bright magenta (`#FF00FF`)** — exposes faint checkerboard squares and stray semi-transparent pixels immediately.
   - Check *enclosed gaps* (between the wrench, ears, tail, and legs), where background-removal passes most often miss patches.

2. **Verify true RGBA transparency and inspect the alpha channel.**
   First confirm the file actually has an alpha channel (`RGBA`, not `RGB`):
   ```bash
   file sticker.png
   ```
   Then check for hidden low-alpha residue (faint grid/shadow pixels) and export the alpha mask to inspect it visually:
   ```python
   from PIL import Image

   img = Image.open("sticker.png")
   assert img.mode == "RGBA", f"Expected RGBA, got {img.mode}"
   alpha = img.getchannel("A")
   w, h = img.size

   print("size:", (w, h))
   print("alpha extrema:", alpha.getextrema())  # Expect (0, 255)
   print("corners:", [alpha.getpixel(p) for p in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]])  # Expect all 0

   nz_bbox = alpha.point(lambda a: 255 if a > 0 else 0).getbbox()
   solid_bbox = alpha.point(lambda a: 255 if a > 200 else 0).getbbox()
   print("nonzero bbox:", nz_bbox)
   print("solid bbox:  ", solid_bbox)

   hist = alpha.histogram()
   print("low-alpha pixels (1..40):", sum(hist[1:41]))
   alpha.save("alpha_mask.png")
   ```
   - **What you want:** corners all `0`; `nonzero bbox` only ~1–3 px larger than `solid bbox` (normal anti-aliasing); minimal `1..40` pixels; and a clean, solid-white silhouette on a pure-black background when you open `alpha_mask.png` (no faint gray apron or faint squares).
   - **Red flag:** if `nonzero bbox` extends far past `solid bbox`—especially downward—there is still a shadow or checkerboard residue baked in.

3. **Check padding and resolution:** confirm the bbox doesn't touch `0`, `w`, or `h` (nothing clipped), and make sure the asset is at least **2×** its rendered CSS pixel size for sharp Retina display (or convert to SVG if it's truly flat color).

4. **If you already love the generated fox** and don't want to regenerate, salvage it by contracting ("choking") the alpha mask inward by 1–2 px, applying a color-decontamination/defringe pass on the border pixels (in Photoshop/Affinity/GIMP), or running it through a clean vector tracer.
