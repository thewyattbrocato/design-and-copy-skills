Assume the wardrobe, speckled buff stoneware, off-white satin glaze, and limewashed studio details below are placeholders—swap them once with your real potter, bowl, and glaze before running. (No brand names, stamps, or caption text are added; if you want to lock a specific glaze color, bind the hex directly to that surface, e.g., `satin glaze in #C9B9A6`, rather than appending a loose palette list.)

### 1. Shared verbatim blocks (copy-paste exactly)

Split continuity into separate blocks so lighting and vessel geometry stay identical across all three frames without pulling the potter into Shot 3:

- **World anchor (all 3 shots — 37 words):**
  `Sunlit ceramic studio with matte limewashed plaster walls and pale weathered oak shelving, lit by cool diffused north window light from camera left with gentle warm bounce fill, earthy clay and wood tones, subtle 35mm film grain.`
- **Character anchor (Shots 1 & 2 only; omit from Shot 3):**
  `a faded olive linen apron over a rolled-sleeve oatmeal cotton shirt, forearms and hands lightly dusted with pale slip`
- **Hero-bowl form anchor (all 3 shots; swap only surface state from wet clay to fired glaze):**
  `a low rounded stoneware bowl roughly eight inches wide with a subtly flared rim and thick foot ring`

*(Note: Shot 1 puts the potter’s face and hair in the shot-specific pose instead of the shared character anchor so Shot 2 stays tight on her hands rather than pulling back to include her head.)*

---

### 2. Generation sequence and prompts

Generate and approve **Shot 1 first**. Then pass that approved image as `Image 1` when generating Shots 2 and 3 (and optionally pass approved Shot 2 as `Image 2` for Shot 3 to reinforce the bowl silhouette). Keep every prompt in positive observable phrasing with no video camera-move verbs.

#### Shot 1 — Establishing wide (video anchor)
> Wide establishing shot at seated eye level from a three-quarter front-right angle, with generous headroom above the subject and breathing room along both sides, placing the potter and wheel head in the upper-middle two-thirds of the frame. A woman in her early thirties with dark hair in a low loose bun sits on a wooden stool at a ceramic wheel, wearing a faded olive linen apron over a rolled-sleeve oatmeal cotton shirt, forearms and hands lightly dusted with pale slip. Her palms steady a low rounded stoneware bowl roughly eight inches wide with a subtly flared rim and thick foot ring, freshly thrown in damp raw speckled buff clay with fine throwing ribs. An unadorned, evenly shadowed matte charcoal concrete floor spans continuously across the entire bottom fifth of the frame below the stool legs and wheel pedestal. Sunlit ceramic studio with matte limewashed plaster walls and pale weathered oak shelving, lit by cool diffused north window light from camera left with gentle warm bounce fill, earthy clay and wood tones, subtle 35mm film grain. Photographed on a 28mm lens at f/5.6 for crisp architectural context and subtle background depth.

#### Shot 2 — Medium hands shaping the bowl
- **Reference binding (prepend in tool prompt):** `Use Image 1 as the studio environment, cool left-side window light, color temperature, wardrobe, and raw clay reference; keep lighting direction, garment fabric, and wheel materials identical while moving closer to the potter's hands.`
> Medium close-up from a slightly elevated front-right three-quarter angle, centered on the wheel head with comfortable margin around both elbows and the bowl. The potter wears a faded olive linen apron over a rolled-sleeve oatmeal cotton shirt, forearms and hands lightly dusted with pale slip, thumbs settled inside the wet lip and fingertips supporting the outer curve of a low rounded stoneware bowl roughly eight inches wide with a subtly flared rim and thick foot ring, freshly thrown in damp raw speckled buff clay with fine concentric throwing lines and wet slip sheen. Sunlit ceramic studio with matte limewashed plaster walls and pale weathered oak shelving, lit by cool diffused north window light from camera left with gentle warm bounce fill, earthy clay and wood tones, subtle 35mm film grain. Photographed on a 50mm lens at f/4 for sharp fingers and clay texture with soft falloff toward the rear wall.

#### Shot 3 — Detail of finished glazed bowl (character anchor omitted)
- **Reference binding (prepend in tool prompt):** `Use Image 1 only as the studio lighting direction, plaster wall tone, weathered pale oak shelf wood, and color-grade reference; use Image 2 (if supplied) only for the bowl's silhouette and proportions. Frame only the finished shelf bowl, shifting its surface state from wet raw clay to kiln-fired glazed stoneware.`
> Tight eye-level detail shot from a gentle three-quarter angle with clean breathing room around the silhouette, placing the vessel slightly left of center. On a weathered pale oak shelf sits a single finished, kiln-fired ceramic piece: a low rounded stoneware bowl roughly eight inches wide with a subtly flared rim and thick foot ring, coated in satin off-white speckled glaze showing warm toasted iron flecks, pooling softly along the rim, resting on its exposed buff clay foot. Softly blurred plaster wall fills the right side of the frame. Sunlit ceramic studio with matte limewashed plaster walls and pale weathered oak shelving, lit by cool diffused north window light from camera left with gentle warm bounce fill, earthy clay and wood tones, subtle 35mm film grain. Photographed on an 85mm lens at f/2.8 for crisp glaze micro-texture and shallow background separation.

---

### Practical notes

1. **Tool parameters (keep outside the prose):** Set aspect ratio to `16:9` and output format to lossless `PNG` in your generator settings so the downstream video model matches the frame without cropping or edge warping. If your engine exposes a dedicated negative-prompt field, put `text, logos, watermarks, brand stamps, extra fingers, warped wheel` there—not inside the scene text. Save camera-motion verbs (the subtle push-in) strictly for your later image-to-video prompt.
2. **Pre-animation check on Shot 1:** Before generating video, overlay your actual bottom-fifth caption bar and simulate your intended push-in crop on the approved Shot 1 still; a center push-in expands elements below midline downward toward the bottom fifth, so verify the wheel pedestal stays cleanly above the bar and the potter’s head keeps headroom throughout the crop.
