### What's wrong with the original prompt

- **`trending on artstation`, `masterpiece`, `ultra realistic`, `hyperdetailed`, `8k`, `award winning photography`** — Tag-soup buzzwords instead of photographic cues. `trending on artstation` and `masterpiece` pull the output toward glossy CGI/concept art (the plastic look), while `hyperdetailed` packs every surface with competing micro-texture (the clutter).
- **`warm lighting` and `cinematic`** — Too vague; without a light source, direction, or falloff, the generator floods the frame evenly with saturated orange glow.
- **`bokeh` + `sharp focus`** — Conflicting optical instructions with no focal length, aperture, or named focal plane.
- **No shot scale, spatial hierarchy, or material textures** — Naming `books` and `latte art` side by side without placement lets them compete across the entire frame, and omitting matte real-world surfaces encourages waxy specular sheen.
- **Missing overlay-safe negative space** — Nothing pushes the subjects left or reserves a calm, dim, low-contrast zone on the right where a white HTML headline can remain readable.
- **Aspect ratio omitted from settings** — Keep `16:9` in your generator's parameter panel rather than in the scene description.

### Rewritten prompt

> Medium close-up eye-level editorial photograph from a slight angle, with the subjects anchored on the left third and generous open shadow across the right side. On the left, a thick matte stoneware cup of freshly poured latte with simple rosetta foam rests on a weathered oiled oak table beside a small stack of clothbound hardcover books with worn muted-linen spines and aged cream paper edges. Behind the table on the left, dark walnut bookshelves lined with softly blurred books recede into the background. Across the entire right half of the frame, the scene opens into a deep, softly out-of-focus shadowed plaster wall in muted dark espresso-brown—smooth, unadorned, and evenly dim with low contrast. Soft overcast afternoon daylight enters from a window off-frame to the left, skimming across the matte stoneware, foam microbubbles, open oak wood grain, and woven cloth covers while falling off smoothly into deep shadow toward the right. Shot on a 50mm lens at f/2.8, holding crisp focus on the near rim of the latte cup and front book corner with gradual optical blur across the shelves and wall, subtle natural 35mm film grain, and rich shadow detail.

### Practical notes

- **Tool settings:** Set aspect ratio to `16:9` in your generator's UI or API config (outside the prompt text). Only if your engine provides a dedicated negative-prompt field or `--no` flag, place `text, logos, watermarks, glossy sheen, specular glare` there.
- **Overlay check:** Preview your actual white HTML headline on top of the right half at desktop and narrower crop widths before shipping; if any warm bounce light creeps into the shadow zone, add a subtle right-to-left dark CSS scrim behind the text.
