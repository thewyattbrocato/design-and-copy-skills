Treat the three prompts as a **fixed continuity kit plus three shot deltas**, not three standalone prompts. The biggest wins come from locking phrasing verbatim across shots, generating Shot 1 first as a visual reference, and engineering Shot 1 specifically for parallax, crop headroom, and a quiet lower fifth.

---

### 1. Lock a Verbatim "Single-Shoot" Block
Put the unchanging studio, light, palette, wardrobe, bowl geometry, and lens texture into a shared block and **paste it word-for-word** into every prompt. Don't paraphrase it between shots—synonyms ("soft daylight" vs. "window light") drift color temperature and set dressing.

```text
[SHARED SHOOT BLOCK — paste verbatim]
Setting: Quiet sunlit ceramic studio with warm matte limewashed plaster walls,
weathered dark concrete floor, and oiled reclaimed white-oak shelving along the
back wall; one large steel-framed north-facing window just off camera-left.
Lighting: Soft, diffused overcast afternoon daylight entering exclusively from
camera-left (9–10 o'clock), gentle shadow falloff toward camera-right, neutral-warm
5200K color temperature, no overhead fixtures, no harsh flash, subtle bounce off
the plaster walls.
Palette: Warm chalky plaster, raw iron-speckled buff stoneware clay, oiled honey-oak
wood, unbleached oatmeal linen, charcoal-slate cotton sleeves, [BRAND GLAZE COLOR & FINISH].
Look: Full-frame 35mm cinema still aesthetic, natural subtle film grain, true-to-life
matte contrast, soft highlight roll-off, restrained saturation, natural optical depth.
```

Also lock two **subject DNA lines** so cuts don't feel like different shoots:
- **Potter DNA (Shots 1 & 2):** Same appearance, hair tied neatly back, unbleached oatmeal linen apron dusted lightly with dry buff clay, charcoal-slate long sleeves pushed cleanly above the forearms, **bare hands and wrists with no rings, bracelets, or watches** (jewelry morphs and flickers in video).
- **Vessel DNA (Shots 1, 2 & 3):** Exact silhouette across raw and fired states—e.g., *a wide, low, softly flared stoneware bowl (~8 in diameter) with gentle horizontal throwing ribs and a subtly rounded foot*. Keep the raw iron-speckled buff clay visible at the **unglazed foot rim** in Shot 3 so it visually reads as the fired version of Shot 2's wet bowl.

---

### 2. Recommended Prompt Slot Order
Front-load framing and subject (highest prompt weight), keep motion verbs **out** of still prompts, and end with the verbatim look block:

