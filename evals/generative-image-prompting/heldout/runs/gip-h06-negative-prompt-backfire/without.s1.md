### Why "no" and "don't" prompts backfire

Image-editing models don't process negation the way a human editor does. Four things stacked against your prompt:

1. **Mentioning an object summons it.** Text conditioning and attention layers respond strongly to concrete nouns and visual concepts (`people`, `cars`, `blur`). Weak modifiers like `no` and `don't` don't reliably suppress them—so listing `people` and `cars` in a single instruction stream actually raises the odds the model paints them in.
2. **There's no separate negative channel.** Unless your tool has a dedicated Negative Prompt field (used for Classifier-Free Guidance subtraction), everything sits in one positive instruction. Putting exclusions in the main prompt puts those exact concepts *inside* what the model conditions on.
3. **"Street portrait" biases the model toward bokeh.** Saying `don't blur the storefronts` introduces the concept of blur while fighting a strong prior: photos described as portraits usually have soft, shallow-depth-of-field backgrounds. You have to explicitly specify *deep focus and sharp detail* to override it.
4. **Broad edits cause structural drift.** Asking the model to clear the street, hold sharpness, and recolor clothing in one pass forces it to regenerate a large share of the canvas. Naming `face` and `bike` alongside `change` also draws extra denoising attention to fine geometry—which is why thin tubes like bicycle frames warp and drift.

---

### Fixed prompts

#### If the street actually needs clearing (single-pass)
Describe only what **should** appear and stay sharp—zero `no`, `don't`, `people`, `cars`, or `blur`:

```text
Recolor only the cyclist's jacket to matte olive green, keeping the original fabric texture, folds, details, and natural lighting. Show an empty, deserted sidewalk and a completely open, vacant asphalt street. Keep every storefront facade, window, and sign in crisp, sharp, edge-to-edge focus with deep depth of field matching the original photo. Keep the cyclist's face, hair, expression, pose, and the exact bicycle frame geometry, wheels, spokes, and handlebars identical to the original image.
```

#### If the street was already empty and sharp (defensive phrasing only)
Don't mention the background clutter or sharpness at all—every extra constraint gives the model a reason to repaint pixels it didn't need to touch:

```text
Recolor only the cyclist's jacket to matte olive green, keeping the original fabric texture, folds, details, and natural lighting. Keep the cyclist, the entire bicycle, and the entire street background identical to the original image.
```

---

### Quick translation guide

| Avoid (negative framing) | Write instead (desired visual state) |
| :--- | :--- |
| `No people in the background` | `An empty, deserted sidewalk` |
| `No cars` | `A completely open, vacant asphalt street` |
| `Don't blur the storefronts` | `Storefronts in crisp, sharp focus with deep depth of field` |
| `Don't change her face or bike` | `Keep her face and exact bicycle frame geometry identical to the original` |

### Three habits that keep geometry intact

- **Split big edits into two passes:** First clear the street/sidewalk, inspect the result, then recolor the jacket in a second edit. Fewer simultaneous instructions means less drift.
- **Mask when you can:** If your editor supports inpainting or brushing a selection, paint *only* over the jacket for the color change. Masked edits physically lock the face, bike frame, and storefront pixels.
- **Use the dedicated Negative Prompt field if available:** Put bare nouns there (`pedestrians, cars, traffic, blur, bokeh, shallow depth of field`) instead of putting `no`/`don't` sentences in the main prompt.
