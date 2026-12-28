Assuming photorealistic editorial still photography for the 16:9 reel, structure the shoot with **two copy-paste anchor blocks** (keeping lighting, materials, and silhouette identical), **priority-ordered natural prose** (no tag soup, negative phrasing, or camera motion verbs), and **Shot 1 locked first as the reference image (`Image 1`)** for Shots 2 and 3.

Replace the bracketed slots once to match your real potter, bowl shape, and glaze, then paste the locked text verbatim across shots—never paraphrase between generations.

---

### 1. Reusable anchor blocks

- **World anchor (38 words — copy verbatim into all 3 prompts):**
  > Warm plaster-walled ceramic studio lit by soft overcast north window light from frame left, muted earth palette of raw clay, oiled oak, and bone white, captured on 35mm film stock with subtle natural grain and tactile matte surfaces.
- **Character & hero-prop lock (copy verbatim into Shots 1 and 2; keep only the bowl profile in Shot 3):**
  - `[potter + wardrobe lock]`: e.g., `a woman with dark hair tied back, wearing a clay-dusted charcoal linen apron over a rolled-sleeve oatmeal cotton shirt`
  - `[bowl profile lock]`: e.g., `wide rounded stoneware bowl with a gently flared rim and low foot`
  - *(Note: omit the potter completely from Shot 3—even negative mentions risk pulling her back into the tight frame.)*

---

### 2. Three anchor prompts (priority order: shot size/angle → subject/static state → setting/quiet zone → verbatim world anchor → lens/depth)

**Shot 1 — Establishing wide (generate & approve first; I2V start frame)**
*Leaves headroom and side margin for the push-in, places the subject above the lower frame, and keeps the bottom quarter calm so a bottom-fifth caption bar stays clear even after zooming in.*
> Wide establishing eye-level three-quarter photograph with generous margin above the head and along both side edges. Placed slightly above center in the upper frame, `[potter + wardrobe lock]` sits at her pottery wheel with both wet, clay-coated hands steadying a damp, wheel-thrown `[bowl profile lock]` centered on the wheel head. Behind her are bare plaster walls, a simple oiled oak drying shelf softly receding in the background, and studio light entering from off-camera left. The entire bottom quarter of the frame holds calm, low-contrast, even-toned swept concrete floor in soft shadow, plain and clear across its full width. Warm plaster-walled ceramic studio lit by soft overcast north window light from frame left, muted earth palette of raw clay, oiled oak, and bone white, captured on 35mm film stock with subtle natural grain and tactile matte surfaces. Shot on a 24mm lens at f/5.6 for natural architectural depth.

**Shot 2 — Medium shot of hands (pass approved Shot 1 as `Image 1`)**
*Opens with an explicit preservation contract so only shot scale and angle change while hands, wardrobe, wet clay tone, light, and grain hold steady.*
> Using Image 1 as the scene, lighting, wardrobe, and vessel reference, keep the same potter's hands, rolled sleeves, apron edge, clay slip tone, wheel head, bowl profile, light direction, color temperature, and film grain unchanged while tightening to a new medium angle. Medium three-quarter photograph angled slightly downward at the wheel head. Both wet, clay-coated hands of `[potter + wardrobe lock]` cradle and gently press along the damp outer walls of the same wheel-thrown `[bowl profile lock]`, thumbs resting inside the thickened lip and fingers lined against subtle slip ridges. Behind the hands sit a softly blurred edge of the oiled oak studio bench and warm plaster wall, with generous margin around the forearms and bowl rim. Warm plaster-walled ceramic studio lit by soft overcast north window light from frame left, muted earth palette of raw clay, oiled oak, and bone white, captured on 35mm film stock with subtle natural grain and tactile matte surfaces. Shot on a 50mm lens at f/2.8 with crisp focus on the hands and wet bowl rim.

**Shot 3 — Detail of finished glazed bowl (pass approved Shot 1 as `Image 1`; optional real bowl photo as `Image 2`)**
*Preserves studio light, oiled oak, grain, and bowl silhouette while transitioning surface state from raw wet clay to fired glaze; potter is omitted entirely.*
> Using Image 1 as the lighting, palette, studio mood, and vessel-silhouette reference, keep the soft left-side north window light direction, warm wall tone, muted earth palette, oiled oak material, film grain, and overall bowl proportions consistent while shifting to a solitary still-life composition of the finished fired bowl. Close-up eye-level three-quarter detail photograph of the finished, fired `[bowl profile lock]`, glazed in `[glaze finish lock: e.g., satin speckled oatmeal glaze pooling creamier at the rim above a bare stoneware foot ring]`, resting squarely on a smooth oiled oak wooden shelf. Generous quiet margin surrounds the rim and foot, with horizontal shelf grain across the lower third and a softly out-of-focus warm plaster wall filling the background. Warm plaster-walled ceramic studio lit by soft overcast north window light from frame left, muted earth palette of raw clay, oiled oak, and bone white, captured on 35mm film stock with subtle natural grain and tactile matte surfaces. Shot on an 85mm lens at f/2.8 with crisp focus on the front rim glaze texture and soft background falloff.

*(If passing a real photo of the finished glazed bowl as `Image 2`, insert right after the first sentence: `Transfer only the glaze color, speckle, and sheen from Image 2 onto the bowl surface, matched to Image 1's light direction.` If the glaze introduces a strong new hue—such as cobalt or celadon—attach its hex directly to the glaze description, e.g., `glazed in satin cobalt #1B4F9C`, rather than listing hex codes at the end.)*

---

### Why this structure holds together

- **One-shoot look:** Identical directional window light, material palette, and 35mm film stock anchor all three shots while stepping focal length cleanly (`24mm → 50mm → 85mm`) for natural editorial progression.
- **I2V-clean stills:** Every shot uses positive observable states and frozen physical poses—no `"no/don't/without"` phrasing and no motion verbs (`push-in`, `dolly`, `pan`, `zoom`) that confuse still generators. Save all camera movement wording for the separate image-to-video prompt.

**Tool settings:** Set `16:9` aspect ratio and lossless PNG output in your generator's parameters (not inside the prompt prose) for all three anchor stills so downstream video avoids cropping or warping. Put `text, logos, watermarks` only in a separate negative-prompt field if your tool exposes one.

**Pre-I2V check:** Overlay your actual bottom-fifth caption bar onto Shot 1 **and** onto a slightly zoomed-in crop simulating the end of the push-in to confirm the potter's head, elbows, and wheel stay clear and the caption background stays calm and high-contrast throughout the clip.
