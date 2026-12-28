Here is a copy-pasteable multi-reference edit prompt built for instruction-based image editors (attach your images in the exact order listed):

```text
Edit Image 1 using Image 2 and Image 3 strictly as material and color references. Keep Image 1's exact camera angle, focal length, framing, perspective, and studio lighting setup unchanged.

Keep intact from Image 1:
- The cream bouclé armchair on the left, preserving its exact shape, proportions, position, base/legs, and tactile cream bouclé fabric texture.
- The slender brushed-brass floor lamp directly behind the armchair, preserving its exact placement, height, silhouette, thin stem, warm brushed-brass finish, and crisp edge separation against the new darker wall.
- Any existing room geometry, trim, or baseboard.

Apply only these two surface replacements:
1. Floor (Image 2): Replace the entire gray carpet in Image 1 with the herringbone white-oak flooring from Image 2. Match Image 2's wood tone, grain, plank proportions, and sheen, laid seamlessly across the full floor in true perspective aligned to Image 1's camera angle and scaled realistically relative to the armchair. Do not paste the swatch flat or show seams/borders. Preserve realistic contact shadows and ambient occlusion beneath the armchair and floor lamp base, with subtle natural light reflection across the oak surface.
2. Back wall (Image 3): Repaint the entire beige back wall in Image 1 in the matte slate-blue paint color (#2F4558) from Image 3. Keep the flat, matte, non-reflective finish while preserving Image 1's subtle wall texture, natural studio light falloff, and soft shadows cast by the armchair and lamp. Maintain clean, precise edges along the wall-to-floor boundary (or existing baseboard) and around the bouclé texture and slender lamp stem.

Consistency constraints:
- Remove all traces of the original gray carpet and beige wall paint.
- Keep the cream bouclé neutral cream, the brushed brass warm and metallic, and the white oak faithful to Image 2 without unintended blue color cast on the furniture or floor.
- Do not add, remove, resize, or reposition any objects, decor, shadows, or architectural details.
- Do not include swatch cards, borders, text, or collage framing. Output a single clean studio photograph.
```

**Quick tips before running:**
- **Image order:** Upload them in order as `Image 1` (room), `Image 2` (oak swatch), `Image 3` (slate-blue swatch) so the references map cleanly.
- **Baseboards:** If Image 1 has a baseboard and you want it painted `#2F4558` too (or kept white), swap `"Any existing room geometry, trim, or baseboard"` for an explicit instruction so the model doesn't guess.
- **Exact hue:** Most editors anchor color primarily to `Image 3` rather than interpreting the hex code literally, so keeping both together helps lock in the matte `#2F4558` value and finish.
