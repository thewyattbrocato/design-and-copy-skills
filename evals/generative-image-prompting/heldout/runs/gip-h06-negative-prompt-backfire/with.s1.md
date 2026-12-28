### Why the original prompt failed

Modern image-edit models read prompt prose sequentially as a description of *what is visible* in the output frame, rather than treating inline `"no"` and `"don't"` phrases as hard exclusion rules. Many models have no negative-prompt parser in the main prompt box at all, so negations backfire in three specific ways here:

- **`"No people in the background"` and `"no cars"`** put the nouns *people* and *cars* directly into the model's attention, summoning pedestrians and street cues instead of an empty road.
- **`"don't blur the storefronts"`** injects the concept *blur* rather than describing sharpness—and `"portrait"`/edit passes naturally drift toward shallow depth of field unless deep focus is explicitly stated as a positive visual cue.
- **Omitting an upfront preservation contract and writing `"don't change her face or bike"` last** puts the change before the lock, leaves framing, camera angle, pose, lighting, and exposure unanchored, and relies on negation instead of positively locking the base image. That gives the model latitude to subtly redraw the bike geometry and background.

*Assumption: single-image photographic edit matching the source image's aspect ratio, with no separate negative-prompt box assumed.*

### Fixed prompt

> Using Image 1 as the base photo, keep the cyclist's face, expression, hair, posture, remaining clothing, and exact bicycle frame geometry, handlebars, wheels, and position completely unchanged. Preserve the original camera angle, framing, exposure, shadow direction, and existing lighting exactly as captured.
>
> Recolor only her jacket to olive green, keeping its exact cut, seams, folds, fabric texture, and natural shading consistent with the original photo.
>
> The background shows the original storefront facades, windows, and street architecture along an empty roadway and clear, open sidewalks stretching behind her. Keep the storefronts crisp and sharply in focus from foreground to background with deep depth of field (`f/8` look).

Every unwanted concept (`people`, `cars`, `blur`, `"no"`, `"don't"`) is removed from the prose and replaced by the positive visible state you actually want, while the preservation contract leads before the edit.

### Two practical notes

1. **Use separate tool fields for exclusions and format.** Keep aspect ratio/output format in API or UI settings, and only put exclusions like `pedestrians, crowds, cars, parked vehicles, motion blur, shallow depth of field` inside a dedicated negative-prompt field (or `--no` flag) if your generator provides one.
2. **Mask and split edits if geometry still shifts.** If the source photo is busy or the bike frame keeps drifting, do this in two crisp binary-masked passes instead of one unmasked prompt: first mask only the jacket for the recolor, then mask the background roadway/sidewalks to clear them (check mask polarity—alpha transparent = edit on endpoints like OpenAI, white = edit on hard masks like Nano Banana).
