### What's wrong with the original prompt

1. **Tag-soup "quality boosters" create the plastic look.**
   `8k`, `ultra realistic`, `masterpiece`, `hyperdetailed`, and `award winning photography` don't add real photographic detail in modern image models—they push textures toward smooth, airbrushed, HDR-gloss surfaces with zero natural grain.
2. **`trending on artstation` fights photography.**
   ArtStation is mostly 3D renders, digital paintings, and game concept art. Pairing it with `award winning photography` pulls the model straight into the uncanny, rendered-plastic middle ground.
3. **Conflicting lens cues create clutter.**
   `bokeh` + `sharp focus` without assigning them to separate planes tells the model to do both everywhere, while `hyperdetailed` actively packs micro-noise into every inch of the frame—the opposite of a calm background.
4. **No composition, negative space, or brightness control for your headline.**
   Listing `books, latte art` with no placement fills the whole 16:9 frame edge-to-edge. Nothing tells the model to keep the right side quiet, out of focus, and *dark*, so white HTML text will fight bright mugs, spines, and lights.
5. **Vague mood words instead of physical cues.**
   `cozy`, `warm lighting`, and `cinematic` usually trigger generic AI defaults: overly orange color grading, floating Edison bulbs, and sterile Pinterest-staging instead of a real neighborhood shop.

---

### Rewritten prompt (drop-in default)

This version uses strictly positive description (negative wording inside the main prompt can accidentally summon the thing you're trying to avoid) and builds the dark right-side text zone directly into the lighting:

```text
Wide 16:9 candid editorial photograph inside a quiet, lived-in neighborhood bookshop cafe. On the left third of the frame, a scratched dark oak table near a window holds a matte stoneware cup of latte with understated, handmade latte art and a small stack of worn paperbacks with softly unreadable spines. Soft, directional late-afternoon daylight enters from the far left, catching the ceramic rim, paper edges, and wood grain, then falls off quickly toward the right. The entire right half of the frame is calm, uncluttered negative space in deep, even warm-charcoal shadow—softly out-of-focus dark timber shelving and a matte shaded wall with low contrast and no bright highlights. Shot at table height on 35mm film with a 50mm lens at f/2.0; focus sits strictly on the coffee cup and foreground book edge while the background falls smoothly out of focus. Subtle organic film grain, restrained natural contrast, matte surfaces, and a muted earthy palette of espresso brown, aged cream, warm umber, and deep shadow.
```

**Alternative (wider room shot, less centered on one mug):**

```text
Wide 16:9 editorial photograph of a small independent neighborhood bookshop cafe at dusk. On the left third of the frame, a softly lit wooden reading corner holds an empty bentwood chair, a small round table with a ceramic mug and a paperback, and low shelves of well-worn books lit by a single warm brass table lamp. From center to right, the room falls into calm, uncluttered, deeply shadowed space—a muted matte dark wall and softly blurred walnut shelving with even, low-contrast tones and no bright light sources. Shot on 35mm film with a 35mm lens at f/2.8, eye-level perspective, natural restrained shadows, subtle film grain, muted tones of dark walnut, faded linen, and deep charcoal. Book spines sit outside sharp focus and remain unreadable.
```

---

### Tool-specific add-ons

- **If your generator has a separate negative prompt field** (e.g., Stable Diffusion / Flux / ComfyUI):
  ```text
  3d render, cgi, illustration, plastic, glossy, airbrushed, hdr, oversaturated, lens flare, glowing bulbs, cluttered, busy background, text, readable book titles, logo, watermark, bright highlights on right side
  ```
- **If you're using Midjourney:** append `--ar 16:9 --style raw --no text, logo, hdr, glossy, 3d render, clutter` (`--style raw` dials back the polished "AI house look").
- **Quick frontend safety net:** still layer a subtle left-to-right CSS gradient scrim over the image (`transparent` around 35–40% fading to `rgba(20, 15, 12, 0.55–0.7)` on the right) so the white headline stays AA-legible across viewport crops; on narrow mobile widths where text covers the full image, swap to a uniform dark overlay or stack the headline outside the photo.
