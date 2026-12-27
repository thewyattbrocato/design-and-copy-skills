### What's breaking the current prompt

- **CGI-leaning buzzword soup:** `8k`, `ultra realistic`, `masterpiece`, `trending on artstation`, `hyperdetailed`, and `award winning photography` push modern models away from real photography toward smooth, waxy, over-sharpened CGI aesthetics (especially `trending on artstation`).
- **Abstract mood filler:** `cozy`, `warm lighting`, and `cinematic` omit light source, direction, softness, and color temperature, so the model defaults to flat, glossy amber glow.
- **Conflicting depth cues:** Pairing `bokeh` with `sharp focus` and `hyperdetailed` sends contradictory optical instructions, producing cluttered detail everywhere with artificial-looking blur patches.
- **Unanchored clutter:** Listing `books, latte art` with no shot scale, camera angle, focal-plane hierarchy, or surface textures gives every object equal visual weight across the whole frame.
- **No quiet zone for the white HTML headline:** Nothing pushes the subject left or creates a dark, calm surface on the right, so bright highlights and busy bookshelves fight the white text.
- **Missing parameter separation:** `16:9` needs to be set in your generator's aspect-ratio setting rather than folded into the prompt text.

---

### Rewritten prompt

> An eye-level wide editorial photograph of a quiet neighborhood bookshop-cafe interior, composed with the focal scene anchored on the left third and generous open space across the right side. Resting on a worn oiled oak table in the lower left foreground is a matte cream stoneware cup of latte with delicate microfoam art, beside a small neatly stacked pile of clothbound and matte paper books with softly worn edges. Behind the table along the left side, dark wooden bookshelves line the corner, softly blurred with muted earth-toned book spines. The entire right side of the frame opens into a plain, unadorned dark umber plaster wall in even, deep shadow, completely calm and softly out of focus. Soft overcast daylight enters from a street-facing window to the left, mingling with a faint warm tungsten glow from off-frame left that gently skims the stoneware rim, coffee surface, and oak grain before falling off naturally into low-key shadow across the right half of the frame. Captured on a 35mm lens at f/2.8 with natural color rendering, restrained contrast, and subtle authentic 35mm film grain, holding crisp focus on the cup and foreground books while the shelves and right wall dissolve smoothly. Muted warm palette of espresso brown, aged oak, cream stoneware, and deep umber shadows.

**Tool settings:** `Aspect ratio: 16:9` (pass in API/UI settings, not in the prompt prose). If your generator has a separate negative-prompt field, put `text, logos, watermarks, signage` there instead of inside the main prompt.

---

### Practical notes

1. **Test the live overlay before shipping:** Preview your actual white HTML headline across the right side at both desktop `16:9` and narrower cropped breakpoints to confirm contrast and clearance; add a gentle CSS dark gradient scrim on the right only if the generated shadow runs slightly too light.
2. **Disable auto-enhance modes if available:** If your tool offers a "raw/natural photo" toggle instead of a default stylized/beautify mode, turn it on so the renderer doesn't re-introduce glossy post-processing over the prompt's matte, film-grain cues.
