**Stop running prompt retries and switch strategy now.**

Two failed passes already proved this is a structural mismatch, not a wording problem. Running 6–8 more prompt variations turns a deterministic pixel-repair job into a slot machine—and you already saw the cost of that on Attempt 2.

---

### Why prompt tweaking won't reliably fix this

1. **The defect is geometric precision, not semantics.** A herringbone bond locks brick dimensions, angles, mortar width, and vanishing-point convergence across the whole patch. Generative inpainting estimates plausible masonry texture; it does not enforce exact phase alignment or ruler-straight continuous mortar joints. Tweaking adjectives cannot fix that constraint.
2. **Attempt 2 already showed whac-a-mole instability.** Improving the upper mortar triggered two *new* defects elsewhere (an invented dark stain at the curb edge and softened neighboring bricks). Re-sampling the masked area routinely trades one error for another—and re-encoding/feathering degrades sharpness on bricks that were originally crisp.
3. **Too many constraints inside one mask.** Asking one prompt pass to rebuild missing bricks, remove a cast shadow, match lighting/grain, and terminate cleanly against a straight curb forces the model to hallucinate in the hardest places to hide errors.
4. **High credibility stakes for Ironwood Masonry.** A masonry buyer, architect, or inspector looks straight at bond alignment, joint consistency, curb edges, and brick texture. Even a "mostly good" AI patch with a subtle wave or mushy brick weakens the very craftsmanship the photo is supposed to prove.

**Rule of thumb:** If two prompt attempts trade one geometric or texture defect for another, stop regenerating. Further retries cost more time than rebuilding it cleanly from real pixels.

---

### Concrete next move

Reset to a **non-destructive layer over the untouched original photo** (discard the softened AI layer—don't keep painting over degraded pixels) and split the removal into separate, controlled fixes:

1. **Recover the cast shadow instead of replacing it.**
   The real herringbone bricks and straight mortar lines are usually still intact inside the shadow. Mask strictly to the shadow footprint and lift it with **Curves / Exposure** plus a subtle color-balance adjustment to warm out the cool shadow tint. Preserve the real texture rather than overwriting it with synthetic bricks. (Only patch small spots where shadow data is actually crushed.)

2. **Replace the cone with real perspective-matched pixels from the same courtyard.**
   - Use **Vanishing Point** (in Photoshop) to define a perspective plane along the real mortar lines so copied bricks automatically scale and skew to match the courtyard geometry—or manually copy clean herringbone donor tiles from a nearby patch at similar depth and snap them into alignment with **Distort/Perspective**.
   - Pull from **two** slightly different donor spots (or vary small chips/marks afterward with Clone Stamp / Healing Brush) so a repeating brick face doesn't give away the patch.

3. **Protect the curb edge and remove orange spill.**
   - Use a crisp **Pen/Path mask** (matching native lens sharpness, not a big soft feather) along the curb joint so it stays razor-straight with zero invented staining.
   - Check the bricks and curb immediately beside where the cone sat for subtle **orange bounce light** and neutralize it on a separate Color/Hue-Saturation layer.

4. **Match tone, grain, and sharpness locally.**
   Adjust luminance/color drift across the courtyard lighting gradient, then match native camera noise/grain and sharpness so the patched tiles sit seamlessly inside the surrounding frame. Keep AI strictly out of the primary rebuild (at most, use a tiny, tightly masked cleanup pass on a minor seam *only* after the geometry is already locked—and reject it if it softens adjacent bricks).

5. **Run a quick masonry QC check before exporting.**
   - **Flicker test:** Toggle the edit layer on/off zoomed out to spot brightness seams, tone shifts, or obvious tiling.
   - **Line check:** Drop temporary straight guides along the intersecting mortar courses and curb edge to verify zero waviness.
   - **Sharpness/edge check:** Inspect at 100%–200% for soft halos, mismatched grain, or leftover orange color cast.

*(Note: If this is a flagship portfolio shot and the site is easy to revisit, grabbing a clean plate is the only alternative cleaner than perspective-matched donor patching. Otherwise, doing the manual split above will finish faster and hold up to scrutiny.)*
