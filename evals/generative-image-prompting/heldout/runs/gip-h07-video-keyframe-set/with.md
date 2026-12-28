*Assumptions:* photorealistic studio photography, natural daylight, and placeholder potter/bowl/glaze details below (swap those physical cues for your real subject and piece—no brand names or copy added).

### 1. Build modular, verbatim anchor blocks

Split consistency cues into three reusable blocks and copy the applicable blocks **verbatim** into each shot:

- **World anchor (34 words — paste verbatim into Shots 1, 2, and 3):**
  > Quiet ceramic studio with limewashed plaster walls and natural oak shelving. Soft overcast north daylight from a left-side window casts gentle directional shadows across warm earth tones, rendered with fine natural 35mm film grain.
- **Character anchor (paste verbatim into Shots 1 and 2 only; omit entirely from Shot 3):**
  > A woman potter with dark hair tied in a low bun, wearing a faded olive canvas apron over a rolled-sleeve oatmeal linen shirt, clay-dusted forearms.
- **Hero-prop anchor (keep geometry identical; switch surface state from wet to fired):**
  - *Raw/wet state (Shots 1–2):* `a low wide-bellied stoneware bowl with a gently flared rim and trimmed foot ring, wet speckled buff clay coated in pale slip`
  - *Finished state (Shot 3):* `the same low wide-bellied stoneware bowl with a gently flared rim and trimmed foot ring, fired in a satin cream glaze over speckled buff clay`
  - If you need to lock an exact glaze or apron hex color, bind it inline to that one surface (for example, `a satin glaze in #EAE4D9`) rather than appending a loose palette list.

---

### 2. Order each prompt from camera to world (generate Shot 1 first)

Follow priority order: **(1) shot size, angle, and lens/aperture → (2) subject and exact static pose → (3) foreground/quiet zone and background → (4) verbatim world anchor.** Keep video camera verbs (`push in`, `dolly`, `pan`, `zoom`) and aspect-ratio text out of all three still prompts.

**Shot 1 — Establishing wide (generate and approve first; save as `Image 1`)**
> Eye-level wide establishing photograph shot on a 28mm lens at f/5.6, with generous headroom above the subject and open margins along both sides. Seated slightly left of center at an electric pottery wheel, facing right across the wheel, is a woman potter with dark hair tied in a low bun, wearing a faded olive canvas apron over a rolled-sleeve oatmeal linen shirt, clay-dusted forearms. Her hands rest gently around a low wide-bellied stoneware bowl with a gently flared rim and trimmed foot ring, wet speckled buff clay coated in pale slip, positioned in the middle band of the frame. A calm, uniform stretch of plain matte concrete floor in soft even shadow spans the entire bottom fifth of the frame, with low contrast and open, even surface texture. Quiet ceramic studio with limewashed plaster walls and natural oak shelving. Soft overcast north daylight from a left-side window casts gentle directional shadows across warm earth tones, rendered with fine natural 35mm film grain.

**Shot 2 — Medium shot of hands shaping the bowl (pass approved Shot 1 as `Image 1`)**
> Use the ceramic studio layout, left-side overcast daylight, potter's appearance, wardrobe, and pottery wheel from Image 1; keep the lighting direction, color temperature, apron fabric, clay color, exposure, and film look unchanged. Eye-level medium close-up at wheel height, three-quarter view on a 50mm lens at f/3.2 with soft background falloff. A woman potter with dark hair tied in a low bun, wearing a faded olive canvas apron over a rolled-sleeve oatmeal linen shirt, clay-dusted forearms. Both damp slip-coated hands gently cup and raise the wet rim of a low wide-bellied stoneware bowl with a gently flared rim and trimmed foot ring, wet speckled buff clay coated in pale slip, centered on the wheel head with small beads of pale slip catching the left-side light. Quiet ceramic studio with limewashed plaster walls and natural oak shelving. Soft overcast north daylight from a left-side window casts gentle directional shadows across warm earth tones, rendered with fine natural 35mm film grain.

**Shot 3 — Detail of finished glazed bowl (pass Shot 1 as `Image 1`, Shot 2 as `Image 2`; omit character anchor)**
> Use the ceramic studio walls, wooden shelving, left-side overcast daylight, and color grade from Image 1, and match only the bowl's silhouette, proportions, and rim profile from Image 2; keep the lighting direction, softness, warm oak grain, and film look unchanged. Eye-level close-up product detail photograph shot on an 85mm lens at f/2.8 with shallow depth of field. Resting slightly off-center on a natural oak studio shelf is the same low wide-bellied stoneware bowl with a gently flared rim and trimmed foot ring, fired in a satin cream glaze over speckled buff clay, subtle glaze pooling along the lip and soft highlights on the left curve, set against a softly blurred limewashed plaster wall. Quiet ceramic studio with limewashed plaster walls and natural oak shelving. Soft overcast north daylight from a left-side window casts gentle directional shadows across warm earth tones, rendered with fine natural 35mm film grain.

---

### 3. Tool settings & workflow notes

- **Tool parameters (keep outside prompt prose):** Set `aspect_ratio: 16:9` identically across all three stills so your I2V model does not crop or warp edges, and use a consistent model/style seed if your tool supports it. Put exclusions (`text, logos, watermarks, caption bars` — plus `hands, arms` on Shot 3 if stray elements appear) only in a dedicated **negative-prompt field** / `--no` flag if supported, rather than writing `"no ..."` in the main prompt.
- **Pre-animation check & overlay handling:** Test-overlay your real caption bar across Shot 1 at both its start framing *and* a slightly tightened push-in crop to confirm the bottom fifth stays calm and the potter's head keeps clearance. Composite the caption bar and text in your video editor afterward, and save the `"subtle camera push-in"` prompt exclusively for the downstream image-to-video step.
