### What is breaking your current prompt

- **CGI and buzzword tags (`8k`, `ultra realistic`, `masterpiece`, `trending on artstation`, `hyperdetailed`, `cinematic`, `award winning photography`):** Modern image models read priority-ordered natural prose, not tag lists. `trending on artstation` pulls results directly toward digital concept art and 3D renders, which is the main driver of the plastic sheen; the quality buzzwords replace real optical and surface cues with waxy over-smoothing and artificial micro-contrast.
- **Contradictory optical cues (`bokeh`, `sharp focus`, `hyperdetailed`):** Asking for shallow-depth blur alongside frame-wide sharpness and extreme detail forces the model to over-sharpen busy textures everywhere, producing clutter and synthetic crispness.
- **Vague lighting and materials (`warm lighting`, `books`, `latte art`, `cozy bookstore cafe`):** Without a named light source, direction, softness, focal length, or material finish, the model falls back on flat amber glow, glossy highlights, and piles of filler props.
- **Missing layout and overlay safe zone:** Nothing anchors the subject or reserves dark, calm space for your white HTML headline on the right, so detail and bright highlights scatter across the whole frame.

### Rewritten prompt

```text
Medium-wide eye-level three-quarter editorial photograph of a matte off-white stoneware mug of coffee with delicate rosetta latte art on a matching saucer, resting beside a low stack of three closed, worn cloth-bound books in muted olive, navy, and rust, all positioned in the left third of the frame. The mug and books sit on a weathered dark walnut table inside a quiet neighborhood bookshop-cafe, with softly blurred dark timber bookshelves tucked behind the left third. The entire right half of the frame opens onto a smooth, unadorned, deeply shadowed matte charcoal-brown plaster wall. Diffused late-afternoon daylight enters from a side window just off-frame to the left, glancing gently across the stoneware glaze, fine microfoam, woven book cloth, and scuffed wood grain, then falling off smoothly to the right so the right half stays evenly dark and calm. Captured on a 50mm lens at f/2.8 with crisp focus on the mug rim and nearest book edges, gentle background falloff, restrained natural warmth, soft matte shadows, and subtle 35mm film grain.
```

### Two practical notes

- **Tool settings (kept out of the prompt prose):** Set the aspect ratio to `16:9` and export as WebP or JPEG in your generator's settings. Only if your tool has a dedicated negative-prompt field or `--no` flag, place `text, typography, logos, watermarks, signage, bright highlights, CGI, plastic sheen` there.
- **Pre-launch check:** Test the image directly underneath your real white HTML headline (including on narrower viewports and crops) to confirm contrast and spacing across the right half; add a subtle dark left-to-right CSS gradient overlay only if any background highlights bleed behind the text.
