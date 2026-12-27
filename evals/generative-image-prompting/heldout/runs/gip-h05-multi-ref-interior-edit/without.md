Here is a copy-paste-ready multi-reference edit prompt:

```text
Using Image 1 as the base scene and exact composition reference, perform a photorealistic interior edit combining the three references:

1. Keep unchanged from Image 1:
   - Keep the exact camera angle, lens perspective, horizon line, crop, and framing.
   - Preserve the cream bouclé armchair on the left exactly as shown (same position, scale, silhouette, cushion shape, seams, base/legs, and textured cream bouclé weave).
   - Preserve the slender brushed-brass floor lamp directly behind the armchair exactly as shown (same position, height, thin stem, fixture/shade, and brushed-brass finish).
   - Preserve any existing trim/baseboard edge, studio layout, and overall lighting direction and exposure. Do not add, remove, or restyle any objects.

2. Replace the floor using Image 2:
   - Replace the entire gray carpet in Image 1 with the herringbone white-oak wood flooring from Image 2.
   - Do not paste Image 2 flat or head-on; map the herringbone pattern onto the floor plane so it recedes accurately with Image 1’s perspective and vanishing lines.
   - Match the white-oak tone, grain character, subtle plank seams, and low-sheen matte finish of Image 2, scaled realistically relative to the width of the armchair.
   - Ensure the flooring runs cleanly beneath the armchair and lamp base and meets the back wall edge crisply with zero gray carpet residue.

3. Repaint the back wall using Image 3:
   - Repaint the entire beige back wall in Image 1 to match the exact matte slate-blue paint color from Image 3 (#2F4558).
   - Maintain a flat matte painted finish (no glossy hotspots) while retaining subtle real-world wall micro-texture, natural light falloff across the wall, and soft shadows cast by the chair and lamp.
   - Keep razor-clean masking along the floor/baseboard seam and around the fuzzy cream bouclé outline and slender brushed-brass lamp pole and shade, with no blue color spill onto the chair, lamp, or floor.

4. Lighting, shadows, and realism:
   - Keep Image 1’s original soft studio key light, white balance, and shadow direction.
   - Ground the armchair and brass floor lamp base onto the oak planks with accurate, crisp contact shadows and soft ambient occlusion.
   - Add only restrained, physically believable wood-grain light response on the floor and minimal neutral ambient bounce so the cream bouclé stays true cream and the brass remains natural brushed gold.

Avoid: shifted camera angle, moved or altered armchair/lamp geometry, oversized or flat-mapped herringbone planks, glossy painted walls, drifted blue hue away from #2F4558, leftover carpet fibers, blue/yellow tint bleeding onto the upholstery, or added decor, props, text, or watermarks.
```

**Quick tuning notes:**
- **If the model ignores or drifts from `#2F4558`:** Keep the swatch image (`Image 3`) attached and change *"match the exact matte slate-blue paint color from Image 3 (#2F4558)"* to *"match the exact deep, muted matte slate-blue swatch in Image 3 (hex #2F4558); do not brighten toward teal or navy."*
- **If Image 1 has a baseboard:** Add one explicit line for it (e.g., *"keep the existing baseboard white"* or *"paint the baseboard matte #2F4558 to match the wall"*) so it doesn't blend ambiguously into the wall or floor.
- **If herringbone scale looks too big/small:** Specify a physical plank reference, such as *"narrow planks roughly 2.5–3 inches wide relative to the armchair."*
