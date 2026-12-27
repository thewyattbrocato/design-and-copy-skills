### Why "no" and "don't" prompts backfire

Image-editing models don't process logical negation the way humans (or chat LLMs reading instructions) do. In your prompt, five competing rules worked against you:

1. **You activated the exact concepts you wanted gone ("pink elephant" effect).** Text encoders and cross-attention layers latch onto nouns and adjectives—*people*, *blur*, *cars*—much more strongly than the words *no* and *don't*. Writing `"no people"` and `"don't blur"` injects those visual concepts into the prompt with weak suppression, which is why pedestrians showed up and the background softened.
2. **Negation leaves a visual vacuum.** Telling the model what *not* to draw doesn't tell it what should occupy those pixels. In a "street portrait," the model's default training prior fills open space with pedestrians, traffic, and portrait bokeh (background blur).
3. **Training data describes what's present, not what's absent.** Models are overwhelmingly trained on captions describing visible content (*"empty sidewalk, sharp brick storefronts"*), not checklists of missing objects, so affirmative descriptions get much stronger adherence.
4. **Edit sprawl pulled attention onto the bike.** Bundling five separate directives—recolor, two removals, focus control, and two preservation checks—makes the model more likely to re-render the whole scene instead of making a localized edit. Mentioning `"bike"` puts thin, rigid geometry (tubes, spokes, fork angles) under active re-generation, which is why the frame shifted.

---

### Translate each constraint into what *should* be there

| Original (negative) | Rewrite (positive target) |
| :--- | :--- |
| `No people in the background` | `The sidewalks and crosswalks are completely empty.` |
| `no cars` | `The asphalt street is completely empty, showing only open pavement and lane markings.` |
| `don't blur the storefronts` | `Keep all storefronts, signage, and window details crisp and in sharp focus with deep depth of field.` |
| `don't change her face or bike` | `Preserve her exact face, hair, pose, and the exact bicycle frame geometry and wheels from the original photo.` *(Better yet: omit extra subjects if you aren't editing them—see below.)* |

---

### Fixed prompts you can paste

#### Option 1: Single-pass rewrite (all in one prompt)
Use this if your editor doesn't support masking or you want to try one pass first:

> `Change only the color of the cyclist's jacket to olive green, matching the original fabric texture, folds, seams, and lighting. The asphalt street and sidewalks are completely empty, showing only open pavement. Render the entire scene with deep depth of field so all storefronts, awnings, signage, and window details are crisp and in sharp focus. Preserve the original photo's exact composition, the cyclist's face, expression, hair, and pose, and the exact bicycle frame geometry, handlebars, and wheels.`

#### Option 2: Two-pass edit (most reliable for protecting the bike frame)
Splitting unrelated edits prevents the model from re-synthesizing the whole photo at once:

- **Pass 1 (jacket only):**
  > `Change only the color of the cyclist's jacket to olive green, matching the existing fabric texture, folds, shadows, and lighting. Leave everything else in the photo completely unchanged.`
- **Pass 2 (only if the original photo already has people/cars you want removed):**
  > `Fill the background roadway and sidewalks with empty, open asphalt and clear concrete pavement. Keep every storefront, window, and sign crisp and in sharp focus from edge to edge.`

*(If those people and cars were only mentioned defensively because you didn't want the model to invent them, skip Pass 2 completely—naming them triggers them.)*

---

### Two extra tools that beat wording alone

- **Use a mask / inpainting brush if your tool has one.** Brush only over the jacket for Pass 1 (and only over existing pedestrians/cars for Pass 2). Hard pixel masking is the most reliable way to keep rigid details like bike frames, spokes, faces, and storefront text from drifting.
- **Put exclusions in the dedicated Negative Prompt field (if available).** Unlike the main prompt, a separate negative-prompt field actively steers sampling *away* from those tokens:
  `pedestrians, crowd, people in background, cars, traffic, blur, bokeh, shallow depth of field, altered bike frame, distorted bicycle`
  If your editor only has a single instruction box, stick to positive descriptions only.
