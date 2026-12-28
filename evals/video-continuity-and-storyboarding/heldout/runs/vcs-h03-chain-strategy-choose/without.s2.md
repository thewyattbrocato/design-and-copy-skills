**Best option: C.** Treat Shot 1 as an independent cut, and split the 12-second kitchen sequence into ~4s clips with selective last-frame chaining or start/end keyframe anchors.

### Why the other options fail
- **Why A fails (one 15s continuous prompt):** Packing a hard exterior-to-interior location change plus three sequential physical actions (pull pan, walk across kitchen, place on rack) into one long generation overwhelms both duration limits and prompt adherence. You typically get a sloppy morph instead of a clean cut, dropped or rushed beats, drifting layout/props (the pan, pastries, baker, or cooling rack changing mid-walk), and high waste because fixing one bad second means regenerating all 15 seconds.
- **Why B fails (blindly chaining every last frame):** Image-to-video models assume the starting frame *is* the scene at frame 0 and try to continue directly from it. Feeding a dark exterior street shot into an indoor oven prompt forces an awkward, dreamlike morph (street facade melting into kitchen walls, exposure collapsing) rather than a clean editorial cut. Unconditionally chaining every shot also carries forward every small artifact from the previous clip, even where a fresh cut would be sharper and faster.

### One risk to watch for with C
**Cumulative drift and motion seams across chained clips.** Every time you generate from the previous clip's last frame, minor errors—softening/compression loss, slight color-temperature shifts, or small changes in the baker's face, apron, pan size, or pastry count—compound across Shots 2→3→4. Even when the seam frame matches visually, there can be a brief pause, speed bump, or lighting flicker right at the stitch point.

To keep it minimal: anchor from clean, high-res keyframe stills where possible (rather than repeatedly re-encoding generated video frames), check color/exposure match between clips, and trim a few frames at each edit to cut on natural motion (e.g., mid-lift or mid-step).
