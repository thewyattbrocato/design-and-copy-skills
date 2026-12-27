Use **Draft 1** as your working master. **Do not build from Draft 2.**

### Why Draft 1 wins
Draft 2 shows classic **generational drift** from five chained whole-image edits: every pass re-synthesizes the whole canvas, baking in waxy faces, a smeared scarf pattern, flattened shadows, a cool/magenta color shift, and tightened framing on the center arch. None of those losses are cleanly reversible without starting over.

Draft 1 preserves everything that is hard to fix—sharp wood grain, crisp mullions, natural faces/hands, scarf detail, balanced daylight, and full arch headroom—and its two flaws are small, isolated, and straightforward to correct **without touching a pixel outside them**.

---

### Exact next step: one localized, non-destructive pass on Draft 1

1. **Lock Draft 1 at 2400×1350.** Duplicate it as the base layer of a layered working file (e.g., Photoshop, Affinity, Figma + raster editor). Never overwrite it and never run another whole-image AI edit over it.
2. **Clear the right cream wall lettering (pixel-preserving, non-generative first).**
   - On a new layer masked strictly to the lettering area, use **Healing / Spot Removal / Content-Aware Fill** or a soft textured brush sampled from the clean cream wall immediately around it, matching the wall's subtle daylight gradient and grain so no ghost glyphs or repeating patches remain.
   - *Only if the lettering crosses a complex texture/gradient that fills unevenly:* run a **single masked local inpaint** restricted strictly to that wall panel asking for a blank cream plaster wall matching Draft 1's warm daylight and grain.
3. **Recolor the cobalt planter to terracotta (non-generative first).**
   - Mask the planter body tightly (excluding foliage, chair leg, and floor contact shadow).
   - Add a **Hue/Saturation + Color Balance (or Selective Color / Curves) adjustment layer** to shift cobalt blue to muted terracotta while preserving Draft 1's exact silhouette, edge anti-aliasing, and lighting. If the cobalt pot reads as glossy ceramic, pull back the specular highlights slightly so it reads as matte terracotta.
   - **Check for blue spill:** neutralize any cobalt-blue bounce light or rim fringe reflected onto the adjacent floorboard, chair leg, or lower leaves, and feather in a very subtle warm terracotta reflection if needed.
   - *Only if the material/surface finish cannot be recolored convincingly:* run a **single masked local inpaint** strictly over the planter mask in Draft 1, then feather-composite it back onto Draft 1.
4. **If a masked editor isn't available (whole-image AI editor only):**
   - Do **not** chain another edit onto Draft 2, and do **not** drop Draft 2 patches directly onto Draft 1 unadjusted (its cool/magenta shift, flattened shadows, and tighter crop will misalign and leave visible seams).
   - Instead, crop tightly around each target region (or generate a **single fresh edit branched directly from Draft 1**—never chained), then composite **only** the wall/planter patches back onto the locked Draft 1 canvas after aligning scale and matching Draft 1's warm daylight and shadow contrast.
5. **Verify before export:**
   - **Blink test (A/B toggle) against locked Draft 1 at 100% zoom:** faces, hands, scarf pattern, wood grain, window mullions, shadow contrast, color temperature, and center-arch headroom must be identical.
   - **Inspect both fixes + HTML overlay:** confirm zero faint lettering ghosts, no cobalt halos/spill, exact **2400×1350** dimensions, and test the real HTML headline overlaid on the right cream panel at target desktop/mobile hero crops for contrast and legibility.
   - Keep the layered master file; export a flattened copy for production.

*(Draft 2 can be retired—at most, sample its terracotta hue as a visual color reference if you like that shade.)*
