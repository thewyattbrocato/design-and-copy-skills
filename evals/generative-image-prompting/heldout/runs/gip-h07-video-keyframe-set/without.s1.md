Treat the three prompts like a single **modular shot list**: put every visual constant into locked blocks you copy **verbatim** into all three prompts, and swap only framing, lens, subject crop, and clay/glaze state.

### 1. Build a locked "shoot bible" (copy verbatim across all 3)
* **Lighting & direction:** Lock one motivated key light, side, and color temperature—for example, *soft diffused afternoon daylight from a large studio window off frame-left, gentle warm bounce from frame-right, soft shadow falloff, no harsh artificial lamps*. Keeping the key light on the same side in all three frames makes them cut together immediately.
* **Color & material palette:** Name exact, muted textures so the model doesn't drift (*warm chalky plaster walls, weathered honey-oak shelving, matte raw concrete floor, speckled oatmeal-grey stoneware, muted charcoal linen*).
* **Camera & film look:** Keep one camera aesthetic (*35mm cinema still, natural dynamic range, subtle organic grain, restrained editorial color grade, matte natural skin, no glossy HDR or artificial sharpness*). Change **only** the lens/depth of field as you move closer (e.g., 28mm → 50mm → 85mm).
* **Shared set cues:** Even when the background is soft, carry recurring background cues (wooden drying racks with pale bisque bowls, subtle clay dust haze, warm oak tones) so Shot 3's shelf clearly lives in Shot 1's room.

### 2. Lock continuity across the potter and the bowl
* **Potter (Shots 1 → 2):** Repeat identical wardrobe, sleeves, apron, and hand details (*faded charcoal linen apron dusted with dry clay over a rolled-sleeve oatmeal linen shirt; calm bare hands, short unpolished nails, thin coat of pale wet slip on fingers and forearms*). Skip rings, bracelets, or watches—they distort easily in close-ups and clay work.
* **Bowl transformation (Shots 1 & 2 → Shot 3):** Keep the **exact same silhouette and surface marks** across all three stages—e.g., *low, wide, softly rounded stoneware bowl with a gently flared rim and subtle horizontal throwing ribs*.
  * **Shots 1–2 (wet clay):** describe it as *wet, raw speckled warm-grey stoneware with satin water sheen and concentric throwing rings*.
  * **Shot 3 (finished product):** keep those same ribs and profile, then layer on the glaze (*fired with a satin speckled cream glaze breaking warm toasted brown along the flared rim, showing an unglazed buff clay foot ring*).
* **Workflow tip for real products:** If this is a real bowl you sell, feed an actual product photo of it as the reference for Shot 3 (or pick Shot 3 first), then match its silhouette backward into Shots 1 and 2.

### 3. Design Shot 1 specifically for I2V push-in + bottom-fifth caption
* **Reserve the bottom 20% cleanly:** Place the potter, wheel head, and bowl in the **upper ~70–75%** of the frame. Explicitly assign the bottom fifth to uncluttered, low-contrast, softly shaded negative space (e.g., *shadowed matte concrete floor, free of stools, stray bowls, bright reflections, or tools*).
* **Leave margin for the push-in:** A slow push-in expands objects outward toward the edges. Frame Shot 1 slightly wider than you think you need—and keep the focal subject elevated above the caption zone—so the bowl and hands stay cleanly above the bottom fifth even at the end of the zoom.
* **Use clear depth planes for natural parallax:** Give the video model distinct foreground/midground/background separation: *unobstructed midground potter and wheel against a softly out-of-focus background of drying shelves and the frame-left window*. Avoid dangling foreground clutter across the subject, which can smear during motion.
* **Prompt a calm, held moment—not mid-action chaos:** Avoid flying water droplets, spinning motion-blur streaks, or heavy slurry splashes; I2V models tend to turn frozen droplets into flickering smears during a push-in. Favor crisp, still posture (*potter seated and leaning forward in quiet focus, hands resting steadily on the wet bowl rim*) and crisp concentric rings on the wheel head.
* **Protect Shot 1's silhouette:** Avoid busy pottery stacks or high-contrast window mullions right behind the potter's face or hands, and explicitly exclude *text, logos, labels, watermarks, or signage*.

