Use the exact camera angle, framing, and studio lighting from Image 1 as the base scene, making only the two material swaps below while keeping the foreground furniture unchanged.

### Edit Prompt

```text
Edit Image 1 using Image 2 and Image 3 as material references only. Keep Image 1’s exact camera angle, lens perspective, framing, studio lighting direction, and composition unchanged.

Preserve intact from Image 1:
- The cream bouclé armchair on the left, keeping its exact position, proportions, silhouette, fabric texture, seams, legs, and natural cream color.
- The slender brushed-brass floor lamp directly behind the armchair, keeping its exact position, height, proportions, metallic finish, and design details.
- Any existing baseboard or architectural edge trim, kept cleanly aligned at the wall–floor junction.

Edits to apply:
1. Floor: Completely replace the gray carpet across the entire floor plane of Image 1 with the herringbone white-oak wood flooring from Image 2. Project the herringbone pattern realistically across the floor plane with correct perspective foreshortening matching Image 1’s camera angle. Scale the oak planks naturally relative to the armchair and lamp (do not enlarge the close-up swatch scale or paste it flat). Match Image 2’s oak grain, warm pale tone, subtle plank seams, and low-sheen finish. Ground the armchair and brass lamp base firmly on the wood surface with accurate hard-floor contact shadows, soft ambient occlusion, and subtle reflections consistent with Image 1’s lighting. Remove all traces of the original gray carpet, including beneath the chair, between its legs, and around the lamp base.
2. Back wall: Completely repaint the beige back wall in Image 1 with the matte slate-blue color from Image 3 (#2F4558). Match the exact hue and value of Image 3 with a smooth, flat, non-reflective matte painted wall finish. Preserve realistic studio light falloff across the wall, along with the natural soft shadows cast by the armchair and floor lamp onto the painted surface. Remove all remnants of the original beige wall color.

Color and lighting integration:
Maintain natural photorealistic interaction between the new surfaces and existing subjects—subtle warm bounce light from the oak floor onto the lower edges of the chair and brass base, and restrained slate-blue ambient influence in the deepest shadow areas behind the armchair and lamp—without shifting the cream bouclé hue or the brushed-brass tone.

Constraints:
Do not alter the camera angle, crop, aspect ratio, armchair, or floor lamp. Do not include any swatch borders, card edges, lighting artifacts, or text from Image 2 or Image 3. Maintain the realistic studio photograph aesthetic of Image 1.
```

### Quick Tips
- **Cropping the swatches:** Crop Image 2 and Image 3 tightly so they show only the oak flooring and `#2F4558` paint color (no white margins, swatch numbers, or printed labels) to prevent edge or text bleed.
- **Plank scale:** If the herringbone boards render too large on the first pass, add one short line under edit #1 specifying a realistic plank width (e.g., *“Use standard residential herringbone planks roughly 3–4 inches wide relative to the armchair’s seat width.”*).
- **Hex accuracy:** Many image-edit models rely more heavily on Image 3 visually than on the hex string, so keeping `#2F4558` alongside the explicit visual reference gives the most reliable match.
