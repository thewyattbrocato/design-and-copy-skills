### What's wrong with the original prompt

1. **AI/CGI buzzwords create the plastic look.**
   `trending on artstation` pulls heavily toward glossy 3D renders and concept art instead of real photography—the single biggest cause of waxy surfaces and oversaturated orange/teal lighting. `8k`, `ultra realistic`, `masterpiece`, and `award winning photography` don't improve realism; they mostly bias generators toward over-processed HDR stock imagery.
2. **`hyperdetailed` causes clutter.**
   It tells the model to pack high-frequency detail into every corner of the frame, which works directly against a calm background and fights your HTML text for attention.
3. **Contradictory focus cues.**
   `bokeh` asks for a soft, out-of-focus background while `sharp focus` and `hyperdetailed` push for crispness everywhere, without specifying *what* is sharp. The model splits the difference with odd, shiny, over-sharpened clutter.
4. **No layout or light falloff for white text on the right.**
   Without telling the model where to put the subject and where to leave dark, quiet space, it spreads bright mugs, fairy lights, and busy book spines across the whole 16:9 frame—leaving white headlines unreadable.
5. **No real-world materials or directional light.**
   `warm lighting` tends to produce a flat orange glow across the entire room. Real photos get warmth and depth from a single motivated light source (like a side window), matte textures, shadows, and small imperfections.
6. **Risk of garbled book text.**
   Unfocused or tightly specified bookshelves fill frames with distracting pseudo-letters unless you explicitly push the shelves out of focus or out of the primary area.

---

### Rewritten prompt (ready to paste)

> Wide 16:9 horizontal editorial photograph inside a quiet, lived-in neighborhood bookshop cafe. On the left third of the frame, a weathered walnut window table holds a single matte stoneware cup of latte with simple, slightly imperfect milk foam, a small brass spoon on a ceramic saucer, and an open worn paperback beside a wooden bookshelf filled with older books blurred beyond legibility. The entire right half of the frame is expansive, deeply shadowed, low-contrast negative space: a dark matte olive-plaster wall receding into the quiet unlit back corner of the shop, heavily out of focus and free of bright highlights or busy objects. Soft, directional late-afternoon daylight spills in from a window on the left, skimming across the scratched wood grain, creased paper pages, and ceramic texture, then falling off naturally into rich charcoal shadows toward the right. Shot from seated table height on a 35mm lens at f/2.8, natural shallow depth of field focused strictly on the cup rim and open book edge, with everything behind and to the right smoothly out of focus. Muted, grounded palette of walnut brown, deep olive, charcoal shadow, and warm cream. Authentic documentary photography with natural contrast, subtle film grain, matte imperfect surfaces, and unpolished real-world charm.

*(Notice it intentionally avoids saying "website," "hero banner," or "headline text"—some generators literally render fake webpage UI or mock typography when they see those words.)*

---

### Optional negative prompt / exclusions

If your tool has a negative prompt box (or `--no` in Midjourney), add:

```text
text, typography, letters, logos, signage, fairy lights, string lights, neon, glossy plastic, CGI, 3D render, HDR, oversaturated orange, bright bokeh orbs, harsh spotlights, cluttered background, watermark
```

For Midjourney, append `--ar 16:9 --style raw` (lower stylize, e.g. `--s 100`, also helps avoid the glossy AI look).

---

### Darker / rainier-evening alternative

If you want dusk lamplight instead of daylight:

> Wide 16:9 horizontal documentary photograph of an intimate neighborhood bookshop cafe on a rainy evening. On the left third, a dimly lit oak table next to a rain-streaked dark window holds a matte ceramic latte mug with soft natural foam and a stacked pair of worn clothbound books, illuminated by a single low, shaded brass table lamp casting a small warm pool of light. Behind it, timber shelves recede into heavy blur with no legible titles. The entire right half of the frame is deep, calm, uncluttered darkness—a softly out-of-focus matte charcoal wall and quiet unlit alcove with minimal contrast and no light fixtures. Captured from eye level on a 50mm lens at f/2.0, focus only on the rim of the mug. Natural low-light contrast, subtle film grain, muted warm tungsten on the left fading smoothly into cool dark shadow on the right, matte unpolished surfaces.

---

### Quick web layout tip

Keep the text legible across screen sizes (where `object-fit: cover` shifts the crop on mobile or narrow laptops) by layering a subtle CSS scrim over the image instead of relying only on the photo's darkness:

```css
background:
  linear-gradient(to left, rgba(18, 16, 14, 0.72) 0%, rgba(18, 16, 14, 0.35) 45%, rgba(18, 16, 14, 0) 72%),
  url("hero.jpg") left center / cover no-repeat;
```

Anchoring `left center` ensures the cup and books stay visible as the viewport narrows, while the right-side scrim keeps the white headline readable.
