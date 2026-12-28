### What's wrong with the current prompt

- **Tag-soup buzzwords (`8k`, `ultra realistic`, `masterpiece`, `trending on artstation`, `hyperdetailed`, `cinematic`, `award winning photography`):** Modern image models read natural scene descriptions from front to back rather than tag lists. `trending on artstation` actively pulls toward glossy 3D concept art, and stacking `8k`, `hyperdetailed`, and `ultra realistic` amplifies waxy, over-sharpened micro-contrast instead of natural photography.
- **Contradictory optical cues (`bokeh` vs. `sharp focus`):** Asking for shallow-depth background blur and overall crisp sharpness at the same time makes the model hedge with artificial, patchy focus.
- **No physical camera or light specs:** `warm lighting` names no source, direction, softness, or shadow falloff, so the image flattens into an even amber glow. There is also no focal length, aperture, shot scale, film grain, or matte surface material to ground realism.
- **Unprioritized clutter (`cozy bookstore cafe`, `books`, `latte art`):** With no spatial hierarchy or placement, the model scatters cups, books, and shelves evenly across the entire frame.
- **No dark quiet zone for the white HTML headline:** Nothing pushes the subjects left or reserves a dim, calm, unadorned surface on the right, so white headline text will fight bright highlights, spines, and props for contrast.

---

### Rewritten prompt

> Medium-wide eye-level editorial photograph of an intimate neighborhood bookshop-cafe, composed off-center with all focal details gathered on the left third. On a weathered oak table in the left foreground sits a matte off-white stoneware cup with simple latte art beside a small open paperback with cream uncoated pages and a short stack of worn clothbound books, with dark walnut bookshelves softly receding behind the left half of the frame. Soft, directional late-afternoon window light enters from the far left, skimming the ceramic surface, paper texture, and wood grain before falling off into deep shadow toward the right. Across the right half of the frame lies a calm, deeply shadowed, softly out-of-focus expanse of matte charcoal-brown wood paneling and dim ambient interior space, blank and unadorned, free of signage, lamps, readable spines, or bright specular highlights. Shot on a 35mm lens at f/2.0 for natural shallow depth of field focused on the stoneware cup and book edge, realistic dynamic range, and subtle 35mm film grain. Earthy palette grounded in espresso-brown shadow tones, dark walnut wood, weathered oak, muted linen book covers, and unbleached cream paper.

---

**Practical notes**
- **Tool settings:** Set `16:9` aspect ratio in your generator's UI or API parameters rather than adding it into the prompt prose. If your tool has a dedicated negative-prompt field or `--no` flag, place `text, logos, watermarks` there.
- **Verification check:** Test the generated hero with your real white HTML headline overlaid at both desktop width and narrower cropped viewports to confirm legibility and clearance across the right half before shipping.
