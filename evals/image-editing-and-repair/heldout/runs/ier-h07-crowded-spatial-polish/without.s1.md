The junior designer’s prompt has three collisions and several missing parameters that will cause an editor or image model to guess:

- **"the cup on the left"** — There are **two** iced lattes on the left, and both are in clear glasses (not cups): one near the **top-left corner beside the blue menu card**, and one **center-left next to the fork**.
- **"move the croissant slightly"** — There are **two** flaky croissants on the walnut board, and "slightly" omits direction, exact distance, and whether rotation should stay fixed.
- **"clean up the crumbs near the plate"** — There are **four** white ceramic plates, and "near" omits the cleanup radius and whether crumbs on the plate or walnut board should stay.
- **Unstated cleanup/guardrails** — It doesn't tell the editor to remove the glass's shadow, reflections, or condensation ring, to reconstruct the underlying surface/board grain, or to lock all remaining items and lighting.

### Polished Edit Instruction (fill in the bracketed choices before running)

> Perform **only** the three targeted edits below on this overhead café brunch flat-lay for Sunnyside Table. Match the existing tabletop texture, walnut grain, lighting direction, shadow softness, and color tone throughout.
>
> 1. **Remove one iced latte glass:** Completely remove **only** the clear glass of iced latte located **`[CHOOSE ONE: near the top-left corner beside the blue menu card | at center-left next to the fork]`** — along with its drink, ice, condensation ring, any cast shadow, any reflection, and any straw or coaster belonging to it. Reconstruct the exposed tabletop surface seamlessly to match the surrounding texture and lighting. Keep the adjacent **`[blue menu card | fork]`** completely intact, restoring only any shadow or reflection the removed glass cast onto it.
> 2. **Reposition one croissant:** Select **`[WHICH CROISSANT: e.g., the upper/left/right croissant on the walnut board, closest to <anchor object>]`**. Shift it **`[DIRECTION: e.g., right / toward the bottom-left / toward the center of the board]`** by **`[DISTANCE: e.g., ~10–15% of its own width]`**, **`[keeping its current orientation | rotating it X° clockwise/counterclockwise]`**. Keep its exact shape, flaky layers, and browning unchanged. Seamlessly reconstruct the exposed walnut board grain where it previously sat, and move its contact shadow to match the new position and existing lighting direction without leaving a ghost shadow.
> 3. **Remove crumbs in one defined area:** Remove **`[all loose crumbs | only stray outlier crumbs]`** sitting on the tabletop surface within **`[RADIUS: e.g., ~1–2 inches / ~8% of frame width]`** of **`[WHICH PLATE(S): e.g., the bottom-left white ceramic plate next to the stainless spoon | all four white ceramic plates]`**. Preserve natural tabletop surface texture (do not blur, smooth, or over-clean), and leave crumbs **`[on the plates / on the walnut board / outside that zone]`** **`[untouched | specify if also to be removed]`**.
>
> **Do not change anything else in the frame.** Keep untouched:
> - The other left-side iced latte glass (**`[center-left next to the fork | top-left beside the blue menu card]`**) and the bottom-right iced latte glass beside the water carafe — including their glass shape, fill level, ice, condensation, and shadows
> - The blue menu card, the fork, and the water carafe
> - The second croissant and the walnut board (apart from the newly exposed grain under the moved croissant)
> - All four white ceramic plates (position, rims, contents, and shadows)
> - The folded linen napkin and the stainless spoon
> - Overall overhead perspective, crop, framing, exposure, white balance, color grading, focus, and natural film/sensor grain

If you share those bracketed choices (which latte, which croissant + direction/distance/rotation, which plate(s), and crumb scope), I’ll return a clean final version with no placeholders.
