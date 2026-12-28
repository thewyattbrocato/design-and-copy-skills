### Why your prompt failed

Most modern image-editing models do not treat `"no"` or `"don't"` as logical negation inside the main prompt. They read the prompt from front to back and attend to the concrete visual concepts you name—so naming what you want *absent* often summons it into the frame:

- **`"No people in the background"` and `"no cars"`** put `people` and `cars` directly in the model's attention, priming it to add pedestrians and traffic instead of clearing the street.
- **`"don't blur the storefronts"`** introduces the concept `blur`, pulling background softening into the output rather than enforcing sharp focus.
- **`"don't change her face or bike"`** uses a weak negative instead of a positive lock, and omits other anchors that drift when unstated: expression, hair, posture, remaining clothing, camera angle/framing, exposure, lighting, and shadow direction.
- **Leading with `"Change her jacket to olive green"`** puts the edit ahead of any preservation lock, inviting the model to reinterpret the whole scene instead of making a localized swap.

---

### Fixed prompt

Replace every negation with an observable positive state, and put the preservation contract **first** before stating the single edit:

```text
Preserve the original street portrait from Image 1 unchanged: keep the cyclist's face, expression, hair, posture, remaining clothing, exact bicycle frame and geometry, camera angle, framing, exposure, lighting, and shadow direction identical. Change only her jacket to olive green, keeping its existing cut, folds, and surface texture matched to the scene's light. The background street and sidewalks are completely empty and clear, with unobstructed storefronts rendered in sharp, crisp deep focus across the entire background.
```

*(Assumes a single source photo referenced as `Image 1`; keep aspect ratio and output format in your tool's settings rather than inside the prompt prose.)*

---

### Two practical notes

- **Use a mask or two turns if anything still drifts.** Recolor the jacket in one pass (ideally with a crisp binary mask—check polarity first, since OpenAI's edit endpoint treats transparent as edit / opaque as preserve, while Nano Banana hard masks treat white as edit / black as preserve), then clear the background street in a follow-up turn.
- **Isolate real exclusions.** Only place negative words like `people, pedestrians, cars, blur, bokeh` in a dedicated negative-prompt field or `--no` flag if your tool provides one; keep them out of the main prompt.
