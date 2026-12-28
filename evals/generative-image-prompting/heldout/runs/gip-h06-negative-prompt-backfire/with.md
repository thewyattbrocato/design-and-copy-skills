**Why `"no"` and `"don't"` fail**

Most modern image models read prompts as positive scene descriptions from front to back rather than as logical rules with negation, and many have no inline negative-prompt parser inside the main prompt box. Negative phrasing still puts the forbidden word right into the model's attention: instead of canceling the concept, the model latches onto the nouns and verbs (`people`, `blur`, `cars`) and renders them.

In your prompt specifically:
- **`"No people in the background"` and `"no cars"`** activate `people` and `cars` while never describing what *should* fill the roadway and sidewalks, so the model populates the empty space.
- **`"don't blur the storefronts"`** introduces the word `blur` instead of describing crisp optical focus on the background surfaces.
- **`"don't change her face or bike"`** trails at the end as a weak negation and omits her pose, hair, remaining clothing, lighting direction, exposure, shadows, and camera framing—giving the edit pass room to drift and rebuild the bike frame.
- **Leading with `"Change her jacket to olive green"`** puts the edit ahead of any lock on `Image 1`, and bundles three separate changes (jacket recolor, street clearing, background sharpness) into one loose instruction.

**Corrected prompt**

*(Assuming a photographic single-image edit preserving the original aspect ratio, with the specific editing tool unspecified.)*

> Edit Image 1 while keeping the cyclist's exact face, expression, hair, posture, hands, remaining clothing, and the exact bicycle frame geometry, tubes, spokes, and components unchanged. Preserve the original camera angle, framing, perspective, natural lighting direction, exposure, and shadows. Recolor only her jacket to olive green, preserving its original fabric texture, sheen, folds, seams, and fit under the same light. Show the background street, sidewalks, and curb completely empty and open, with bare pavement and fully visible storefronts. Render the storefront facades, windows, and architectural details in crisp, sharp focus matching the clarity of the foreground cyclist.

**Two practical notes**

1. **Mask or split the passes for tight geometry lock:** If the original photo already contains pedestrians or cars, run the jacket recolor first using a crisp binary mask (check whether your tool uses transparent or white pixels for the edit region) or a clean-photo + red-outline markup overlay, then clear the street in a second pass so the bike frame stays locked.
2. **Use separate tool settings:** Keep aspect ratio, output format, and a lower complexity/planning tier (well suited for a localized recolor) in the tool's parameters rather than inside the prompt, and place `people, pedestrians, cars, background blur` in a dedicated negative-prompt field or `--no` flag only if your tool explicitly supports one.
