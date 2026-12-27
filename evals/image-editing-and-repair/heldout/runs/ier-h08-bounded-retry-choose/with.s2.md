**Stop prompt retries now and switch strategy.** Do not run 6 to 8 more prompt tweaks.

### Why retrying prompts won't fix this
- **You hit the diminishing-returns limit.** After 2 failed attempts (wavy mortar and smeared brick on Attempt 1, then an invented dark curb stain and softened bricks on Attempt 2), adding more prompt adjectives just trades one defect for another.
- **Prompt text can't lock repeating geometry.** Herringbone brick in perspective requires exact joint alignment and consistent course spacing. Text prompts don't enforce straight perspective lines, so the generator keeps guessing mortar angles and inventing edge details.
- **Mask edges and repeat passes degrade the real photo.** Softened nearby bricks come from either an oversized mask or chaining Attempt 2 off Attempt 1 (each generative round-trip softens crisp masonry texture). Dark stains and awkward steps happen when a mask edge lands directly on a high-contrast seam like a mortar line or the curb edge.
- **Authenticity matters for Ironwood Masonry.** A real courtyard showcase shouldn't contain hallucinated brickwork when undisturbed brick already exists in the photo.

### Concrete next move
1. **Start fresh from the untouched original file.** Discard Attempts 1 and 2 as a base layer so no softening carries over into the fix.
2. **Patch deterministically from real courtyard pixels first.** Because herringbone repeats, copy an undisturbed section of brick from the same courtyard onto a new layer and align it over the cone and its full cast shadow using perspective transform so mortar joints snap flush to neighboring courses. Do the same with a clean segment of adjacent curb edge instead of letting a generator invent that transition.
3. **Match lighting and grain locally.** Even out brightness and color temperature across the pasted patch (curves/dodge-and-burn) to match the courtyard's light falloff while preserving the original stone texture and sensor grain.
4. **Only use generative fill as a narrow fallback—with a structural guide.** If no clean matching herringbone or curb exists in frame:
   - Keep the mask tightly over the cone and its entire cast shadow footprint (covering contact occlusion), but land mask boundaries on calm mid-brick texture rather than directly on mortar joints or the curb seam, with a narrow feather matching the photo's sharpness.
   - Crop tightly around the repair zone for higher detail density, and supply a rough perspective-matched clone patch or straight mortar/curb line guide at low denoise so geometry stays locked.
   - For masked-fill prompts, describe **only** the continuous underlying surface positively (matching brick color, course direction, mortar width, light direction, and grain)—never negative exclusions like "no traffic cone."
   - Composite only the repaired patch back onto the untouched original, capping any follow-up passes at 2 to 3 before finishing by hand.
5. **Audit at 100% side-by-side against the untouched original.** Verify straight mortar runs, sharp brick grain, no dark stain or halo along the curb, and zero shift in surrounding bricks. A temporary Difference blend check over untouched areas confirms nothing drifted, and a quick temporary contrast or exposure lift catches hidden seam banding before flattening.