---

### Recommended prompt slot order
Use the exact same structure for all three, generating natively at **16:9**:

> `[1. Framing, aspect ratio & lens]` + `[2. Subject / bowl state & action]` + `[3. Composition & safe zones]` + `[4. Locked environment]` + `[5. Locked lighting]` + `[6. Locked camera & color style]` + `[7. Exclusions]`

#### Ready-to-adapt template

**Locked blocks (paste identically into all 3 prompts):**
* **Environment:** `inside a quiet, lived-in ceramic studio with warm chalky plaster walls, weathered honey-oak drying racks holding pale bisque ware, subtle dried clay dust on surfaces.`
* **Lighting:** `soft diffused late-afternoon daylight from a large window off frame-left, gentle warm wood bounce from frame-right, natural shadow falloff, consistent neutral-warm color temperature, no harsh artificial lights.`
* **Style:** `16:9 cinematic 35mm film still, natural dynamic range, subtle organic grain, restrained editorial color grade, realistic matte textures, no glossy HDR, no text, signage, labels, or watermarks.`

**Shot 1 — Establishing wide (I2V anchor + caption bar)**
> Wide establishing shot, 28mm lens, deep-to-moderate depth of field. A female potter seated at her kick/electric wheel, centered slightly right of frame, leaning calmly forward with focused posture; her bare hands rest steadily on a low, wide, softly rounded wet raw speckled grey stoneware bowl with a gently flared rim and horizontal throwing ribs. She wears a faded charcoal linen apron dusted with dry clay over a rolled-sleeve oatmeal linen shirt. **Framed slightly high in the 16:9 composition with generous headroom and side margins for a slow camera push-in; the entire bottom fifth of the frame is empty, uncluttered, softly shaded matte concrete floor with no props, stools, bowls, or bright highlights.** Softly blurred drying racks sit behind her; no clutter overlaps her silhouette or face. Crisp stillness, no motion blur, no splashing water droplets. `[+ locked Environment]` `[+ locked Lighting]` `[+ locked Style]`

**Shot 2 — Medium shot (hands shaping bowl)**
> Medium close-up shot, 50mm lens, shallow depth of field. Close on the potter's forearms and bare clay-coated hands—same faded charcoal apron and rolled oatmeal linen sleeves, short unpolished nails, thin pale slip on her fingers—gently shaping the wet raw speckled grey stoneware bowl centered on the wheel head, keeping the same low, wide silhouette, gently flared rim, and horizontal throwing ribs. Water sheen catches the light on the rim; soft blurred ceramic studio background matching the wheel workspace, no splashing droplets or exaggerated blur, natural realistic hands with five fingers. `[+ locked Environment]` `[+ locked Lighting]` `[+ locked Style]`

**Shot 3 — Detail shot (finished glazed bowl)**
> Intimate detail shot, 85mm lens, shallow depth of field. The exact same low, wide, softly rounded stoneware bowl with a gently flared rim and subtle horizontal throwing ribs—now kiln-fired and finished in a satin speckled cream glaze breaking warm toasted brown along the rim, unglazed buff clay foot ring visible—resting on a weathered honey-oak studio shelf, placed slightly off-center with soft breathing room. Faint dried clay dust and natural wood grain on the shelf; softly out-of-focus plaster wall and pale bisque bowls in the distance, lit from frame-left to match the studio window. `[+ locked Environment]` `[+ locked Lighting]` `[+ locked Style]`

---

### Quick production order before animating
1. **Lock one hero still first** (Shot 1 if inventing the whole studio; Shot 3 if matching a real product), then feed that winning image as a style/color/subject reference when generating the other two.
2. **Test the push-in crop on Shot 1 first** with a quick 8–10% digital zoom in your editor to verify the wheel, bowl, and hands stay cleanly above the bottom-fifth caption bar before spending video-generation credits.
3. **Keep the Shot 1 video prompt minimal** (e.g., *very slow, steady camera push-in, subtle breathing and gentle wheel rotation, locked lighting and composition, uncluttered shadowed floor at bottom*) so the model preserves the exact still framing and caption-safe zone.