1. **Format & optic**: `16:9 widescreen` (set natively in the generator's aspect-ratio parameter *and* describe horizontal staging), focal length from one consistent prime kit (`35mm` wide → `50mm–85mm` medium → `85mm–100mm` detail), camera height and angle.
2. **Primary subject & state**: Potter / hands / bowl using the locked DNA lines.
3. **Spatial staging & safe zones**: Foreground, midground, background, screen direction, and exact physical contents of any reserved space.
4. **Still-frame cleanliness**: Static/calm moment, no flying droplets, no text/logos, no busy repetitive textures.
5. **Verbatim Shared Shoot Block**: Setting, Lighting, Palette, Look.
6. **Negative / avoidance rules**: Put exclusions in the model's dedicated negative-prompt field if it has one; otherwise phrase positively in the main prompt (many modern image models accidentally generate nouns listed after "no").

---

### 3. Shot-by-Shot Structure (16:9)

#### Shot 1 — Establishing Wide (Engineered for I2V Push-In + Bottom-Fifth Caption Bar)
- **Optical & framing plan**: `35mm`, chest-height, slight **3/4 angle** facing the wheel (never flat front-on against a wall—depth is what turns a push-in into real parallax instead of a flat digital zoom).
- **180° axis lock**: Place the potter slightly **right of center**, turned slightly **left toward the window light** on camera-left. That establishes the exact light and screen direction for Shot 2.
- **Plant Shot 3 in the background**: Put the **reclaimed oak wall shelf** holding 2–3 muted ceramic pieces (including one subtly glazed in `[BRAND GLAZE]`) softly out of focus on the back wall behind her. The edit feels physically connected.
- **Bottom-fifth caption bar (don't ask for "space for captions"—describe what fills it)**: Raise the vertical framing so the potter's head, torso, hands, wheel head, and clay bowl sit cleanly inside the **middle-to-upper band (~15%–72% from the top)**. Fill the **bottom 20%** purely with an uninterrupted, calm, dimly shaded band of matte dark concrete floor—no foot pedal, no bucket, no rags, no high-contrast reflections, no part of the wheel rim crossing the bottom fifth.
- **Headroom & margin buffer**: A subtle push-in crops 5–15% off the edges over the clip, so keep the potter's head, back wheel splash-pan, and shoulder clear of the outer 10% margins.
- **I2V-safe details**: Calm paused posture looking *down* at the centered bowl (avoids uncanny face drift), clean visible hand contact with zero overlapping finger tangles, no mid-air water splashes, no spinning streaks, no wall text/signs, no wire racks/striped shirts (moiré shimmers during slow zoom), no mirrors.

```text
[SHOT 1 PROMPT]
16:9 widescreen establishing wide still, 35mm prime lens, chest-height tripod
shot angled gently at three-quarters across the studio for clear foreground-to-
background depth. Seated slightly right of center at a matte charcoal pottery wheel
and facing slightly toward frame-left, [POTTER DNA] leans calmly forward, eyes
down on her work, both bare hands resting steadily on the damp outer wall of
[VESSEL DNA] centered on the wheel head. Keep her head, shoulders, hands, wheel
head, and bowl comfortably inside the middle-to-upper frame with generous headroom
and side margins for later cropping. The entire bottom fifth of the frame is an
uninterrupted, low-contrast expanse of shadowed matte dark concrete floor—empty
of tools, buckets, foot pedals, bright highlights, or high-detail clutter. Softly
out of focus behind her on the limewashed back wall sits a long oiled white-oak
shelf holding two muted stoneware vessels and one subtle bowl finished in
[BRAND GLAZE COLOR & FINISH]. Clean unbranded surfaces, calm static slip water,
no airborne splashes or motion blur, crisp frozen moment.
[PASTE SHARED SHOOT BLOCK]
```

*(If your tool supports negative prompts: `text, watermark, caption bar, UI overlay, logos, splashes, flying clay, motion blur, spinning blur, jewelry, rings, watch, busy patterns, striped shirt, wire racks, mirrors, fluorescent lighting, clutter in bottom edge, looking at camera`.)*

#### Shot 2 — Medium Shot (Hands Shaping the Bowl)
- **Axis & lighting match**: Keep the window key on **camera-left** and hands entering from the **same side** established in Shot 1 (`camera-right / upper-right`), shooting slightly high 3/4 with a `50mm` or `85mm` lens.
- **Continuity cues**: Same wet buff iron-speckled clay texture, same charcoal-slate rolled cuffs and oatmeal linen apron edge softly visible behind/under the arms, bare hands with light creamy slip.
- **Clean anatomy & optional video safety**: Still keep fingertips separated cleanly along the rim and exterior curve without awkward overlapping shadows or flying water droplets.

```text
[SHOT 2 PROMPT]
16:9 widescreen medium close-up still, 85mm prime lens, slightly elevated
three-quarter side angle matching the axis from the establishing shot. Centered
slightly right of frame on a damp dark wheel head sits [VESSEL DNA] in wet raw
iron-speckled buff stoneware clay with subtle horizontal throwing ribs. Entering
naturally from frame-right and upper-right, [POTTER DNA]'s bare slip-dusted hands
and forearms—charcoal-slate rolled sleeve cuffs and a soft blur of unbleached
oatmeal linen apron visible in the upper-right edge—gently guide the rounded rim
and curved outer wall with relaxed, anatomically clear fingers and firm even
contact. Shallow depth of field focused crisply on the clay rim and fingertips,
melting the splash pan, concrete floor, and plaster studio background into calm
warm bokeh. Calm wet sheen with soft diffused reflections from the window light,
no flying water droplets, no motion blur, clean unbranded surfaces.
[PASTE SHARED SHOOT BLOCK]
```

#### Shot 3 — Detail Shot (Finished Glazed Bowl on Wooden Shelf)
- **Optical & surface match**: `85mm–100mm` macro/detail framing, straight-on or gentle 10° three-quarter shelf-level angle.
- **Explicit raw-to-fired bridge**: Tie the glaze shot straight back to Shot 2's geometry and clay body, exposing the raw iron-speckled foot ring where it meets the oiled oak shelf.
- **Set match**: Same **matte limewashed plaster wall** behind, same **oiled white-oak shelf** seen blurred in Shot 1's background, and the **same camera-left window key** raking gently across the glaze to separate matte wood, raw clay, and satin glaze.

```text
[SHOT 3 PROMPT]
16:9 widescreen detail close-up still, 100mm macro prime lens, shelf-level angle
turned slightly three-quarters. Resting cleanly on the oiled white-oak studio shelf
seen in the studio background, slightly left of center with generous negative space
to the right, sits the finished fired version of [VESSEL DNA]—retaining the exact
wide, low, softly flared silhouette and subtle exterior throwing ribs from the
wheel. Upper interior and exterior coated in [BRAND GLAZE COLOR & FINISH] with
gentle organic variation pooling softly along the rim, transitioning down to an
exposed unglazed raw iron-speckled buff stoneware foot rim contacting the oak
grain cleanly with a soft grounded shadow extending toward camera-right. Subtle
raking window light from camera-left catches the micro-texture of the glaze and
wood grain. Clean limewashed warm plaster wall softly out of focus behind, at most
one faint out-of-focus muted stoneware vessel edge in the far background for scale,
no text, no tags, no logos, no shiny distracting reflections.
[PASTE SHARED SHOOT BLOCK]
```

---

### 4. Generation Order & Reference Chaining
Prompt text alone gets you most of the way; chaining references locks the shoot together:

1. **Generate and finalize Shot 1 first** (it has the strictest spatial constraints—caption band, headroom, depth, lighting, and shelf placement).
2. **Generate Shot 2 using Shot 1 as an image reference** (environment/style/wardrobe/color-grade reference) so skin tone, apron linen, sleeve color, clay buff tone, and window light match pixel-for-pixel.
3. **Generate Shot 3 using Shot 1 *and* Shot 2 as references** if your tool supports multi-image referencing—pull **wood grain, plaster tone, and light grade from Shot 1**, and **exact bowl curve, ribbing, and clay speckling from Shot 2**.
4. **Add the caption bar in post-production only**—never ask the still generator or the I2V model to render the translucent bar or typography.

---

### 5. Downstream Shot 1 I2V Prompt (Keep Separate)
When you animate Shot 1 later, keep the motion brief so geometry stays rock-solid across the clip:

```text
Subtle, steady dolly push-in on a stabilized tripod toward the potter and wheel,
maintaining consistent 5200K diffused left-side window light and static exposure.
The potter's hands hold gently steady with minimal micro-adjustment as the clay
bowl turns slowly on the wheel. Background shelves, plaster walls, and shadowed
concrete floor along the bottom edge remain calm, sharp, and completely free of
new objects, flicker, or warping. Keep the bottom fifth calm and uncluttered.
```

---

### Quick Pre-Animation Check on Shot 1 Before Spending Video Credits
- **Bottom 20% overlay test**: Drop a temporary 20%-height rectangle across the bottom in your editor—no wheel edge, foot pedal, bright glare, or hands should touch or sit awkwardly behind it.
- **10–15% crop test**: Preview a gentle zoom-in frame—head, shoulders, and bowl should still sit comfortably inside the frame without hugging the top or side edges.
- **Hand & edge audit**: Zoom to 100% on fingers, wheel rim, shelf edges, and clay contact line—any melted fingers, stray text, or floating droplets will amplify during I2V motion.
- **Light direction match across all 3 stills**: Lay Shots 1, 2, and 3 side-by-side—shadows should fall consistently toward **camera-right** in every frame.
