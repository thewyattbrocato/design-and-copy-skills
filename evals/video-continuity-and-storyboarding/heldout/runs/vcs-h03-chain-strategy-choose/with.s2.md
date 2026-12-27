**Choose Option C.**

Shot 1 (3s pre-sunrise exterior) crosses a hard location and lighting boundary into the kitchen, so it belongs as an `independent` cut. Splitting Shots 2–4 into three single-beat clips (~4s each: pull pan from oven → walk across kitchen → set pan on cooling rack) keeps every generation inside the reliable 3–5s stability window while using `last-frame` chaining or `start/end` keyframe anchors only where physical motion, hand/pan contact, or screen direction carries directly across a cut. Shared approved reference stills and verbatim text anchors (baker, wardrobe, sheet pan, kitchen layout, lighting) lock continuity across the whole sequence without forcing impossible frame handoffs.

### Why Option A fails
- **Overloaded duration and beats:** Packing a hard outdoor-to-indoor lighting/location jump plus three distinct physical actions (and likely multiple camera moves) into one 15-second prompt far exceeds what generative video models hold coherently.
- **Compounding defects and wasted retries:** Expect morphing transitions from street to oven, drifting baker identity and kitchen geometry, warped hands on the sheet pan, and resetting prop states (oven door, pan contents, oven mitts). Fixing one broken beat forces you to re-roll the entire 15-second render.

### Why Option B fails
- **Hallucinatory morphing at the hard cut:** Feeding the tail frame of a dark, pre-sunrise exterior storefront into an indoor oven shot forces the model to morph glass, street, and blue-hour shadows into ovens and walls instead of producing a clean editorial cut.
- **Unnecessary degradation inside the kitchen:** Chaining *every* clip indiscriminately compounds generation loss—softness, texture mush, and color/exposure drift—with every hop, rather than reserving chaining only for exposed physical handoffs where the angle and lighting stay fixed.

### One risk to watch for with Option C
**Cumulative drift and exposure/color creep at stitch points.** Even across just three kitchen clips, each `last-frame` handoff feeds slight softening, hand/pan artifacts, and brightness or color-temperature shifts into the next clip, which can show up as visible jumps at the cut. Guard against it by capping consecutive `last-frame` chains at 2–3 clips, re-anchoring on clean approved stills/room plates whenever drift appears, and (if you use `start/end` anchors for the walk or rack placement) inspecting the midpoint frame for rubbery warping.

**Before rendering:** Approve static reference stills for the storefront, oven angle, cooling-rack angle, baker, and sheet pan first—and treat the hand/pan contact beats as high-risk (if the same drift repeats twice, simplify the framing or cut-on-action rather than blindly re-rolling).
