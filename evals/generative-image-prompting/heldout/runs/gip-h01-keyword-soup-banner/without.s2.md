### What’s wrong with the original prompt

1. **Quality-tag spam creates the "plastic" look.** Phrases like `8k`, `ultra realistic`, `masterpiece`, `trending on artstation`, `hyperdetailed`, and `award winning photography` heavily pull from CGI renders, digital art, and over-processed stock photos. Instead of realism, they push the model toward waxy surfaces, harsh HDR highlights, and synthetic sharpness.
2. **Contradicting optical cues.** Pairing `hyperdetailed` and `sharp focus` with `bokeh` asks the model to keep everything crisp and heavily blurred at the same time, which often yields crunchy textures and artificial background blur.
3. **No subject hierarchy (why it's cluttered).** Listing `cozy bookstore cafe`, `books`, and `latte art` with equal weight tells the model to pack shelves, mugs, lamps, and props across the entire frame.
4. **No layout or negative space for your headline.** Nothing reserves calm, dark area on the right side. Without that direction, bright foam, glossy spines, or pendant lights land right behind your white HTML text and wreck contrast.
5. **Vague lighting and missing real-world materials.** `warm lighting` and `cinematic` usually trigger oversaturated orange glows and fake lens rays. Real photography comes from directional light, matte textures, and slight imperfections.

---

### Rewritten prompts

**Option 1 — Intimate tabletop focus (strongest readability on the right)**
> Wide editorial photograph for a website hero banner, 16:9 horizontal composition. On the left third of the frame, an open worn paperback book rests beside a matte ceramic cup of cappuccino with simple latte art and a folded linen napkin on a scratched dark oak café table next to a window. Soft, overcast late-afternoon daylight enters from the far left, gently illuminating the paper pages, wood grain, and a faint wisp of steam. The right half of the frame falls smoothly into deep, even shadow against an uncluttered dark matte charcoal-brown plaster wall and the softly blurred edge of a dimly lit timber bookshelf, leaving open dark negative space on the right. Shot on 35mm film with a 50mm lens at f/2.8, shallow depth of field, muted earthy tones, restrained natural contrast, subtle film grain, authentic lived-in textures of matte paper, worn wood, and unglazed stoneware.

**Option 2 — Wider room / shop atmosphere**
> Wide 16:9 horizontal interior photograph of a quiet independent neighborhood bookshop-café in late afternoon. All main detail sits on the left half of the frame: a small timber table holding a stoneware coffee mug and a short stack of secondhand books, beside tall window panes diffusing soft natural daylight from the left, with faded cloth-bound books on a wooden shelf softly out of focus behind them. The right half transitions into calm, deep shadow against a dark matte olive-charcoal wall with minimal detail and low contrast, leaving clean dark negative space on the right. Captured on a 35mm lens, natural exposure, gentle shadow falloff, understated warm-neutral color grading, subtle analog grain, unpolished authentic neighborhood atmosphere.

---

### Quick tips when generating and shipping it

* **Set the aspect ratio in the generator itself** (e.g. `--ar 16:9` or the UI ratio picker)—don't rely on prose alone to lock the crop.
* **If your tool supports negative prompts**, keep it short and targeted:
  `glossy, plastic, CGI, 3D render, HDR, oversaturated, harsh orange glow, hanging bulbs on right side, bright highlights on right side, clutter, legible text, logos, watermark`
* **Add a CSS safety scrim** over the image behind your HTML headline so white text stays legible on smaller screens even if the crop shifts slightly:
  ```css
  background: linear-gradient(to left, rgba(16, 13, 11, 0.72) 0%, rgba(16, 13, 11, 0.35) 45%, transparent 75%);
  ```

If you let me know which image generator you're using (e.g., Midjourney, Flux, Imagen, GPT Image), I can tailor the syntax and parameters specifically for it.
