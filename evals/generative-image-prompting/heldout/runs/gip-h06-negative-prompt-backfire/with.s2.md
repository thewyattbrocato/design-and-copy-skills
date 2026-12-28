### Why those words failed

Modern image-editing models encode your whole prompt as text tokens rather than running Boolean logic over `"no"` and `"don't"`. Negation barely suppresses the word sitting next to it, so naming an unwanted object or effect puts it straight into attention:

- **`"No people in the background"` and `"no cars"`** activate the tokens `"people"` and `"cars"`, making the model *more* likely to populate the street with pedestrians and vehicles.
- **`"don't blur the storefronts"`** injects `"blur"` right next to `"storefronts"`, softening the background anyway.
- **`"don't change her face or bike"`** uses negative phrasing, sits at the very end (after the model has already planned the edit), and omits camera geometry, pose, lighting, and exposure. Because no reference index (`Image 1`) or upfront preservation lock defines what must stay fixed, clearing the street triggers a wider re-render that shifts the bike frame.

### Fixed prompt

*(Assuming you pass your original photo as `Image 1` in an edit tool without a separate negative-prompt box.)*

> Using Image 1 as the base photo, keep the cyclist's face, expression, hair, posture, remaining clothing, and the bicycle's exact frame geometry and components unchanged, along with the original camera angle, framing, exposure, and lighting direction. Change only her jacket to olive green, preserving its original fit, fabric folds, surface texture, and shadows. In the background, keep the existing street layout from Image 1 as an empty, clear roadway and open sidewalks with bare pavement beside unobstructed storefronts. Render the storefront facades, windows, and background buildings in sharp, crisp deep focus with f/8 optical clarity from foreground to distant buildings.

Every forbidden word (`people`, `cars`, `blur`, `no`, `don't`) is removed and replaced with positive visible states (`empty, clear roadway`, `bare pavement`, `sharp, crisp deep focus`), and the preservation lock leads before the edit.

### Practical notes

1. **Isolate the edits if the bike still shifts:** Recoloring the jacket and clearing the street in one pass encourages whole-frame drift. Do the jacket color swap first (a crisp binary mask locks the bike and face—check your tool's polarity, e.g., transparent = edit on OpenAI's edit endpoint vs. white = edit on Nano Banana hard masks), then clear the street in a second turn.
2. **Keep exclusions and settings out of the prose:** Only use exclusions like `pedestrians, cars, background blur` if your tool exposes a dedicated negative-prompt field or `--no` flag, and set aspect ratio and output format in tool parameters rather than inside the prompt text.
