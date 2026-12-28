### Why "no" and "don't" fail in image edits

1. **Negation still activates the concept (the "pink elephant" effect).**
   Image models map words to visual features through text encoders and attention layers. Phrases like *"no people"*, *"no cars"*, and *"don't blur"* still push the visual concepts **people**, **cars**, and **blur** into the prompt representation. Models are much better at rendering what you name than subtracting it—especially when several negations are stacked together.
   *(Even newer instruction-following / multimodal editors handle single negations better than older CLIP-based diffusion models, but still leak unwanted concepts when you pile on multiple constraints.)*

2. **Naming an area pulls it into the edit.**
   Every noun you mention draws attention—and often regeneration—to that region. Saying *"don't change her face or bike"* tells the model to pay attention to the face and bike while resampling, which invites subtle geometry drift (like a shifted bike frame).

3. **Competing constraints dilute the main edit.**
   Combining a color change, object removal, sharpness constraint, and preservation rules into one pass spreads the edit across the whole frame. The model compromises, which often triggers common photo-editing priors like "street portrait = soft blurred background."

4. **Positive prompts aren't negative prompt fields.**
   In CFG-based pipelines, true suppression happens in a separate **Negative Prompt** field (or via a pixel mask), not by putting *"no"* inside the main instruction.

---

### How to fix the prompt

Flip each negation into **what you want to see**, and drop any mention of things you aren't trying to change.

#### Case 1: The photo is already clean — you only want to recolor the jacket
Don't mention people, cars, or blur at all:
> `Change the cyclist's jacket to matte olive green, keeping the existing folds, texture, stitching, and lighting. Keep everything else in the image exactly the same, including her face, the bike, and the sharp storefronts in the background.`

#### Case 2: The background actually has people/cars you want removed
Describe the empty state positively, and describe sharpness directly:
> `Recolor the cyclist's jacket to matte olive green with matching natural lighting and fabric texture. Replace background pedestrians and cars with an empty, quiet street and clear roadway. Keep the storefronts in sharp, crisp focus with deep depth of field. Preserve the cyclist's face, pose, expression, and exact bicycle frame geometry unchanged.`

#### Better yet: split it into two passes
1. **Pass 1 (jacket only):** `Change her jacket to olive green while keeping the exact folds, lighting, and everything else in the photo unchanged.`
2. **Pass 2 (cleanup only):** `Remove background pedestrians and cars, revealing empty pavement and roadway. Keep the storefronts in sharp focus and match the existing lighting.`

Splitting complex edits into single-purpose steps sharply reduces bike-frame drift and accidental softening.

---

### Tool-level fixes (even more reliable than wording)
- **Use an inpainting/edit mask:** Brush over *only* the jacket. That guarantees her face, bike frame, and storefront sharpness remain pixel-for-pixel identical.
- **Move exclusions to the Negative Prompt field** (if your tool has one): `extra people, pedestrians, crowd, cars, traffic, background blur, bokeh, shallow depth of field`.
- **Keep the edit strength moderate** when doing recolors so the model modifies hue/tone instead of regenerating geometry.

### Rule of thumb
> State **one** positive change, describe empty/sharp states by what is **there** (not what's missing), and use a mask—not prose—to lock down parts you don't want touched.
