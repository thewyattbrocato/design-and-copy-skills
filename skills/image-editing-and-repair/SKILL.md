---
name: image-editing-and-repair
description: >-
  Use whenever an existing photograph, illustration, or generated raster image needs targeted changes or repair while
  keeping the rest of the frame intact, in any words - "swap the jacket color without changing her face", "remove this
  person and fill the floor cleanly", "replace the text on this sign", "expand this 1:1 product shot to 16:9", "relight
  this portrait without making skin look plastic", "fix an artifact from a previous pass", "our multi-step edits keep
  ruining the background". Covers choosing deterministic vs AI edits, the smallest-change edit ladder, full-frame
  protection contracts, numbered region maps, mask and seam rules, relighting and outpainting specs, and anti-drift
  master/layer branching. Not for net-new image generation from scratch, pure visual-artifact audits with no edits,
  multi-image series setup, vector logos and marks (brand-identity), UI screen restyling (generated-ui-restyle), CSS
  framing and crops (layout-structure), or legal and provenance clearance.
---

# Image editing and repair

Editing an existing image succeeds when only the requested target changes and every untouched pixel, shadow, texture, and identity stays anchored to the original. The default failures run both ways: pushing a crisp deterministic job (an HTML/SVG typo, a crop, a clean overlay) through generative resampling, or writing a loose edit prompt that mutates faces, breaks catchlights and reflections, warps labels, and softens the canvas across chained turns.

## Do not produce

- Generative raster inpainting for fixes that belong in deterministic code, vector files, or non-destructive overlays (HTML/SVG text, exact brand logos, simple crops, basic exposure balance).
- Vague edit instructions ("make the shirt nicer and clean up the background") without naming what changes and what stays locked.
- Sequential whole-canvas resampling across chained turns instead of branching from the clean base plate or isolating layers.
- Tight, unfeathered masks that clip cast shadows and reflections, or oversized masks that expose untouched faces and text to drift.
- Relighting or retouching plans that smooth out natural skin pores, hair strands, or fabric grain, or leave contradictory old catchlights and ambient color bounce behind.
- Unbounded "keep trying" loops after repeated failures on the same mask or prompt adjectives.
- Multi-heading boilerplate checklists, redundant assumption lines, or internal skill labels ("Rung 1", "Protection Contract") wrapped around a short polish, prompt edit, or already sound plan.

## When to use

- Planning, specifying, reviewing, or troubleshooting edits on an existing photo, render, or generated image: object/attribute swaps, removals, localized artifact repairs, in-scene text fixes, relighting, or aspect-ratio outpainting.
- Resolving multi-turn degradation where earlier edit passes warped faces, shifted color, or smeared untouched details.
- Disambiguating multi-part or vague edit requests across a busy frame.

## When not to use

- Net-new image creation from an empty brief or initial art direction: use the image-generation prompting workflow instead.
- Standalone visual defect auditing with no edit plan or repair requested: use a visual error audit instead.
- Planning identity or style consistency across a multi-image set from scratch: use a series-consistency workflow instead.
- Vector logos, wordmarks, and brand marks: `brand-identity`, if installed. Generic web-UI graphics that belong in HTML/CSS: `generated-ui-restyle`, if installed. Page-level aspect crops and CSS framing: `layout-structure`, if installed. Interface or brand color systems: `color-palette`, if installed.
- Legal rights, copyrightability, or disclosure policy (though flag when an edit must preserve embedded provenance metadata rather than stripping it silently).
- If an existing edit plan is already clear, scoped, and invariant-safe, say so plainly and suggest at most one focused refinement.

## When facts are missing

When the request already supplies the needed details, skip assumption notes completely. Only when a genuine gap changes the plan, infer the surface, fidelity, and risk, and state the assumption in one short line. Never invent pixel dimensions, focal lengths, file paths, or tool flags you were not given; use relative frame locations ("lower-left foreground") or bracketed placeholders (`[target text]`).

## Edit ladder and decisions

Pick the lightest approach that completes the edit cleanly without risking untouched pixels:

