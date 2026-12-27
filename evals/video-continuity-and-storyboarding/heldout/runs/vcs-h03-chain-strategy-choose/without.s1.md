**Pick: C**

Treat the exterior-to-interior transition as a hard editorial cut, and break the 12-second kitchen action into ~4-second clips using selective last-frame chaining or start/end keyframes only where continuous physical space matters. This matches how AI video models actually stay stable: short clips keep motion, hands, and physics coherent, while isolating Shot 1 lets each environment establish its own lighting, framing, and depth cleanly.

### Why the other options fail

* **Why A fails (single 15-second continuous prompt):**
  * **Coherence and physics breakdown:** Packing four distinct beats—exterior street, pulling a pan from an oven, walking across a kitchen, setting it on a rack—into one long generation overwhelms prompt adherence and causes temporal drift (warping hands, morphing pastries, disappearing racks, or layout shifts halfway through).
  * **Incompatible lighting and environments:** Asking one continuous shot to move from a dark, cool pre-sunrise exterior to a warm, lit kitchen interior forces an awkward wall/window morph or wastes runtime trying to navigate between unrelated spaces.
  * **Zero surgical control:** If the storefront and oven pull look great but the cooling-rack placement glitches at second 12, you have to re-roll the entire 15-second video instead of fixing one 4-second beat.

* **Why B fails (chaining every last frame, including Shot 1 → Shot 2):**
  * **Forced morphing across a hard cut:** Image-to-video models try to preserve and evolve the pixels of the input frame. Feeding a dark exterior storefront into an indoor oven prompt makes the model hallucinate the facade, glass, or street melting into an oven instead of producing a clean cut.
  * **Wasted clip duration:** Shot 2 spends its first 1–2 seconds fighting to escape leftover exterior geometry and cold pre-dawn lighting rather than opening immediately on a clear, well-framed oven pull.

### One risk to watch for with C

**Cumulative visual drift across chained kitchen clips.** Even when you chain only Shots 2→3→4, each generation re-encodes the previous clip's last frame and slightly amplifies errors—so textures soften, colors shift, the baker's apron or hands subtly morph, and the sheet pan's shape or pastry count can change by the time it hits the cooling rack. (You can keep this in check by anchoring each beat with clean, consistent keyframe stills or changing camera angles on an action cut rather than strictly daisy-chaining raw last frames.)
