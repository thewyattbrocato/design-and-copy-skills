### Why that happened

Three parts of the prompt caused those artifacts, even with the transparency toggle turned on:

1. **`white and gray checkerboard transparent background`** tells the model to *paint* a checkerboard pattern. In training data, transparent PNG previews are often flattened onto a white-and-gray grid, so the model literally renders those squares as pixels. When the tool then strips the background, remnants of the grid get trapped in the soft/anti-aliased border pixels.
2. **`soft drop shadow underneath`** creates semi-transparent gray pixels extending outside the sticker silhouette. If the background removal doesn't cleanly isolate the shadow—or mixes it with white/gray edge pixels—it turns into a muddy gray halo against dark navy.
3. **`png`** doesn't enable real transparency (your tool's toggle does that). It mostly biases the generator toward web-clipart images—many of which in training data actually have fake checkerboards baked into them.

Finally, any anti-aliasing performed against white or gray leaves semi-opaque boundary pixels blended with white/gray. Those are invisible on light backgrounds, but stand out immediately as a pale or muddy fringe on dark navy.

---

### How to rewrite the prompt

Drop the words `checkerboard`, `transparent background`, `drop shadow`, and `png` from the positive prompt. (Avoid writing *"no checkerboard"* or *"no shadow"* in the positive prompt too—many image models fixate on the named object and draw it anyway. Put exclusions in a dedicated **Negative Prompt** box if your tool has one.)

**Positive prompt (with the transparency toggle on):**
```text
cute fox mechanic mascot holding a wrench, flat vector illustration, die-cut sticker with a crisp solid white outer border, bold flat colors, clean sharp edges, centered with generous margin, fully opaque subject
```

**Negative prompt (only if your tool provides a separate field):**
```text
checkerboard, transparency grid, drop shadow, soft shadow, cast shadow, glow, halo, feathered edges, gray fringe, blurry edges, background pattern, texture, gradients
```

**Two practical tips:**
- **Add the shadow in CSS, not in the image.** Once you have a clean cutout PNG, apply `filter: drop-shadow(...)` on the site header so the shadow blends cleanly into the dark navy without muddy baked-in edges.
- **If the transparency toggle still leaves a fringe:** turn transparency *off*, generate on a flat uniform background matching your header's exact dark navy (so sub-pixel anti-aliased edges blend naturally) or on a flat solid color absent from the mascot, and remove the background yourself with a 1 px choke/defringe. Because it's a flat vector style, you can also trace it to **SVG** for razor-sharp edges at any size.

---

### How to check the output before putting it live

Don't trust an image viewer's default preview—its own transparency grid looks identical to a baked-in checkerboard.

1. **Test on three solid backgrounds** (in Figma, Photopea, Photoshop, or a quick HTML page via DevTools `background`):
   - **Your exact dark navy header hex** — catches gray/white edge halos immediately.
   - **Hot magenta (`#ff00ff`) or bright cyan (`#00ffff`)** — exposes faint baked checkerboard squares, semi-transparent stray pixels, and lingering shadow smudges.
   - **Pure white (`#ffffff`)** — catches leftover dark shadow pixels along the bottom edge.
2. **Zoom in to 400%+ along the sticker border.** A good die-cut edge should transition sharply from solid white border (or outline) to completely empty background in 1–2 pixels, with no gray wash or square grid pattern trailing outward.
3. **Verify the alpha channel itself** (optional quick check with Python + Pillow):
   ```python
   from PIL import Image

   im = Image.open("sticker.png")
   print("mode:", im.mode, "top-left pixel:", im.getpixel((0, 0)))
   alpha = im.getchannel("A") if im.mode == "RGBA" else None
   if alpha:
       # Expect only a thin band of semi-transparent anti-aliased pixels
       mid = sum(1 for a in alpha.getdata() if 0 < a < 255)
       total = im.width * im.height
       print(f"semi-transparent pixels: {mid}/{total} ({mid/total:.2%})")
   ```
   You want `mode: RGBA`, transparent corners `(..., 0)`, and a very small percentage of semi-transparent pixels (just the anti-aliased edge, not a wide halo or grid). If the existing fox art itself is already great, you can rescue it without regenerating by re-cutting along the white border with a 1–2 px inward choke/defringe, or vectorizing it to SVG.
