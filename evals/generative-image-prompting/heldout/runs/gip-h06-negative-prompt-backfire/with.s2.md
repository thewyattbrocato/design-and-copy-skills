### Why your prompt failed

Modern image models parse prompts as natural descriptions of what **should** appear in the frame, from front to back. Most have no negation logic inside the main prompt, so they attend straight to the nouns and verbs you mention:

- **`No people in the background` / `no cars`** — Naming `"people"` and `"cars"` activates those exact concepts and pulls extra pedestrians and traffic into the street.
- **`don't blur the storefronts`** — Mentioning `"blur"` pushes the model toward shallow, softened depth of field instead of crisp background focus.
- **`don't change her face or bike`** — Uses a negative verb rather than a positive preservation lock, and sits at the end after the edit instruction. It also **omits** camera angle, framing, lighting, exposure, posture, and jacket texture, leaving nearby geometry like the bike frame free to shift while the street re-renders.

---

### Rewritten prompt

*(Assumes you want the existing street cleared of traffic and pedestrians while matching the original photo's photographic style and framing; `Image 1` is your original street portrait.)*

```text
Keep the cyclist from Image 1 unchanged, preserving her exact face, expression, hair, posture, other clothing, and the exact geometry, finish, and details of her bicycle. Maintain the original camera angle, framing, exposure, lighting direction, color temperature, and shadows. Recolor only her jacket to olive green, retaining its original fabric texture, folds, seams, and natural shading. Show the street behind her as an empty roadway with open sidewalks lined by the existing storefronts, keeping sharp focus from the cyclist in the foreground through the storefront facades and windows in the background.
```

---

### Two quick notes

1. **Split the edit or use a mask if the bike still drifts:** Recoloring the jacket and clearing the street are two separate changes; run them in two passes or supply a crisp binary mask (transparent = edit for alpha-based APIs like OpenAI; white = edit for brightness-based tools like Nano Banana) so bike pixels stay untouched.
2. **Separate parameters and exclusions:** Keep aspect ratio and output format in the tool settings rather than inside the prompt, and only put bare exclusion nouns (`pedestrians, cars, bokeh`) in a dedicated negative-prompt field or `--no` flag if your generator supports one.
