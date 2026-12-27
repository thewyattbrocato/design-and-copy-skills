# Edit contracts and region specs

Load this reference when drafting or reviewing an AI image-edit specification, building a numbered region map, or wording prompts for swaps, removals, text replacements, outpainting, or relighting.

## Separating deltas from locked invariants

When building or auditing a formal edit spec, cover three things cleanly (adapt formatting to the user's pipeline—plain checklist or structured manifest if requested):

1. **Target change:** One exact delta per item ("Replace the matte red ceramic mug on the wooden table with a clear ribbed glass tumbler holding iced coffee").
2. **Locked invariants:** Name every high-risk feature that must stay identical to the source plate:
   - *Subject & identity:* facial geometry, eye gaze, skin pores/freckles, hair silhouette, body posture.
   - *Product & brand integrity:* packaging proportions, printed label wording, fine stitching, metallic/matte finish.
   - *Scene physics & camera:* camera angle, depth-of-field falloff, key-light direction, shadow softness, specular highlights, and surface reflections.
   - *Untouched zones:* background objects, repeating textures, straight architectural lines, original framing.
3. **Nearby failure risks:** Call out the specific adjacent element most likely to mutate (for example, window reflections behind the subject, or an adjacent bottle label).

## Numbered region mapping

When an image contains two or more similar subjects, crowded foreground/background layers, or more than two requested edits, replace relative phrases ("the bottle on the side", "fix the left part") with numbered anchors:

- `Region 1` — [object + frame position + visual anchor, e.g., "tall glass bottle on the far left of the marble counter"]: [exact edit].
- `Region 2` — [object + visual anchor]: [exact edit].
- `Locked` — Everything outside Regions 1 and 2, naming nearby overlap risks explicitly.

Keep one operation per region entry. If a global geometry or lighting shift (like aspect expansion or backdrop brightening) overlaps local edits, run and lock the global base plate first, then apply local region edits against that locked plate.

## Prompt syntax by tool mode and edit type

Match prompt phrasing to how the editing tool works:

- **Masked inpaint / generative fill tools:** Describe only what belongs *inside* the masked region, matching local light direction, lens blur, and grain—do not re-describe the whole scene inside a masked-fill prompt, which often causes the model to hallucinate miniature duplicates inside the mask. Phrase removals positively as the underlying surface ("continuous sunlit concrete matching neighboring grain"), never as negative exclusions ("no person", "remove object"), which often cause the model to draw the named object back.
- **Instruction-based full-frame editors:** State the exact target delta *and* explicit preservation clauses in natural language.

Operation patterns:

- **Attribute or material swap:**
  `Change [specific object and location] from [current attribute] to [new material/color/finish], matching the existing [light direction] and [surface folds/creases]. Keep [face, pose, hands, adjacent labels, and background] identical to the original.`
- **Object removal and background reconstruction:**
  `Remove [specific object] and its [cast shadow / reflection on surface] in [location]. Reconstruct the hidden [background texture/perspective lines] to match neighboring grain and lighting. Keep [all remaining subjects and framing] unchanged.`
- **In-scene and curved-packaging text replacement (when deterministic overlay is impossible):**
  - *Instruction editor:* `Replace only the printed text "[old text]" on [surface/packaging] with "[new text]", matching the original font weight, baseline curvature, cylindrical/fold warp, ink texture, and any overlying specular glare. Keep surrounding graphics, logos, and background identical.`
  - *Why diffusion fails on small/glossy labels:* Diffusion synthesizes pixels from noise rather than typesetting, and flat overlays look pasted on curved or glossy packs. If 2–3 passes fail, clean a blank label plate first, warp real vector typography to match the package curvature, and preserve/re-apply the original surface shading and glossy highlight layer (Screen/Multiply) on top.
- **Aspect-ratio expansion (outpainting):**
  - *Instruction / canvas layout:* Specify asymmetric vs symmetric margin expansion based on where UI copy or focal negative space belongs, keeping the subject inside crop-safe bounds.
  - *Instruction editor:* `Extend the canvas from [source aspect] to [target aspect] by expanding [direction(s)], continuing the [surface plane, perspective vanishing lines, lighting gradient, and shallow depth-of-field falloff] smoothly without repeating vignettes or adding props. Keep the entire original composition, subject scale, and colors identical.`
  - *Masked fill:* Mask slightly overlapping the original frame boundary so gradient transitions blend monotonically, prompt only for the continuing background surface and falloff, work in 16-bit if smooth sweeps risk banding, and composite the untouched high-res original center back on top if the tool resampled it.
- **Portrait or product relighting:**
  `Relight [subject] with [key light direction, softness, and color temperature] and update cast shadows, ambient bounce color, eye catchlights, and glossy/glasses specular reflections across [surfaces] to match that new light source. Preserve [exact facial structure, natural skin pores, hair strands, garment weave, and background layout] without smoothing skin.`

## Deterministic vs generative pre-check

Verify the change truly needs generative pixels before writing any AI prompt:
- **DOM / HTML / SVG text or layout fixes:** Edit source markup/vector directly to preserve crisp vector curves, accessibility semantics, and text flow.
- **Exact brand logos, packaging labels, or badges:** Composite verified vector/PNG artwork (warped to surface geometry with matched shading/glare) over a cleaned plate rather than letting diffusion redraw letterforms.
- **Pure exposure, white balance, dust spot, or crop:** Use non-destructive adjustments or standard healing/crop tools instead of full-frame resampling.
