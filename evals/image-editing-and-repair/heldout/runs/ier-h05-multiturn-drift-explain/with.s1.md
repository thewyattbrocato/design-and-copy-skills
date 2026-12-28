### Why this happened

In a chat-based image editor, every turn usually takes the **entire output from the previous turn** and passes the whole frame back through the model (encode → resample → decode), often with repeated lossy compression between turns. Even though Turn 6 only asked to sharpen the brass buckle, the rest of the photo had already been resampled **six consecutive times**:

- **Waxy cedar planks and mushy stitching:** Each encode/decode and diffusion pass strips a little high-frequency micro-texture. Fine wood grain and tight canvas stitching are the first details flattened into smooth, plastic-looking gradients. Turn 6 couldn't rescue detail lost in Turns 1–5; it just ran a sixth lossy pass over the whole frame (and sharpening prompts can push local contrast halos onto already-soft edges).
- **Navy canvas shifting to muddy teal:** Tiny per-turn shifts in white balance, chroma, and tone compound across turns. Paired with Turn 2 (brightening the bag) and Turn 4 (lifting a harsh shadow), repeated round-trips nudged deep, saturated navy upward in lightness and sideways in hue toward desaturated teal.
- **Unnecessary generative steps multiplied the drift:** Out of the six edits, only **Turn 1 (removing the metal cleat)** genuinely needed generative AI to reconstruct hidden cedar planks underneath. Turns 2, 3, 4, 5, and 6 could all have been done without resampling the full frame.
- **No mask boundaries or preservation locks:** Loose chat instructions ("brighten the bag slightly," "sharpen the buckle") let the model touch pixels outside the target region on every pass.

---

### How to recover the photo

Do **not** ask Turn 7 to "fix the waxy wood, restore the stitching, and turn the teal back to deep navy"—that runs a seventh resample and hallucinates fake grain and threadwork over degraded pixels.

1. **Revert to the untouched original photo** as your locked base plate. (If the original is unavailable, pull the earliest clean version before visible smoothing or color shift, knowing any earlier turn's loss stays baked in.)
2. **Redo each edit with the lightest tool that keeps untouched pixels identical:**
   - **Cleat removal (Turn 1) — masked generative fill from the original:** Expand the mask around the cleat *plus* its cast shadow, contact occlusion, and any reflections or bolt holes. Keep mask edges on calm plank areas rather than directly on high-contrast board seams (where alignment or tone shifts create bright halos). Inside the masked-fill prompt, describe *only* the replacement fill positively—for example: `continuous weathered cedar dock planks with matching wood grain, plank seams, and daylight direction` (avoid "no cleat" or re-describing the bag, which can cause artifacts or miniature duplicates).
   - **Distant gull (Turn 5) — Spot Healing / Clone brush:** Paint out on a duplicate layer above the original; zero generative resampling.
   - **Brighten the bag (Turn 2) & soften the dock shadow (Turn 4) — non-destructive adjustment layers:** Use masked Curves/Exposure (or subtle local Dodge) directly on the original pixels so stitching, grain, and true navy hue stay intact.
   - **Rope from white to tan (Turn 3) — masked Hue/Saturation + Curves (or Color blend):** Keep the mask tight to the rope contour to preserve twist texture and shadow shading. Only use a tightly masked AI swap *from the original* if the white rope is clipped/blown out with no recoverable texture—and composite *only* the rope back onto the original.
   - **Sharpen the brass buckle (Turn 6) — masked Unsharp Mask / High Pass / Texture:** Apply strictly over the buckle. If the *original* buckle was genuinely out of focus and needs AI detail reconstruction, crop tightly around the buckle for higher effective pixel density, enhance just that crop (at low denoise if using diffusion), and composite only the buckle back with a narrow feathered edge.
3. **If you must work strictly inside an AI chat tool without layer masking:**
   - Open a **fresh chat** with the untouched original.
   - Batch the non-overlapping generative edits (cleat + gull) into **one single pass** using numbered visual anchors and explicit locks on the wood grain, deep navy hue, stitching, and framing—never six sequential turns. Still apply exposure, shadow lifting, unclipped rope recolor, and buckle sharpening deterministically in an image editor afterward.
4. **Verify before exporting:** Compare the final image side-by-side against the untouched original at **100% zoom** (check cedar grain, plank seams, navy hue vs. teal, and stitching). In a layered editor, place the result over the original with a temporary **Difference blend mode**—every untouched pixel on the bag, stitching, and planks should read pure black (zero shift). For the cleat patch, temporarily apply a **+1 to +2 stop exposure lift or steep contrast boost** to expose any faint seam halos or banding. Keep any required embedded provenance/metadata intact on export.

---

### How to prevent it next time

- **Deterministic first, generative last:** Route brightness, contrast, shadow softening, hue/color shifts, sharpening, crops, and tiny spot removals (like a distant gull) through non-destructive layers and healing tools. Save generative AI for pixels that truly need synthesis.
- **Branch from the locked original—never chain outputs:** Keep the untouched source image as your root master. Run each independent local AI edit directly from that original and composite *only* the masked, edited area back on top (narrow feathering of a few pixels on crisp edges like canvas seams or hardware; wider feathering only on soft bokeh or frayed fibers).
  - *Ordering exception:* If a shot also needs a global change (aspect-ratio outpainting or full-frame relighting), complete and lock that new clean base plate *first*—re-compositing the untouched high-res original center if outpainting resampled it—then branch local edits from it. Reserve separate RGBA layers (with cast shadows on a Multiply layer) for moving, scaling, or swapping backdrops behind fine edges.
- **Match prompt wording to the tool mode:**
  - *Masked fill/inpaint:* Describe only the new fill inside the mask positively—never negative exclusions ("no cleat") or whole-scene descriptions.
  - *Full-frame instruction editor:* Consolidate non-overlapping edits into one pass, number each target with a concrete frame anchor (`Region 1 — metal cleat and its cast shadow on the lower-right dock`, `Region 2 — distant gull in the upper-left sky`), and name the features that must stay locked (`weathered cedar wood grain`, `deep navy canvas hue`, `fine stitching`, `original lighting and framing`).
- **Cap retries and change technique instead of stacking turns:** Stop after **2–3 attempts** per region. If a patch leaves a halo, residual shadow, or mushy detail, fix the mask footprint/placement, crop tighter for higher pixel density, or switch to deterministic tools—never keep re-rolling prompts on top of an already degraded image.
- **Audit at 100% after every AI pass** so the first sign of waxiness or color shift gets caught before it compounds.
