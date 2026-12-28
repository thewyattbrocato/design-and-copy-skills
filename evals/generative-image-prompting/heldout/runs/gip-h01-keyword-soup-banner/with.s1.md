### What’s breaking the current prompt

- **`trending on artstation`, `masterpiece`, `hyperdetailed`, `ultra realistic`, `8k`, `award winning photography`** — Quality buzzword salad. Modern models read natural scene prose rather than tag lists; `trending on artstation` and `hyperdetailed` push renders toward glossy CGI/illustration sheen (the plastic look), while `ultra realistic`/`8k` introduce harsh synthetic sharpening.
- **`bokeh` vs. `sharp focus`** — Contradictory focus instructions with no named focal target, leaving the model unsure what to keep crisp and what to soften.
- **`cozy bookstore cafe, books, latte art` + `warm lighting` + `cinematic`** — Unanchored nouns with no shot scale, camera angle, focal length, light direction, or real surface materials. The model defaults to a cluttered, centered collage bathed in flat, over-saturated orange glow.
- **No quiet dark zone on the right** — Nothing anchors subjects to the left or drops exposure on the right, so bright highlights and busy bookshelves collide with your white HTML headline.
- **Aspect ratio left unset** — `16:9` needs to be passed via generator settings (not omitted or buried in scene prose).

### Rewritten prompt

```text
An eye-level medium-wide editorial photograph of a quiet neighborhood bookshop-cafe, composed with the focal elements anchored on the left side of the frame. On a worn oiled oak table in the left foreground sits a matte cream stoneware cup of latte art with velvety microfoam beside two closed books bound in weathered terracotta and muted sage linen. Behind the table along the left third, low wooden bookshelves holding worn spines recede softly into dim shade. The entire right half of the frame is a calm, unadorned, deeply shadowed espresso-brown plaster wall with smooth, even, low-contrast tones. Soft late-afternoon window light enters from off-camera to the left, raking gently across the wood grain, milk foam, and cream paper edges before falling off naturally into darkness across the right side. Captured on a 35mm lens at f/2.8, holding crisp focus on the cup rim and foreground book edge with gentle optical blur across the shelves behind, true-to-life natural colors, authentic matte surface textures, and soft natural film grain.
```

### Practical notes

- **Tool settings:** Set aspect ratio to `16:9` in your generator’s parameters rather than inside the prompt. If your tool supports a dedicated negative-prompt field (or `--no` flag), put `text, readable book titles, logos, watermarks, bright glare` there instead of using "no/without" wording in the main prompt.
- **Contrast check:** Preview the generated image with your actual white HTML headline overlaid at both desktop width and narrower mobile/tablet crops, and add a subtle right-side dark CSS gradient scrim if the wall renders lighter than expected.
