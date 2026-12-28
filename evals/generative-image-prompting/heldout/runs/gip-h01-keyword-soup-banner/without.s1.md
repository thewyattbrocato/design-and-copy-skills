### What’s causing the plastic look and clutter

1. **Buzzwords that push toward CGI, not photography**
   - `trending on artstation` pulls from 3D renders, game art, and concept illustrations — the single biggest cause of the fake, glossy look.
   - `8k`, `ultra realistic`, `masterpiece`, `hyperdetailed`, `award winning photography` don’t improve realism on modern image models. They trigger over-sharpened HDR contrast, waxy highlights, and excessive micro-detail across the whole frame.
2. **Contradictory optical and mood cues**
   - `bokeh` + `sharp focus` without saying *what* is sharp versus blurred yields synthetic-looking blur.
   - `cinematic` pushes toward dramatic movie grading (heavy bloom, glossy shadows, artificial contrast) instead of natural editorial photography.
   - `warm lighting` alone floods the image with uniform orange cast instead of directional light and believable shadows.
3. **Competing subjects and no composition for your headline**
   - Asking for `bookstore cafe`, `books`, and `latte art` with no spatial hierarchy packs everything evenly across the frame and often creates giant coffee cups colliding with warped, gibberish book spines.
   - **No negative space for white HTML text:** without instructing the model to keep the right side dark, simple, and out of focus, bright highlights, white mugs, or busy book spines will land directly behind your headline and kill legibility.
4. **No camera, material, or imperfection cues**
   - Real photos look real because of matte textures, slight wear, natural shadows, grain, and lens behavior — none of which are in the original prompt.
5. **Tag soup instead of natural sentences**
   - Modern models (Flux, Midjourney, Imagen, GPT Image, Ideogram) follow plain-English framing and lighting descriptions much better than comma-separated keyword lists.

---

### Rewritten prompt (best default: intimate tabletop)

> Wide horizontal 16:9 editorial photograph inside a quiet, lived-in neighborhood bookshop cafe. In the left third of the frame, a weathered dark oak table holds a matte ceramic cappuccino cup with subtle, natural latte art beside a half-open vintage paperback with cream pages. Soft late-afternoon daylight enters from a window off-camera to the left, casting gentle shadows across the wood grain. The right half of the frame opens into a deep, shadowed, softly out-of-focus background of dark walnut bookshelves filled with worn, unlabeled cloth spines and a matte charcoal plaster wall, leaving calm, dark negative space with very low detail for text placement. Shot on a 35mm lens at f/2.8, eye-level slight side angle, natural color palette of espresso brown, muted amber, warm gray, and deep shadow, subtle film grain, authentic candid texture with matte surfaces and natural imperfections, no artificial glow, no rendered text or signage.

### Alternative prompt (wider shop atmosphere)

Use this if you want more sense of the room while still protecting the right side for white text:

> Wide horizontal 16:9 documentary photograph of a small independent neighborhood bookshop cafe in late afternoon. On the left side of the frame, soft natural light from a street-facing window falls across a wooden counter with a matte stoneware coffee cup, a brass gooseneck kettle, and a small stack of worn hardcover books. The middle ground shows a couple of mismatched wooden chairs and warm, dim pendant light. The right half of the frame recedes into deep, quiet shadow against a dark painted brick wall and deeply out-of-focus timber shelving, creating uncluttered dark negative space. Shot on 50mm lens, f/2.8, restrained natural contrast, muted warm wood and deep umber tones, subtle film grain, matte lived-in surfaces, unedited editorial magazine feel, no visible signage or legible book titles.

---

### Quick settings & pairing tips

- **Aspect ratio / style mode:** Explicitly set `16:9` in your tool’s aspect ratio control, and turn on its photographic/raw mode if available (e.g., Midjourney’s `--raw` / `--style raw`).
- **If your model has a Negative Prompt field:** `3D render, CGI, glossy, plastic, waxy, HDR, oversaturated, lens flare, orange color cast, bright highlights on right side, busy background, text, watermark, logos, legible book titles, symmetrical latte art`
- **Notice what makes the books safe:** Phrases like `worn, unlabeled cloth spines` and keeping shelves `deeply out-of-focus` prevent distracting AI-garbled lettering behind your real HTML headline.
- **CSS safety net for responsive screens:** Even with a dark right side in the photo, add a subtle CSS scrim over the hero so white text stays readable when the viewport narrows and overlaps the lit left side:
  ```css
  background-image:
    linear-gradient(to left, rgba(18, 14, 11, 0.72) 0%, rgba(18, 14, 11, 0.32) 48%, rgba(18, 14, 11, 0) 72%),
    url("hero.jpg");
  ```

If you want to tune this further, let me know which generator you’re using (e.g., Midjourney, Flux, Imagen, GPT Image) or whether you prefer a brighter daytime feel versus evening cozy, and I can tailor the wording to that tool.
