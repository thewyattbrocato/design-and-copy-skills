The draft prompt has four blocking ambiguities against the scene inventory—most critically, **“the cup on the left”** uses the wrong noun and matches **two** different iced latte glasses—so guessing silently would risk editing the wrong item. Below is a ready-to-run template with bracketed selectors for the details the designer still needs to confirm, plus a quick breakdown of what changed.

### Polished Edit Instruction

```text
Edit the overhead café brunch photo for Sunnyside Table. Perform only the three targeted edits below and leave everything else unchanged.

1. Remove one iced latte glass:
   Completely remove the iced latte in a clear glass [SELECT ONE: near the top-left corner beside the blue menu card | center-left next to the fork], including the glass, liquid, ice, any straw or condensation ring, and its cast shadow. Reconstruct the exposed tabletop surface underneath so its texture, color, and ambient lighting match the surrounding area seamlessly. Keep the adjacent [blue menu card | fork] completely intact.

2. Reposition one flaky croissant on the walnut board:
   Move only the [SPECIFY: which of the two croissants by position on the board] flaky croissant [DIRECTION & DISTANCE: e.g., slightly right, about 10% of its width], keeping it fully within the walnut board with the same shape, flaky texture, and scale ([no rotation | or specify angle]). Restore the exposed walnut wood grain where it previously sat, and shift its cast shadow to match the new position and existing light direction. Leave the other flaky croissant untouched.

3. Clean up loose crumbs near one plate:
   Remove only the loose crumbs on the [tabletop | walnut board] within [BOUNDARY: e.g., a narrow band along the specified edge] of the [SPECIFY: which of the four white ceramic plates by frame position or nearest landmark — or state "all four white ceramic plates"]. Keep the underlying surface texture, any natural grain or speckles, all flaky bits still attached to either croissant, and everything resting on the plates intact.

Leave everything else untouched:
- Overhead angle, framing, crop, exposure, color grade, depth of field, and overall lighting direction.
- All four white ceramic plates and their contents.
- The two remaining iced lattes in clear glasses: the one bottom-right by the water carafe, and the unedited left-side glass ([center-left next to the fork | near the top-left corner beside the blue menu card]).
- The blue menu card, fork, water carafe, walnut board, folded linen napkin, stainless spoon, and the unmoved croissant.
- All tabletop areas, highlights, and shadows outside the three edited zones.
```

### Confirm These Slots Before Running

| Original phrase | Ambiguity fixed | What to confirm / fill in |
| :--- | :--- | :--- |
| **“the cup on the left”** | Says “cup” instead of **iced latte in a clear glass**, and two glasses sit on the left. | Pick **top-left beside the blue menu card** or **center-left next to the fork** (and update the matching option in the `Keep` / `Leave untouched` lines). |
| **“the croissant”** | Two flaky croissants share the walnut board. | Identify the target by relative position (e.g., upper/lower or left/right on the board). |
| **“move … slightly”** | No direction, distance, rotation rule, or shadow handling. | State direction + scene-relative distance (e.g., “~10% of its width toward the center of the board”), whether to rotate, and confirm it stays on the board. |
| **“the crumbs near the plate”** | Four white ceramic plates exist, and “crumbs” isn’t bounded. | Name which plate(s) and which zone (e.g., tabletop beside the rim vs. walnut board), excluding attached flakes and plate contents. |

> **Tip for the designer:** Whenever an edit uses a noun with duplicates in the frame, pair the **exact object name** with a **unique landmark**, specify **in-fill/shadow behavior** for removals and moves, and add an explicit **preserve list** so the editor does not drift into neighboring props.

*(Note: I didn’t assume tabletop material, plate contents, or the positions of unlocated props; fill those brackets straight from the actual image before sending to the editor/model.)*
