---
name: image-composition-and-lighting
description: >-
  Use when deciding, critiquing, fixing, or diagramming what sits inside an image frame - "this photo looks flat", "product shot has harsh glare", "fix my portrait lighting", "build a lighting diagram", "composite looks pasted in", "center this or offset it", "check for tangents". Covers 3-value mass planning, silhouettes, camera height and working distance, depth layering, tangents, apparent light size and falloff, key-to-fill ratios, motivated light, glossy reflections, and composite matching. Not for page grids or image placement (layout-structure), UI shadows or screen hierarchy (visual-hierarchy), UI/brand palettes (color-palette), logos (brand-identity), shoot schedules/releases (photography-art-direction), thumbnails (thumbnail-and-cover-design), or AI prompt syntax (generative-image-prompting).
---

# Image composition and lighting

Light *builds* composition: value masses, shadow edges, and reflection gradients decide what a viewer reads first, what recedes, and whether a frame feels grounded or fake. Left to habit, advice recites "rule of thirds," "golden hour," and "three-point lighting" without solving why a subject melts into the background, why close lenses distort faces, why glossy surfaces catch ugly squares of glare, or why pulling one diffuser closer darkens the backdrop.

## Do not produce

- Mechanical "rule of thirds" mandates where dead-center symmetry fits the subject, architecture, or ceremony better.
- Vague recipes ("add dramatic lighting," "use three-point lighting," "buy a studio kit") when moving one source, card, or camera solves the optical flaw.
- Blaming focal length alone for distortion when the real cause is camera-to-subject working distance.
- Flat front flash or bare small sources placed straight inside a glossy subject's direct reflection angle.
- Advice that treats a softbox as "always soft" regardless of apparent size, or implies light "runs out" after a fixed distance rather than following inverse-square distance ratios.
- Mid-tone subjects melting into matching mid-tone backgrounds, bright hotspots kissing frame borders, or tangents (lines, poles, lamps, or frame edges colliding with heads, shoulders, or joints).
- Composite fixes that blame only edge masking while ignoring mismatched shadow direction, edge hardness, black point, color temperature, haze, and contact shadows.
- Invented defects on an already clean, well-separated, properly lit frame, or essays that blow past an explicit word cap.

## When to use

- Framing, staging, lighting, or diagramming a photograph, illustration, 3D still, product shot, portrait, or self-recorded video frame.
- Diagnosing why an image looks flat, muddy, cluttered, distorted, glare-ridden, or obviously pasted together.
- Choosing camera height, lens feel/working distance, symmetry vs. asymmetry, lighting ratios, or diffuser placement for a stated mood.
- Explaining optical physics (apparent size, penumbra, inverse-square falloff, direct reflection angles) in practical terms.

## When not to use

- Web page grids, CSS layout, multi-ratio page crops, or arranging images alongside text: `layout-structure`, if installed.
- UI elevation shadows, button ranking, or screen visual hierarchy: `visual-hierarchy`, if installed.
- UI/brand color systems, ramps, or WCAG contrast ratios: `color-palette`, if installed.
- Logos, wordmarks, favicons, or app icons: `brand-identity`, if installed.
- Photo-shoot logistics, casting, shot lists, stock curation, or usage releases: `photography-art-direction`, if installed.
- Thumbnail/cover packaging, titles, or platform UI danger zones: `thumbnail-and-cover-design`, if installed.
- Model-specific AI image prompt syntax or reference-role workflows: `generative-image-prompting`, if installed.
- A narrow question with a tight word cap gets only the direct optical fix, never a full framing-and-lighting lecture.
- If an existing frame or plan already nails value separation, clean silhouette, perspective distance, edge hygiene, motivated soft light, and grounded shadows, affirm it directly and suggest at most one or two optional verification checks.

## When facts are missing

State practical assumptions in one line (ambient light availability, subject finish such as matte vs. glossy, camera distance range, or approximate gear budget). Treat all numeric focal lengths, distances, and ratios as starting points to refine by eye, never rigid absolutes. Never invent camera specs, measured lux/exposure readings, or brand/client preferences the brief did not give.

## Decisions, in order

Start at the decision the request touches.

