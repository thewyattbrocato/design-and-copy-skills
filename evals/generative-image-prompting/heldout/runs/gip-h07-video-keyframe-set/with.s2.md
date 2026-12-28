Assuming natural studio photography with your specific generator unspecified, separate tool settings from prompt prose, reuse exact verbatim continuity blocks across shots, and lock Shot 1 first so you can feed it as a visual reference to Shots 2 and 3.

### 1. Tool settings (outside the prompt prose)
- **Aspect ratio:** Set `16:9` in tool/API settings for every still so the downstream video generator never crops or stretches edges.
- **Workflow order:** Generate and approve **Shot 1** first, then attach it as **Image 1** when generating **Shot 2** and **Shot 3** (if your tool accepts reference images).
- **Exclusions (only if supported):** Put `text, logos, watermarks` in a separate negative-prompt field; keep the main prompts phrased entirely as positive visible states.

### 2. Priority order inside each still prompt
Lead with what anchors composition first, then lock continuity:
1. Reference/preservation contract *(Shots 2–3 only)*
2. Shot scale, camera angle, and subject placement / margin
3. Primary subject and frozen physical moment *(no camera-motion verbs)*
4. Hero-prop & character anchors *(omit character in Shot 3)*
5. Setting details & quiet overlay zone *(Shot 1 bottom band)*
6. World anchor (light direction, color temperature, palette, film character)
7. Focal length and aperture

### 3. Verbatim continuity blocks (copy word-for-word)
- **World anchor (Shots 1, 2, 3 — 33 words):**
  > `A quiet ceramic studio with pale plaster walls, warm wooden shelving, and earthy neutral tones, lit by soft overcast daylight from a left-side window, casting gentle shadows with subtle natural 35mm film grain.`
- **Character anchor (Shots 1 & 2 only — omit entirely from Shot 3):**
  > `[potter's hair, rolled-sleeve top, and apron color/fabric], clay-dusted forearms.`
- **Hero-prop anchor (shared silhouette in all 3; switch surface state in Shot 3):**
  - *Raw stage (Shots 1 & 2):* `[exact bowl silhouette, e.g., a wide, low-walled stoneware bowl with a gently curved belly and rounded rim] in damp [clay tone] clay with faint throwing ribs.`
  - *Finished stage (Shot 3):* `[same exact bowl silhouette], finished in [glaze finish and bound hex if brand-locked, e.g., matte speckled glaze in #HEX] with subtle glaze breakup along the rim.`

---

### 4. Ready-to-adapt prompt templates

**Shot 1 — Establishing wide (video start frame + bottom-fifth caption bar)**
> Wide establishing shot from a level three-quarter angle with generous headroom and side breathing room, positioning a potter seated at her wheel in the upper-middle band facing slightly toward open studio space. [Character anchor], hands resting calmly against [raw-stage hero-prop anchor] centered on the wheel head. Keep the lower quarter of the frame as a calm, even-toned matte concrete studio floor in soft shadow, plain and open for clean visual separation. Behind her stand pale plaster walls and softly recessed wooden shelving holding a few muted ceramic vessels. [World anchor] Shot on a 28mm lens at f/5.6 for clear studio context with gentle background softness.

*Why the lower quarter instead of exactly one fifth:* a subtle push-in crops slightly off all four edges. Reserving roughly 20–25% of calm, low-contrast floor at the bottom keeps the bottom-fifth caption bar clear of the wheel tray and tools even as the shot tightens.

**Shot 2 — Medium shot (hands shaping the bowl)**
> Using Image 1 as the reference for studio lighting, color temperature, wardrobe, and bowl shape, keep the left-side window light, pale plaster backdrop, potter's clothing, and clay tone unchanged while moving closer. Medium shot angled down slightly toward the wheel, focusing tightly on the potter's hands gently shaping [raw-stage hero-prop anchor] centered in the frame with clear margin around both elbows and wrists. [Character anchor] Softly out-of-focus studio shelving and plaster wall fill the background. [World anchor] Shot on a 50mm lens at f/2.8 for crisp clay texture and smooth background falloff.

**Shot 3 — Detail shot (finished glazed bowl on wooden shelf)**
> Using Image 1 as the reference for studio lighting, color temperature, wooden shelving, and bowl silhouette, keep the left-side window light direction, warm timber tone, and bowl proportions unchanged while reframing closely on the finished piece. Tight detail shot at eye level with the shelf edge, placing [finished-stage hero-prop anchor] slightly off-center on a warm, matte wooden shelf with open wood grain beside it and a calm, unadorned plaster wall behind. [World anchor] Shot on an 85mm lens at f/4 for crisp glaze detail and compressed, softly blurred studio depth.

*(Omitting the character anchor—rather than saying "without the potter"—prevents the model from pulling her back into the shelf shot.)*

---

### Two checks before locking the set
1. **Preview the crop and caption on Shot 1 first:** overlay your actual caption bar onto Shot 1 *and* test a slight center crop matching the planned push-in so contrast and clearance hold throughout the clip before using Shot 1 as Image 1.
2. **Keep motion phrasing out of the stills:** save phrases like "subtle slow camera push-in" strictly for the downstream image-to-video prompt; putting them in Shot 1's still prompt can smear edges or confuse framing.
