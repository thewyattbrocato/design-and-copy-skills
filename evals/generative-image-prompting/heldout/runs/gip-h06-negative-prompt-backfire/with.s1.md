### Why that prompt failed

- **`"No people in the background"` and `"no cars"` summoned them.** Many modern image models have no true negation inside the main prompt—they bind `"no"` weakly while strongly activating the nouns `people` and `cars`. Naming pedestrians and vehicles makes the model more likely to paint them in.
- **`"don't blur the storefronts"` activated `blur`.** Describing what to prevent still introduces the unwanted visual state (`blur`). Combined with the `"street portrait"` framing—which biases models toward shallow depth of field—the background softened anyway.
- **`"don't change her face or bike"` came too late and left too much unlocked.** Putting preservation last lowers its priority in front-to-back parsing, and omitting pose, camera angle, framing, exposure, and lighting gave the model room to redraw the bike frame when recoloring the jacket.
- **Too much global freedom in one pass.** Mixing a garment recolor with street cleanup in an unmasked prompt encourages the model to regenerate the whole scene rather than applying localized edits.

### Fixed prompt

*Assumption: single-image photo edit in a modern model without a separate negative-prompt field, intending to keep the street clear of existing background people and vehicles.*

```text
Using Image 1 as the base photograph, preserve the cyclist's exact face, expression, hair, pose, and remaining clothing, as well as the exact bicycle frame geometry, handlebars, wheels, and components. Keep the camera angle, framing, perspective, exposure, existing lighting, and shadow direction unchanged. Make two targeted edits only: recolor her jacket to olive green while keeping its original cut, seams, folds, and fabric texture; and turn the background street and sidewalks into an empty open roadway and unoccupied sidewalks in front of the existing storefronts. Maintain sharp, crisp deep focus across the entire frame—equivalent to f/8–f/11—so all storefronts, windows, signage, and architectural details stay cleanly defined.
```

### Two practical notes

- **Use tool settings and negative fields separately:** Match the source photo's aspect ratio in your editor's settings rather than inside the prompt. If your tool has a dedicated negative-prompt field or `--no` flag, place exclusions (`pedestrians, cars, bokeh, background blur`) there—never in the main prompt.
- **Split or mask if the bike still shifts:** Apply the jacket recolor in turn one, then clear the street in turn two once the geometry holds—or pair a crisp binary mask over only the jacket and background (check polarity first: transparent = edit on alpha-mask APIs, white = edit on hard brightness masks) so the face and bike pixels are protected directly.
