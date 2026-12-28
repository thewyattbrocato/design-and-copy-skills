To make the three stills read as one studio shoot and hold up cleanly in image-to-video (I2V), split every prompt into a **locked shared block** (identical text across all three) plus a **shot-specific block** that uses the same slot order.

---

### 1. Keep a Verbatim "Shoot Bible" Block
Copy and paste this exact block into the same position (usually the tail) of all three prompts so color, light, and world stay locked:

- **Studio & palette:** Same wall texture, wood species, and color palette (e.g., *warm limewashed plaster walls, weathered oak shelving, cool matte concrete floor, muted earth tones*).
- **Key light direction & quality:** Pick one window side and time of day and never flip it (e.g., *large north-facing window off-camera left casting soft directional late-afternoon daylight, gentle warm bounce fill from the right, natural shadow falloff*).
- **Camera/film signature:** One lens family and rendering style across all shots (e.g., *documentary editorial photography, natural Kodak Portra-like color rendition, subtle organic film grain, true-to-life skin and clay tones, slight shallow depth of field, no artificial studio LEDs or glossy CGI look*).
- **Locked wardrobe & hero object specs:**
  - *Potter (Shots 1 & 2):* Exact garment, color, texture, sleeve state, and clay marks (e.g., *dark olive canvas apron dusted with pale clay slip, oatmeal linen sleeves rolled past the forearms, short unpainted nails, slip streaks on knuckles and wrists*).
  - *Bowl continuity (Shots 1–2 raw → Shot 3 fired):* Lock the exact **silhouette and proportions** across all three (e.g., *wide, low-bellied stoneware bowl with a gently flared thin rim and subtle horizontal throwing rings*). Describe Shots 1–2 as raw speckled buff stoneware clay, and Shot 3 as that **same profile** fired with your chosen glaze.

---

### 2. Use One Consistent Slot Order
`[16:9 format] → [Shot size, lens, angle] → [Subject & crisp pose/state] → [Bowl/wardrobe continuity] → [Environment & depth layers] → [Shot-specific framing / safe zones] → [Verbatim Shoot Bible block] → [Clean exclusions]`

---

### 3. Shot-by-Shot Design Rules