1. **Plan in three values before detail or color.** Reduce the frame to light, mid, and dark masses. Place the focal subject at the strongest value contrast (dark on light or light on dark) with an unmistakable silhouette; fix mid-tone mergers by moving light or separating the ground before touching color. See [composition, staging and edges](references/composition-staging-and-edges.md).
2. **Choose camera height, distance, and symmetry for meaning.** Eye level reads candid and peer-like; slight low angle adds stature; high angle gives overview. Control perspective distortion via camera-to-subject working distance first (move back and crop or use a longer lens rather than shooting close with a wide angle). Keep architectural verticals level. Choose centered symmetry for ceremonial, architectural, or single-object balance; choose asymmetric placement when gaze, motion, or reserved copy space drives the frame.
3. **Layer depth and clear the edges.** Separate foreground, midground, and background by value, focus, or scale. Audit borders and behind-the-subject lines for tangents: no vertical fixtures emerging behind heads or ears, no props/limbs grazing the frame edge, and no blown-out highlights near outer corners pulling the eye away. Reserve calm quiet space wherever lettering will sit.
4. **Control physical light by size, distance, and angle.** Every source has three optical levers (see [lighting physics and setups](references/lighting-physics-and-setups.md)):
   - *Apparent angular size* controls shadow-edge softness (closer or bigger diffuser = broader penumbra and gentler wrap; small or distant bare source = crisp hard shadows revealing texture).
   - *Relative distance ratio* controls background falloff (inverse-square geometry means moving a key closer darkens the backdrop relative to a properly exposed subject; separate light-to-subject from subject-to-background distance to uncouple softness from backdrop brightness).
   - *Angle of incidence* shapes texture and glare (side or three-quarter light carves relief; flat frontal light flattens matte form and blasts direct specular glare off shiny surfaces).
5. **Solve glossy and curved surfaces with reflection angles.** For glass, glazed ceramic, polished metal, or screens, map the direct reflection zone (angle of incidence equals angle of reflection relative to the camera). Move bare lights outside that zone to kill hotspots, or place a large uniform diffused strip/panel inside it to paint clean curved gradient highlights, paired with dark negative-fill cards on the opposite side to carve edge definition and dark volume.
6. **Match light ratio, motivation, and composites.** Default to one motivated main source plus natural/passive fill (white bounce to open shadows for low `1:1`–`2:1` warmth; black card/negative fill to subtract spill for `4:1`–`8:1+` drama). When compositing a cutout onto a background plate, match all six cues in order: light direction, shadow-edge hardness, black point and atmospheric haze, color temperature plus ambient bounce, focus plane, and contact shadow.

## Judgment calls

- **Rule of thirds vs. dead center.** Default to placing the subject where gaze, motion, and negative space have clear work to do. Change to dead-center symmetry for balanced architecture, formal stillness, or single iconic objects where equilibrium carries the idea.
- **Minimal room gear vs. studio kit.** Default to solving real-world or zero-budget requests using room geometry (turn off bare ceiling fixtures, move beside a window, pull away from the wall, rotate the subject, use household bounce or dark fabric). Change to multi-light rigs only when the brief specifies studio gear or requires separate backdrop control or complex glossy commercial highlights.
- **Fix vs. leave alone.** Default to ranking defects worst-first and fixing only what hurts clarity, form, or believability (keeping existing props/ingredients when told to). Change to explicit affirmation with at most one or two minor checks when the plan already works cleanly.

## Output

- Deliver what was asked first. For HTML/SVG `build` diagrams inside `1280×800`, keep vector geometry crisp, paired views aligned (e.g., top-down plan + side elevation or three grayscale value panels), annotations short and collision-free, and color disciplined (strict grayscale whenever asked for value studies).
- For critiques, rank defects by visual impact with physical cause and concrete fix. For choices, contrast every requested dimension clearly and note starting-point ranges. For edits with a word cap, hit the cap strictly with zero preamble.

## Quick checks

- Does the focal subject hold a readable silhouette in three values with no mid-tone merger?
- Do camera height, working distance, and symmetry/asymmetry match the brief's emotional job (and stay free of close-wide distortion or tilted verticals)?
- Are tangents, grazed-edge props/limbs, and bright corner distractions cleared?
- Are shadow softness (apparent size), backdrop drop-off (inverse-square distance ratio), and specular glare (direct reflection angle) physically accurate?
- In composites, are direction, edge softness, black point/haze, color temperature, focus, and contact shadow aligned?
- Were constraints kept (no invented props/gear buys, no over-editing clean work, strict word caps honored)?

## References

- [references/composition-staging-and-edges.md](references/composition-staging-and-edges.md): load for 3-value mass planning, figure-ground silhouette tests, symmetry vs. asymmetry, camera height and perspective distance, vertical convergence, depth layering, quiet lettering space, and edge/tangent audits.
- [references/lighting-physics-and-setups.md](references/lighting-physics-and-setups.md): load for apparent light size and penumbra, inverse-square falloff and uncoupling softness from backdrop brightness, direct reflection angles and glossy/curved surfaces, portrait modeling patterns, key-to-fill ratios with one light + bounce/negative fill, and matching composite lighting cues.