1. **Prefer deterministic non-AI edits first.** Default: fix web UI or SVG text in code (preserving accessibility, crisp vector edges, and layout flow), place exact brand marks via clean vector/PNG overlays, and handle pure crops, dust spots, or exposure balance with standard non-destructive tools. Move to generative AI only when new photographic pixels, lighting synthesis, or scene reconstruction are genuinely required.
2. **Separate what changes from what locks.** Before phrasing an AI edit, state the exact target change, the locked invariants (subject identity, skin pores, printed labels, camera framing, lighting direction, untouched background), and the most likely nearby failure risk. See [edit contracts and regions](references/edit-contracts-and-regions.md) when drafting or reviewing a full edit spec, mapping crowded targets, or wording curved-label, outpaint, or relighting prompts.
3. **Disambiguate crowded or multi-edit scenes.** When two or more similar objects exist or multiple edits are requested, number the target regions with concrete visual anchors rather than relative pronouns.
4. **Match mask geometry, lighting physics, and tool syntax.** Separate **masked-fill prompts** (describe only the new surface/fill positively, never "no [object]") from **instruction-based full-frame prompts** (state both delta and preservation locks). Include cast shadows, contact occlusion, and reflections inside removal masks; keep surface-swap masks tight. For relighting and glossy objects, update eye catchlights, glass/gloss reflections, and ambient bounce fill to match the new key light without smoothing skin texture. See [masks, layers, and drift](references/masks-layers-and-drift.md) when sizing masks, fixing seams, choosing RGBA layers vs clean-master branching, or capping retries.
5. **Prevent multi-turn drift by ordering and branching.** Never chain sequential whole-image resamples: consolidate independent edits into one pass, branch local edits from the untouched master plate (compositing changed regions back), or separate elements onto RGBA layers when moving, resizing, or replacing tangled backgrounds. When global geometry or lighting (such as aspect expansion or backdrop relighting) must change, lock that new clean base plate *first*—re-compositing the untouched high-res original center if outpainting resampled it—then branch local edits from it.
6. **Bound repairs and escalate craft, not prompt adjectives.** Default cap: 2 to 3 targeted attempts per region as a starting point. If small text, curved packaging, or seams still fail, stop re-rolling seeds and change the technique: crop tightly around the target for higher pixel density before compositing back, supply an edge/rough guide at lower denoise, or clean a blank plate and composite perspective/curvature-matched real typography beneath preserved specular highlights. Audit the result side-by-side at 100% against the locked base plate (using temporary Difference blend or exposure-lift checks on outpaint/seam areas).

## Judgment calls

- **Instruction delta vs masked inpaint vs RGBA layers.** Default: use a clean-master masked edit for static localized swaps/removals; switch to RGBA layer decomposition (with shadow/AO on a separate Multiply layer and edge color-spill defringing) when repositioning, scaling, or separating tangled hair/glass from a new backdrop—never add multi-layer overhead for a static color or spot fix.
- **Mask padding.** Default: include the object's shadow, reflection, and contact surface inside the mask for removals or replacements; keep masks tight to the contour for surface-only swaps so geometry stays fixed.
- **Already-sound edit plan.** Default: affirm what is already locked and offer at most one small, optional improvement; never rewrite a working brief into a multi-stage checklist.

## Output

- Match the exact deliverable asked for in plain language—no preamble, no generative-AI lecture, and no internal skill labels ("Rung 1", "Protection Contract").
- When asked to polish a prompt or answer a focused choice/layout question, keep the format tight and direct: return the improved prompt or clear recommendation with concrete pixel/compositing reasoning, without forcing an unwanted 6-section specification template onto a short reply.
- Honor any requested count or length cap strictly; add extra notes only when genuinely needed, at most two short lines.

## Quick checks

- Could a deterministic edit (DOM/SVG/crop/overlay/heal) solve this faster and cleaner?
- Does the answer match the requested deliverable format without unwanted template bloat?
- Are target deltas, locked invariants, and crowded targets explicit and unambiguous?
- Do prompts/masks match tool mode, lighting physics (shadows, catchlights, glossy reflections, bounce fill), and positive-fill phrasing?
- Are global passes ordered before local edits, using clean-master branching or RGBA layers instead of chained whole-frame resamples?
- Are retries capped (default 2–3) with concrete technical escalations and a 100% side-by-side check?

## References

- [references/edit-contracts-and-regions.md](references/edit-contracts-and-regions.md): load when writing or reviewing an AI edit specification, mapping multiple targets, or phrasing swaps, removals, curved-surface text fixes, outpainting, or relighting prompts.
- [references/masks-layers-and-drift.md](references/masks-layers-and-drift.md): load when sizing masks/feathering, diagnosing halos or vignette seams, deciding between RGBA layers vs clean-master branching, or escalating past failed retries.
