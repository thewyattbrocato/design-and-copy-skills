**Stop running prompt retries and switch strategy.** Do not spend 6 to 8 more passes tweaking the wording.

### Why to stop now
- **You are already at the retry limit (2 to 3 targeted attempts per region).** Text adjectives cannot pin down repeating perspective geometry, brick course spacing, or dead-straight mortar lines. The jump from Attempt 1 (wavy mortar) to Attempt 2 (better upper mortar, plus a new curb-edge stain and softened bricks) is the classic sign of trading one defect for another instead of converging.
- **Repeated passes and bad mask boundaries cause the new defects.** Passing an edited frame back through another generative round-trip softens surrounding bricks and drifts color. Landing a mask boundary directly on a high-contrast seam—like a mortar joint or the brick-to-curb transition—triggers alignment kinks, halos, or invented dark stains at the edge.
- **Better source pixels are already in the photo.** A herringbone courtyard almost always has clean, matching bricks nearby, so pure generative synthesis is solving the hardest way what direct retouching handles accurately—especially important for a masonry client whose buyers actually look at brick alignment and joint work.

### Concrete next move
1. **Start fresh from the untouched original photo.** Discard Attempts 1 and 2 as a base so the invented curb stain and softened bricks never carry forward.
2. **Patch deterministically from real courtyard bricks first.** Copy intact herringbone sections from matching perspective planes in the photo, align the brick courses and mortar lines to the surrounding grid (perspective-grid cloning or a warped donor patch), and rebuild the brick-to-curb edge from clean neighboring curb pixels. Match local brightness, ambient falloff where the cast shadow sat, and surface grain.
3. **Only if lighting changes or severe perspective stop the clone from blending cleanly, use one constrained AI blend pass:**
   - Feed your rough perspective-aligned donor patch as a structural guide at lower denoise so the model harmonizes tone, shading, and grain instead of inventing herringbone geometry from noise.
   - Crop tightly around the cone and cast-shadow zone for higher effective pixel density before filling.
   - Size the mask to cover the full cone silhouette plus its entire cast shadow and contact darkening, while keeping untouched nearby bricks outside it. Avoid ending the mask edge right on a sharp mortar joint or the curb lip—place it across calmer brick-face texture with narrow feathering matched to the photo's sharpness. (If the curb edge is difficult, keep the clean curb masked out and finish it manually.)
   - If using a masked generative fill, describe only the target surface positively (continuous herringbone brick courses, crisp mortar joints, and daylight matching neighboring bricks)—never negative exclusions like "no cone."
4. **Composite only the patched region back onto the untouched original** so every brick and curb edge outside the edit stays pixel-faithful.
5. **Audit at 100% side-by-side against the original.** Sight along the mortar lines across the patch boundary to confirm there are no waves or steps, check grain and sharpness along the curb edge for softness or darkening, and briefly toggle a Difference blend layer over the original to verify untouched bricks and curb pixels read pure black (zero shift).
