### Why "no" and "don't" prompts backfire

Image-editing models don't process negation the way a human editor does. Three things happen with a prompt like yours:

1. **Mentioned concepts still get activated.** Most image models rely on text encoders and training data built primarily from *affirmative* captions—descriptions of what *is* visible in a photo, not what's absent. Words like `people`, `cars`, and `blur` strongly activate those visual concepts, while `no` and `don't` are weak modifiers that often get ignored or drowned out. Asking for *"no people, no cars"* literally puts pedestrians and vehicles into the model's attention map.
2. **Naming parts puts them back "in play."** Mentioning `her face`, `bike`, and `storefronts` draws the model's attention to those regions during generation. Instead of leaving them untouched, the model is more likely to re-render them slightly differently—which is how a bike frame shifts.
3. **Negative instructions don't fight the model's default priors.** A "street portrait" strongly biases models toward pedestrians, cars, and shallow-depth-of-field bokeh. Saying *"don't blur the storefronts"* tells the model *not* to follow that prior without giving it a clear positive visual target to aim for (like deep focus and crisp architectural detail). Also, asking to remove things from the street invites the model to re-synthesize the background pixels rather than copy them.

---

### How to fix the prompt

First, separate whether you're **only recoloring the jacket** or **also clearing the street**.

#### Option 1: If you only want to change the jacket (don't mention the background at all)
Stop listing things you don't want altered—keep the instruction tightly scoped:

> `Change only the color of the cyclist's jacket to olive green, preserving its original fabric texture, folds, and lighting. Keep everything else in the image exactly the same.`

If your editor lets you **mask/inpaint**, brush over only the jacket and prompt just `olive green jacket, matching original folds and lighting`. A mask physically locks the face, bike frame, and storefront sharpness so they can't drift.

#### Option 2: If you also want to remove existing people and cars
Rewrite every negation as a **positive description** of what should appear in its place:

| Original | Rewrite |
| :--- | :--- |
| `No people in the background` | `empty sidewalk and deserted street` |
| `no cars` | `clear, empty roadway` |
| `don't blur the storefronts` | `storefronts in crisp, sharp focus with deep depth of field and intact details` |
| `don't change her face or bike` | `keep the cyclist, her expression, and the bike frame identical` |

Even more reliable than cramming everything into one prompt is **splitting it into two passes**:

1. **Pass 1 (recolor):**
   > `Change only the color of the cyclist's jacket to olive green, preserving its texture, creases, and lighting. Keep everything else in the image exactly the same.`
2. **Pass 2 (clean up the street, using Pass 1's output):**
   > `Replace any pedestrians and cars in the background with empty pavement, bare sidewalk, and continuous storefronts. Render the background with deep depth of field so the storefronts stay in crisp, sharp focus matching the original detail. Leave the cyclist, her olive green jacket, and the bicycle untouched.`

*(If you have to do it in one shot, combine those sentences—just keep the positive phrasing and lead with the jacket change.)*

---

### Two extra settings that help if your tool exposes them
- **Dedicated negative-prompt box:** Only put `people, pedestrians, cars, bokeh, blurry background, shallow depth of field` inside a *separate* negative-prompt field (used for classifier-free guidance). That works completely differently from writing `"no"` inside a normal prompt.
- **Edit / denoising strength:** If your tool has a strength slider, lower it so the model preserves more of the original bike geometry and storefront sharpness.
