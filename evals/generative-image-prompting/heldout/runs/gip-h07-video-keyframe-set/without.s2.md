Split every prompt into two parts: a **locked "shoot bible" block** (pasted verbatim into all three prompts) and a **shot-specific block** (framing, bowl stage, and composition constraints). Keeping the locked wording identical is what keeps the studio, potter, light, and film look unified.

---

### 1. Lock the Shared Shoot Block First
Put these exact details in every prompt without paraphrasing:
- **Format & optical family:** `16:9`, one camera look (e.g., natural 35mm documentary still, subtle organic grain, true-to-life contrast, no synthetic HDR glow).
- **Lighting & direction:** One physical key light from the same side across all three shots (e.g., *soft diffused daylight from a large north-facing window off camera-left, gentle warm bounce off plaster walls, soft-edged shadows falling right, ~5200K daylight*). Don't flip left/right between shots.
- **Studio world & palette:** Same wall, floor, and wood finishes across shots (e.g., *lime-washed off-white plaster walls, dusty warm-oak surfaces, matte concrete floor, muted earth tones—buff stoneware, raw linen, weathered oak*).
- **Recurring subject & hero object tokens:**
  - **Potter (Shots 1–2):** Keep exact age range, hair, skin tone, clothing, and sleeve state (*woman in her early 30s, dark hair loosely tied back, washed olive-linen apron over a rolled-sleeve oatmeal knit top, clay-dusted forearms*).
  - **Bowl (Shots 1–3):** Lock the silhouette and clay body, only updating its *stage* (*wide low stoneware bowl with gently curved walls, slightly flared lip, visible horizontal throwing rings, speckled buff clay*). In Shot 3, explicitly keep the throwing rings and speckles showing through the glaze so it reads as the same piece after firing.

> **Generation workflow tip:** Generate **Shot 1 first** until the studio, light, and potter feel right. Then pass Shot 1 as a **character/style/environment reference** (if your generator supports it) when generating Shots 2 and 3, and pass Shot 2 (or the raw bowl crop) as a shape reference for Shot 3. If your tool supports a negative prompt field, put drift risks there rather than stuffing "no X" clauses into the main prompt.

---

### 2. Design Shot 1 Specifically for I2V Push-In & Caption Bar
Image-to-video models amplify clutter, hard edges, and ambiguity in the first frame. Build four constraints straight into Shot 1's composition:

- **Clear bottom-fifth caption zone:** Reserve the lower ~20% for calm, low-contrast, uncluttered surface (shadowed floor, plain front edge of the wheel frame/splash pan). Place the potter's hands, wheel head, and bowl in the **upper two-thirds** so the caption bar never touches the hero action.
- **Push-in edge padding:** Even a subtle 5–15% push-in crops all four margins. Keep the potter's head, shoulders, wheel, and background shelves comfortably inset from the frame edges so nothing awkward gets cropped during motion.
- **Readable depth layers (parallax-friendly):** Separate three planes—a slightly soft foreground edge (or completely clean open floor), the sharp midground potter and wheel, and slightly softer background wooden shelves holding bisqueware. Clean depth separation gives push-ins natural parallax without forcing the I2V model to invent hidden geometry.
- **Stable starting frame for motion:** Avoid frozen water splashes, airborne clay mist, heavy motion blur, or overlapping/obscured fingers. Ask for crisp, paused hand contact on the centered bowl, calm resting tools, and diffused (not sparkling/flickering) highlights. Keep **zero baked-in text, signage, or UI**—add the caption bar in post.

---

### 3. Recommended Prompt Structure & Template

Use the same field order in all three prompts so models weigh continuity consistently:

```text
[Shot size, angle, lens] — [Subject / bowl state & action] — [Composition, depth layers & safe zones] — [LOCKED: lighting, studio palette, potter/bowl identity] — [Camera/render feel]
```

