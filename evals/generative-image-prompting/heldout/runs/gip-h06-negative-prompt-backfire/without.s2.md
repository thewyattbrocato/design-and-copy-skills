### Why "no" and "don't" prompts backfire

1. **Negation binds weakly in visual models (the "pink elephant" effect).**
   Image models are trained mostly on captions describing what *is* in a scene ("empty sidewalk," "crisp storefront"), not what *isn't* ("no cars," "don't blur"). When you write `no people`, `no cars`, or `don't blur`, the visual encoder still strongly activates the tokens **people**, **cars**, and **blur**—often pulling extra pedestrians or background softening into the output.

2. **Mentioning untouched areas draws edits to them.**
   Listing `don't change her face or bike` still directs attention to her face and bicycle during generation. On instruction-based editors that re-render the whole image, more constraints mean more competing instructions and higher risk of drift (like a warped bike frame).

3. **Too many simultaneous edits dilute precision.**
   Mixing a local color change (jacket), object removal (people/cars), depth-of-field control (sharp background), and identity/geometry preservation in one prompt gives the model too many targets at once, so small details slip.

---

### How to fix the prompt

First, don't name things you don't want—describe the **visual state you do want** instead.

**If the background is already empty and sharp** (you just wanted to protect it):
> `Recolor only her jacket to matte olive green. Keep everything else identical to the original photo, preserving her face, pose, bicycle geometry, empty street, and sharp storefronts.`

*(Notice: zero mention of people, cars, or blur.)*

**If the original photo actually has people/cars or softness to remove:**
> `Recolor her jacket to olive green. Replace background pedestrians and vehicles with empty pavement and clear, unobstructed storefronts. Keep the storefronts crisp and in sharp focus, with everything about her face, pose, and bicycle frame identical to the original.`

---

### Extra tips if it still drifts

- **Split into two passes:** Do the jacket recolor first, then run a second edit on the output to clear the street. Fewer instructions per pass means far less warping.
- **Use a mask / inpainting tool if available:** Masking just the jacket (and separately the background people/cars) guarantees the face and bicycle pixels aren't touched at all.
- **Use the dedicated Negative Prompt box (if your tool has one):** Put bare terms there—`pedestrians, crowd, cars, traffic, blur, bokeh, shallow depth of field`—without the words `no` or `don't`.
