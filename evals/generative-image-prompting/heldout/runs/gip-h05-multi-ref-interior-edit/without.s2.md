Here is a copy-paste-ready prompt designed for multi-reference image editors (Gemini/Nano Banana, GPT Image, Flux Kontext, etc.) that separates each image's role, locks the geometry and lighting of Image 1, and prevents flat-swatch pasting or color bleed:

```text
Edit Image 1 using Image 2 and Image 3 strictly as material and color references:

- Base scene (Image 1): Preserve the exact camera angle, lens perspective, framing, crop, aspect ratio, studio lighting direction, and overall composition. Keep the cream bouclé armchair on the left and the slender brushed-brass floor lamp directly behind it completely unchanged in position, scale, silhouette, details, material texture, and color.
- Floor swap (use Image 2): Replace only the gray carpet in Image 1 with the herringbone white-oak flooring from Image 2. Project the herringbone pattern realistically onto the floor plane in true 3D perspective receding away from the camera, scaled proportionally to the armchair so the plank dimensions look natural in the room. Match the white-oak tone, subtle wood grain, plank seams, and low-sheen finish from Image 2. Ground the armchair legs and lamp base solidly on the wood with accurate contact shadows, directional cast shadows matching Image 1's lighting, and very soft, diffused reflections on the oak surface.
- Wall repaint (use Image 3): Repaint only the beige back wall in Image 1 with the matte slate-blue color from Image 3 (hex #2F4558). Preserve the wall's subtle flat drywall/plaster texture and natural light-to-shadow gradient from Image 1's studio lighting—showing true #2F4558 in the midtones, slightly lifted in lit areas and deeper in shadows behind the chair and lamp. Maintain crisp, clean edges around the textured cream bouclé silhouette, the thin brushed-brass lamp stem and shade, and along the floor junction (and existing baseboard/trim, if present).

Photorealistic interior studio photograph. Do not shift the camera, alter the chair or lamp, tint the cream bouclé blue, add extra furniture, rugs, or decor, or paste Image 2 or Image 3 flat onto the frame. No swatch borders, seams, labels, or artifacts.
```

### Quick tuning notes (if the first pass drifts)
- **Plank scale/orientation:** If the herringbone looks oversized or too busy, add `medium-scale narrow planks with the chevron points running straight toward the back wall`.
- **Baseboards/trim:** If Image 1 has beige baseboards and you want them crisp white instead of slate-blue, add `Keep/paint the baseboard crisp matte white` (otherwise specify `match the baseboard to Image 1` or `#2F4558`).
- **Wall/chair separation:** If the model tints the cream bouclé slightly cool, reinforce `Keep the bouclé upholstery neutral warm cream with zero blue color cast`.