And a consistent negative / avoid list (in the tool's negative-prompt slot if available):
```text
text, captions, logos, watermarks, dramatic orange-teal grading, harsh studio rim light, glossy plastic skin, extra or merged fingers, flying water droplets, heavy motion blur, extreme fisheye distortion, shallow bokeh obscuring the wheel
```

---

### 4. Ready-to-Adapt 3-Shot Prompts

#### Locked block (copy verbatim into each prompt)
> *Shot on the same 35mm documentary camera system, 16:9 widescreen, natural ungraded color, fine organic film grain, soft contrast. Lit by diffused daylight from a large north-facing window off camera-left, casting soft-edged shadows to the right with gentle warm bounce off lime-washed off-white plaster walls. Quiet ceramic studio palette of muted raw linen, weathered warm oak, dusty buff stoneware, and matte charcoal accents.*

#### Shot 1 — Establishing Wide *(I2V anchor + bottom-fifth safe zone)*
> **Wide establishing shot, eye-level, 28mm lens, camera positioned back with generous breathing room on all edges.** In the center-right midground, a woman in her early 30s with dark hair loosely tied back, wearing a clay-dusted olive-linen apron over a rolled-sleeve oatmeal knit top, sits calmly at an electric pottery wheel, leaning slightly forward with both hands clearly visible and steady on the rim of a wet, low wide stoneware bowl with gently flared walls and speckled buff clay. Crisp, clean silhouette on hands and bowl, still surface with no flying splashes or steam. In the background, slightly soft, weathered warm-oak wall shelves hold rows of unfired pale bowls matching the same studio wood seen in later close-ups. **The bottom fifth of the frame is calm, uncluttered matte concrete floor in soft shadow with no tools or clutter, leaving clean negative space for a lower caption bar.** Keep top and side margins padded for a gentle forward camera push-in. *[+ Locked block]*

#### Shot 2 — Medium Shot *(Tactile hands + bowl progression)*
> **Medium close-up from a three-quarter front angle, slightly elevated, 50mm lens, keeping camera on the same window-lit side.** Same woman in her early 30s, wearing the same clay-dusted olive-linen apron and rolled-sleeve oatmeal knit top (only forearms, hands, torso edge, and bowl in frame). Her two clay-coated hands gently brace the inner and outer walls of the same wet, low wide stoneware bowl centering on the wheel head, shaping its slightly flared rim and crisp horizontal throwing rings. Fingers cleanly separated and anatomically natural against the speckled buff clay. Soft shallow depth of field keeps the wheel head and rim sharp while the plain plaster wall and oak shelf edge fall gently out of focus behind her. Calm natural surface sheen, minimal droplets, no heavy motion blur. *[+ Locked block]*

#### Shot 3 — Detail Shot *(Resolved hero bowl on shelf)*
> **Tight detail shot, straight-on to slight three-quarter angle, 85mm lens, shallow-to-medium depth of field.** The finished, kiln-fired version of the same low wide stoneware bowl—preserving its gently flared lip, low grounded foot ring, and subtle horizontal throwing rings—rests slightly off-center on a weathered warm-oak wooden shelf identical in grain and tone to the background shelves in Shot 1. Its interior and outer wall carry a satin warm-ivory speckled glaze with delicate toasted-clay iron flecks breaking faintly along the rim and throwing ribs. Calm negative space across the lime-washed plaster wall behind it; subtle soft contact shadow on the wood shelf falling to the right from the camera-left window. One quiet matte corner of the shelf edge visible in the soft foreground; no extra props crowding the bowl. *[+ Locked block]*

---

### Quick Checks Before Locking Your Anchors
- **Lens progression feels intentional:** `28mm → 50mm → 85mm` (same camera, closer steps) keeps perspective distortion natural across the cut.
- **Line & light match:** Camera-left window light stays camera-left in all three frames, so shadows always fall right.
- **Same bowl test:** Put Shot 2 and Shot 3 side by side—rim curvature, height-to-width ratio, and horizontal wheel ribs should match closely (allowing ~10–12% kiln shrinkage visually doesn't hurt, as long as proportions stay identical).
- **Safe-zone test:** Overlay a temporary 20%-tall dark bar across the bottom of Shot 1 and test a 10% crop-in before spending I2V credits.
- **Finish the glue in post:** Even strong anchor frames drift slightly in black point or saturation—apply one light LUT/grain pass and add the caption bar in your editor so all three shots read as a single reel.

If you'd like to tailor these to a specific generator/I2V pairing (e.g., Midjourney + Veo/Kling/Runway) or exact clay glaze color, share which tools you're using and I can adjust the prompt syntax and camera-motion instructions for Shot 1.
