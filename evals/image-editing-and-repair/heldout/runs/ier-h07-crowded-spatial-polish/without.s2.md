The junior designer’s draft can’t be safely run as written because **every target is ambiguous** against the scene inventory:

- **“the cup on the left”** — Wrong container noun (they are *iced lattes in clear glasses*, not cups), and **two** glasses are on the left: **top-left beside the blue menu card** and **center-left next to the fork**. It also omits shadow/condensation cleanup and protecting the adjacent object.
- **“move the croissant slightly”** — **Two** flaky croissants sit on the walnut board. It doesn’t say which one, which direction, how far, whether rotation changes, or to keep it within the board.
- **“clean up the crumbs near the plate”** — **Four** white ceramic plates are in frame. It doesn’t say which plate(s) or whether “near” stops at the tabletop outside the rim, includes the rim, or extends onto the walnut board.
- **Missing preservation lock** — Without an explicit “do not touch” list, editors/models commonly drift on the other glasses, utensils, lighting, or crop.

I didn’t guess which targets you meant (deleting the wrong latte or moving the wrong croissant is worse than leaving a slot). Below is a copy-paste-ready prompt with explicit brackets for the four decisions only you can confirm from the layout and art direction.

### Polished Edit Instruction (fill in the brackets)

> **Task:** Make only the three targeted edits below to this overhead café brunch flat-lay photo for Sunnyside Table. Match the existing tabletop texture, lighting direction, shadows, focus, and color grading seamlessly.
>
> 1. **Remove one iced latte glass:** Completely remove **only** the iced latte in a clear glass located **[top-left corner beside the blue menu card | center-left next to the fork]**, along with its cast shadow and any condensation ring, moisture, straw, or reflection directly tied to it. Reconstruct the continuous table surface underneath so there is no ghosting, smudge, or edge halo. Keep the adjacent **[blue menu card | fork]** completely intact and unshifted.
> 2. **Reposition one croissant:** On the walnut board, select **only** the **[left/right | upper/lower]** flaky croissant. Move it **[distance, e.g., ~10–15% of the board’s width / about 1–2 cm]** toward the **[frame direction or landmark, e.g., right edge of the walnut board / stainless spoon]**, keeping it **fully on the walnut board** and **[preserving its current rotation angle | rotating it ~X° clockwise/counterclockwise]**. Move its contact and cast shadows with it, and reconstruct the exposed walnut wood grain (and any stray crumbs/shadows left behind) in its original footprint. Leave the other croissant untouched.
> 3. **Remove crumbs around the target plate:** Remove loose croissant/pastry crumbs located **[on the tabletop within ~[X] cm around the rim of the [position/landmark] white ceramic plate | on the rim of that plate | both on the tabletop margin and the adjacent edge of the walnut board]**. **[Keep natural crumbs directly beneath and touching both croissants on the walnut board.]** Preserve the underlying tabletop grain and plate glaze—do not smooth, blur, or flatten the surface.
>
> **Leave everything else completely unchanged:**
> - **Keep** the bottom-right iced latte glass by the water carafe and the unedited left-side iced latte glass (**[center-left next to the fork | top-left beside the blue menu card]**).
> - **Keep** all four white ceramic plates (contents, glaze, position, shadows), the unedited croissant, the walnut board (position, edges, grain), the blue menu card, the fork, the water carafe, the folded linen napkin, and the stainless spoon.
> - **Preserve** the original overhead camera angle, framing/crop, depth of field, lighting direction, unaffected shadows, exposure, white balance, and color grading.

### Quick confirmations to lock in a final zero-placeholder prompt
Reply with these four details (and mention the tabletop material if you want it named explicitly) and I’ll tighten this into a single final instruction:
1. **Which left-side iced latte to remove:** top-left (by the blue menu card) or center-left (by the fork)?
2. **Which croissant to move**, plus **direction**, **approximate distance** (relative to the croissant or board), and **rotation** (keep or turn)?
3. **Which white ceramic plate(s)** to clean around (position/nearest landmark), and whether **crumbs on the walnut board** should stay or go?
4. **Any removable glass accessories** visible in the photo (e.g., straw, coaster, condensation ring) that should explicitly be cleared?
