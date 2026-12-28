# Error taxonomy and inspection checklist

Use this during a full inspection or whenever a flaw sits on the border between two categories. Keep each finding on the axis that explains *why* it failed so the next step chooses the right fix (masking, compositing, regenerating, or moving to a deterministic tool).

## High-risk zoom zones

After checking the full frame for composition, tone, and lighting, inspect these areas at 100% zoom (or request tight crops when working from a preview):

1. **Hands and extremities:** finger count, fused or split tips, thumb orientation, grip contact with held objects, extra or missing toes, misaligned shoes.
2. **Faces and heads:** eye gaze direction, pupil shape, iris symmetry, teeth count and uniformity, ear geometry, glasses frames and bridge alignment, hairline blending.
3. **Contact points and supports:** feet, wheels, furniture legs, bottles, or props meeting the ground or tabletop—look for floating gaps, missing ambient occlusion, or shadows detached from the base.
4. **Reflections, glass, and water:** mirrored poses, labels, light sources, and background windows matching the real subject; coherent refraction through liquid or lenses.
5. **Text, numbers, and marks:** every readable string, digit, unit, punctuation mark, logo, stamp, or emblem—including small background signage that sits inside the focal plane.
6. **Continuous thin structures:** cables, railings, poles, instrument strings, straps, stems, frames—check that lines enter and exit occluders at matching angles without vanishing mid-air or breaking into floating segments.
7. **Edges, seams, and frame borders:** collars against necks, hair against backgrounds, edited-object silhouettes, canvas-edge clipping, and alpha boundaries on both light and dark surfaces.

## The four orthogonal axes

### 1. Structure, anatomy, and physics

Defects in how the depicted world holds together relative to its intended style:

- **Anatomy:** wrong digit counts, fused digits, impossible joint bends, mismatched limb lengths, asymmetric eyewear or facial features, duplicated limbs.
- **Topology and object permanence:** an object smoothly melting into fabric or skin instead of sitting in front of or behind it; handles, pipes, straps, or rods that disappear mid-span; disconnected floating parts.
- **Lighting and shadows:** shadows pointing in conflicting directions without a matching multi-source setup; hard shadow next to a soft shadow under the same key light; shadows cast toward the stated light source; missing contact shadow under a grounded object.
- **Perspective and optics:** bent straight edges (doorframes, horizons, tabletops, shelves) outside intentional wide-angle distortion; conflicting vanishing points; reflections showing the wrong object or angle; inconsistent depth-of-field blur (sharp patch inside a heavily blurred plane).
- **Surface microtexture (AI tells):** overly smooth, waxy, or plastic skin; smeared or mushy repeating textures (fabric weave, brick, foliage, hair strands); glowing rim haze or hyper-saturated contrast cast that does not fit the scene's light source.

### 2. Text and graphic fidelity

Defects in rendered letters, numbers, or crisp graphic marks:

- **Spelling and glyph integrity:** missing, doubled, transposed, or hallucinated characters; character swaps (such as `1` for `I`, `5` for `S`, or `vv` for `w`); broken punctuation or merged strokes.
- **Layout and legibility:** wavy baselines, wildly uneven spacing, distorted perspective wrapping on curved surfaces, text too soft or cramped to read at display size.
- **Brand marks and structured graphics:** warped or melted emblems, altered letterforms inside a logo, uneven bars in machine-readable codes, misaligned gridlines or ruled tables.
- **Unrequested text:** stray gibberish lettering, faux watermarks, or accidental corner signatures when the brief called for a text-free surface or when typography will be overlaid later.
- **Rule of thumb for background text:** softly illegible lettering on a heavily out-of-focus, distant surface is usually **not** a blocker when the brief does not require legible text and it does not draw the eye away from the subject.

### 3. Brief and prompt adherence

Defects where pixels may look plausible on their own yet contradict the request:

- **Counts:** too many or too few requested items, people, or repeated elements.
- **Attribute binding:** colors, materials, or clothing swapped between two subjects (for example, the right color placed on the wrong object).
- **Spatial relations:** left/right swapped, foreground/background reversed, requested negative space for a headline or overlay filled with clutter.
- **Omissions and extras:** a mandatory prop or feature dropped, or an unrequested object added that clashes with the scene or brand.
- **Medium and mood mismatch:** photorealistic output when a flat illustration was requested, or warm sunset light when cool overcast daylight was specified.

### 4. Edit preservation, seams, and transparency

Defects relevant whenever a source image, reference set, or transparent background is involved. Always verify against the original/reference first—never judge the edited image alone.

- **Identity and subject drift:** altered facial structure, eye color, removed birthmarks or natural skin lines, changed hairstyle, reshaped product silhouette, or swapped accessories on an untouched person or item.
- **Background and layout leakage:** shifted props, changed backdrop pattern, or altered crop/framing outside the requested edit region.
- **Global resampling drift (multi-turn):** progressive softening, waxy texture, muddier shadows, or subtle overall warm or cool color cast across the whole canvas after chaining sequential whole-image edits.
- **Mask seams and halos:** bright or dark outline hugging the edited boundary, abrupt texture change, lighting direction mismatch between the patched area and its surroundings, or mismatched grain/noise.
- **Transparency and cutout defects:**
  - Missing alpha channel (RGB instead of RGBA), including an opaque gray-and-white grid baked directly into the background pixels.
  - Light or dark matte fringe (typically 1–4 px) around the silhouette, invisible on a matching canvas and obvious on the opposite polarity (always inspect on both near-white and dark charcoal backgrounds—and a bright contrasting matte if faint halos are suspected—as starting points; also check the outer canvas perimeter for `alpha = 0` so no edge is sliced off).
  - Semi-transparent shadows or glows baked into the alpha channel that look muddy on dark backgrounds or cut off sharply against a canvas edge.
  - Accidental semi-transparent holes knocked out inside the solid subject (check against a high-contrast background; normally fixed by painting the interior alpha back to fully opaque in an editor).

## Observed versus inferred phrasing

Keep evidence clean when others will act on your report:

- **Observed:** "A 3 px bright outline runs along the right shoulder when viewed against a dark background."
- **Inferred:** "Likely leftover white-background matte from the cutout pass."
- **Not confirmed:** "Tiny label print below the headline is too soft at this preview size to verify spelling; supply a full-resolution file or 100% crop."