#### Shot 1 — Establishing Wide (built for I2V push-in + bottom-fifth caption bar)
- **Lens & placement:** 28mm–35mm, slightly elevated eye-level 3/4 wide. Place the potter and wheel in the **upper-middle band** (center or right-third), framed looser than your final composition so a 5–12% push-in has crop headroom on the top and sides.
- **Bottom-fifth safe zone (leave ~20–25% calm):** Explicitly reserve the lower quarter of the frame for uncluttered, low-contrast, softly shadowed floor surface—**no wheel pedal, clay buckets, tools, bright specular reflections, or sharp floor seams** inside that band. Giving 25% instead of an exact 20% keeps the caption clear even as the push-in moves elements downward relative to the frame edge. (When animating, set the push-in anchor slightly *above* center—toward the potter's hands/bowl—so the bottom edge stays clean.)
- **Foreshadow Shots 2 & 3:** Place the weathered oak wall shelving holding a few finished bowls softly out of focus behind her (setting up Shot 3), and keep her apron, rolled sleeves, and wheel silhouette clearly visible (setting up Shot 2).
- **Parallax for the push-in:** Include subtle depth separation—e.g., a soft out-of-focus studio table edge or vertical frame edge far to one side (never entering the bottom band), crisp potter/wheel midground, soft shelf background.
- **I2V-safe stillness & clean edges:** Prompt for a **crisp, poised moment with zero motion blur**. Avoid flying clay/water droplets, heavy dust shafts across her face, dangling cords/wires, harsh lens flare, and strong rim-light haze—those cause shimmering and warped geometry during animation.
- **No motion verbs or baked-in bars:** Keep words like *"slow push-in"* or *"dolly"* out of the **still** prompt (some image models turn them into smeared blur or skewed wide-angle distortion). Also exclude *text, captions, bars, and watermarks* so the generator doesn't paint a fake subtitle strip along the bottom.

#### Shot 2 — Medium Shot (hands shaping the stoneware bowl)
- **Axis & lighting match:** Stay on the **same side of the potter** relative to the window as Shot 1 (respecting the 180° rule and keeping key light from frame left).
- **Lens & framing:** 50mm–85mm tight medium, slightly elevated 3/4 view angled down at the wheel head. Keep the hands, wrists, lower apron edge, and rolled oatmeal linen sleeves in frame so the edit from Shot 1 feels instantaneous.
- **Artifact-free hands & clay:** Prompt for calm, deliberate symmetry—*two natural hands with clear finger separation cupping the wet rim, crisp clay texture, subtle moisture sheen, shallow splash pan and studio tones softly blurred behind, zero motion blur or water spray*.

#### Shot 3 — Detail (finished glazed bowl on a wooden shelf)
- **Visual bridge to Shot 1:** Place the bowl on the **exact same weathered oak shelf** seen behind the potter in Shot 1, with matching window light from frame left and soft shadow extending to frame right.
- **Lens & silhouette match:** 85mm–100mm tight detail, slightly above shelf edge. Re-state the bowl's exact proportions (*wide low-bellied profile, thin slightly flared rim, subtle throwing rings visible beneath the glaze*) so it reads unmistakably as the finished version of the wet bowl from Shots 1–2.

---

### 4. Ready-to-Adapt Prompt Skeleton

**Shared block (append verbatim to all three):**
> `Set in the same sunlit ceramic studio: warm limewashed plaster walls, weathered oak shelving, muted matte concrete floor, earth-toned palette. Soft directional late-afternoon daylight from a large north-facing window off-camera left, gentle warm bounce fill from the right, natural shadow falloff. Shot on 35mm film editorial still, natural color rendition, fine subtle grain, true-to-life skin and clay tones, calm naturalistic contrast. No text, no captions, no overlay bars, no watermarks, no artificial LED lighting, no glossy CGI look.`

**Shot 1 (still):**
> `16:9 wide establishing shot, 28mm lens, slightly elevated eye-level 3/4 view, generous headroom and side margin. A female potter seated at a ceramic wheel in the upper-middle right-third, wearing a dark olive canvas apron dusted with pale clay slip and an oatmeal linen shirt with sleeves rolled above the forearms, hair tied back. She leans slightly forward in a poised, crisp, still moment shaping a raw speckled buff stoneware bowl (wide low-bellied form, thin gently flared rim, subtle throwing rings) on the wheel head. Clear depth layers: soft out-of-focus edge of a timber worktable at the far left frame border, sharp potter and wheel in midground, weathered oak shelves holding ceramic vessels softly blurred along the back wall. The entire bottom quarter of the frame is clean, uncluttered, softly shadowed matte concrete floor with low contrast and no objects, pedals, tools, or bright highlights. Tack-sharp focus, zero motion blur, no water spray or flying clay, clean silhouettes without stray cords or haze. [SHARED BLOCK]`

**Shot 2 (still):**
> `16:9 medium shot, 50mm lens, slightly elevated 3/4 angle from the potter's same window-lit side looking down toward the wheel head. Tight view of the potter's slip-streaked hands and forearms—natural anatomy, clear finger separation—steadily centering and shaping the wet speckled buff stoneware bowl (wide low-bellied form, thin gently flared rim, subtle horizontal throwing rings). Edge of her clay-dusted dark olive canvas apron and rolled oatmeal linen sleeves visible at the frame edges. Shallow-to-medium depth of field (f/4) with the wheel splash pan and warm plaster studio background softly out of focus. Crisp still frame, delicate wet sheen, zero motion blur, no splashing slurry obscuring the fingers. [SHARED BLOCK]`

**Shot 3 (still):**
> `16:9 close detail shot, 85mm lens, slightly elevated eye-level angle matching the shelf height. A single finished fired stoneware bowl—matching the wide low-bellied form, thin gently flared rim, and subtle horizontal throwing rings—resting on the weathered oak wall shelf seen softly in the background of Shot 1, positioned off-center with soft negative space. [Insert exact glaze description, e.g., satin oatmeal speckle interior with toasted iron-flecked rim break and pooled matte celadon exterior]. Soft specular highlight along the left rim and gentle shadow trailing right. Minimal neighboring ceramics softly out of focus behind, crisp tactile glaze micro-texture, natural shelf grain. [SHARED BLOCK]`

**Separate Shot 1 I2V motion prompt (use *only* in the video stage, not the still):**
> `Slow, steady, imperceptible camera push-in centered gently on the potter's hands and bowl, keeping the lower concrete floor zone calm and clear. Subtle continuous wheel rotation and delicate hand pressure, faint natural breathing, steady soft daylight from camera left with zero flicker or exposure shift. Stable background geometry, no camera shake, no warping, no extra objects entering the bottom fifth.`

---

### 5. Recommended Generation Workflow
1. **Generate and lock Shot 1 first.** Don't move on until the studio colors, window side, wardrobe, and empty bottom quarter are right.
2. **Chain Shot 1 as a reference image** (if your generator supports image/style refs) when generating Shot 2 (locking apron, sleeves, hands, lighting, and wall tone) and Shot 3 (locking shelf wood tone, light angle, and overall color grade). If multi-reference is supported, pass **Shot 2** alongside Shot 1 into Shot 3 to preserve the bowl silhouette across the raw-to-fired jump.
3. **Check bottom-fifth safety before animating** by dropping a temporary 20%-height rectangle guide over Shot 1 and previewing a 10% zoom—verify the wheel base and potter's hands stay clear of the box from start to end of the push-in.
