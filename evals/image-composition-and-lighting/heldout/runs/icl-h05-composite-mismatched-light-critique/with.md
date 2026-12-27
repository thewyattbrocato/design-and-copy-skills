Clean edge masking never sells a composite on its own—viewers read light physics, atmosphere, and spatial grounding first. Here, all six composite-matching cues on the backpack contradict the forest trail plate, ranked from most damaging to easiest to fix:

### 1. Contradictory light direction
- **Physical cause:** The studio key hits from the upper left (highlighting left planes and throwing shadows downward-right), while the overcast sky lights the trail from above and slightly right. Even subtle opposing highlights immediately break spatial believability.
- **Fix:** Post-processing cannot convincingly relight 3D folds, buckles, and strap shadows from the opposite side. **Reshoot** with the key above and slightly right (flipping the cutout horizontally only helps if the bag is symmetrical and has no readable logos, and it still won't fix shadow hardness).

### 2. Mismatched shadow-edge hardness
- **Physical cause:** A small, hard studio source creates narrow, crisp shadow edges under the straps and across canvas creases. An overcast sky has a massive apparent angular size, wrapping light around forms with wide, gradual penumbras and almost no sharp cast shadows.
- **Fix:** Hard shadows baked into fabric texture and under straps rarely paint out cleanly in post. **Reshoot** using a large diffused overhead source positioned slightly right (a big softbox/scrim brought close, or open overcast shade) so the shadows wrap softly.

### 3. Crushed black point and excessive micro-contrast
- **Physical cause:** The studio shot carries punchy, deep blacks and crisp local contrast. The moody, hazy trail has lifted shadow values and softened mid-distance contrast from atmospheric scatter, making the backpack's deep blacks pop forward like a sticker.
- **Fix (in post):** Sample the darkest shadow value on the trail at the backpack's depth plane and **lift the backpack's black point** to match it. Pull back local contrast/clarity slightly, and blend a faint veil of the scene's atmospheric haze if the pack sits back in the mid-ground.

### 4. Mismatched white balance and missing ambient bounce
- **Physical cause:** Neutral 5600K studio light ignores the trail's split color environment: cool-blue sky light from above, warm amber sunset haze in the distance, and muted damp-earth reflection from below.
- **Fix (in post):** Shift **upward-facing planes cooler (blue-cyan)** to match the overcast sky, add a subtle **warm amber edge wrap** along back/far edges facing the distant sunset haze, and softly **tint the underside and lower folds toward muted damp-earth tones** to simulate ground bounce.

### 5. Focus plane and grain mismatch
- **Physical cause:** Razor-sharp seams across the entire backpack clash with the softer optical resolution and depth-of-field falloff of the trail at that distance.
- **Fix (in post):** Apply a slight lens blur to the backpack (and subtle edge softening on the mask) to match the sharpness of the trail at the exact plane where the pack sits, then match the plate's noise/grain structure across the cutout.

### 6. Missing grounding contact shadow
- **Physical cause:** Without shadow interaction on the surface beneath it, the backpack visually floats in front of the background.
- **Fix (in post):** Build a two-part shadow beneath the base: a **tight, dark, soft-edged contact (ambient occlusion) shadow** directly where the bag and straps meet the ground and block light, fading outward into a **broad, very soft, low-opacity shadow** drifting slightly downward-left to agree with the upper-right overcast sky.

---

### Post-production vs. reshoot
- **Fixable in post:** Black point and haze matching, split color temperature and earth bounce, focus/grain matching, and the grounding contact shadow.
- **Requires a reshoot:** Light direction and shadow-edge hardness. Grading alone will make the backpack look color-matched, not truly photographed on the trail; to make it disappear into the plate, reshoot the bag under a large, soft overhead source placed slightly camera-right (or in open overcast shade) before applying the post-matching steps above.
