Use **Draft 1** as your working base. Discard Draft 2 from the edit chain (keep it only as a loose visual reference for the terracotta shade if you like the hue, without pasting its color-shifted or cropped pixels over Draft 1).

### Why Draft 1 wins
Draft 1 has every element that is hardest to preserve or rebuild: sharp wood grain, crisp window mullions, natural faces and hands, balanced daylight, grounded shadows, and the full uncropped center arch. Its two flaws—faint lettering on a flat cream wall and one wrong-colored object—are strictly localized and easy to fix cleanly.

Draft 2 shows classic **generational drift** from five chained whole-image edits: lost micro-detail (waxy faces, smeared scarf pattern), a global cool/magenta shift with flattened shadows, and a tighter crop at the top of the center arch. Editing on top of Draft 2—even to "fix the faces" or "uncrop the arch"—will only compound that degradation.

### Exact next step
Start fresh from a **copy** of Draft 1 at its native **2400×1350**, keeping the original untouched as a locked bottom/reference layer, and apply **only localized edits**—no more whole-image edit passes:

1. **Clear the right cream wall panel (keep it blank for HTML text).**
   - *Best (zero AI drift):* Mask just the lettering region and use spot-healing / content-aware fill, or patch it with a sampled cream gradient matched with a subtle noise/plaster grain layer matching the surrounding wall.
   - *Alternative:* Run a single **masked inpaint** strictly over the lettering area matching the adjacent blank cream wall tone and daylight falloff, explicitly requesting no text or markings.

2. **Change the cobalt blue planter to terracotta.**
   - *Best (preserves original lighting and crisp edges):* Isolate just the pot (excluding the plant foliage, chair, and floor) and shift it non-destructively with a masked **Hue/Saturation** or **Color Match / Selective Color** adjustment layer until it reads as warm, natural terracotta balanced to Draft 1's daylight.
   - *Alternative:* If the ceramic texture needs to change (not just the hue), run a single **masked inpaint** restricted strictly to the planter body, matching Draft 1's warm lighting and leaving the existing contact shadow intact.

3. **Check for blue color spill.**
   - Because the original pot was bright cobalt blue, check the adjacent floor, chair leg, and baseboard for any faint blue bounce light/reflection and neutralize just that spill locally so the terracotta sits naturally in the room.

4. **If your generator only outputs full frames:**
   - Still generate from **Draft 1** (one pass, not chained), then composite **only** the masked wall patch and masked planter patch back onto Draft 1 with clean feathered edges—never replace the whole canvas. (Don't pull Draft 2's wall or planter across directly unless you re-align and color-correct them, since Draft 2 is shifted cooler/magenta and cropped tighter.)

5. **Verify before export:**
   - Toggle Draft 1 on/off (or check with a **Difference** blend mode) to confirm that every pixel outside the two edited masks—faces, hands, the far visitor's scarf pattern, wood grain, window mullions, daylight warmth, shadow depth, and the full top of the center arch—is unchanged.
   - Confirm final dimensions are still **2400×1350**.
   - Overlay your real HTML headline copy to verify the blank cream panel reads cleanly with no ghost lettering and sufficient contrast.
