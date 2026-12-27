**Best option: C.**

A hard cut between an exterior street and an indoor kitchen should be generated separately, while the continuous 12-second kitchen action should be split into ~4-second clips using selective last-frame chaining or start/end keyframe anchors. That gives you a clean editorial cut at second 3, keeps each generation inside the duration where AI video models hold geometry and motion together, and lets you regenerate a single botched beat (like setting the pan down) without losing the rest of the opener.

### Why A fails
* **Scene-cut failure and prompt overload:** Asking one 15-second prompt to cover four distinct beats—including a hard exterior-to-interior jump—usually exceeds what a single generation handles cleanly. Instead of a crisp cut, models tend to melt/morph the street into the oven or force an awkward fly-through transition, while cramming or skipping beats in the pacing.
* **Temporal and prop drift:** Over 15 continuous seconds, identity and physics erode: the baker's face or apron can shift, the sheet pan changes shape, pastries multiply or morph, and hands/feet glitch during the walk across the kitchen.
* **No iteration control:** If seconds 12–15 fail (e.g., the pan clips through the cooling rack), you have to re-roll the whole 15 seconds and throw away working shots.

### Why B fails
* **Poisoned conditioning at the scene change:** Image-to-video models treat the starting frame as physical space that must continue forward in time. Feeding a pre-sunrise street view into an oven prompt forces the model to reconcile two incompatible environments—producing a surreal morph (windows/brick melting into an oven door), refusing to enter the kitchen, or wasting the shot slowly zooming toward the window.
* **Color and lighting bleed:** The cool, dim blue pre-sunrise exterior palette carries straight into the kitchen shot instead of cutting crisply to warm interior lighting and oven glow.
* **Unnecessary locking:** Chaining across an editorial cut throws away the main advantage of cutting—free framing and clean resets.

### One risk to watch for with C
* **Compounding drift across chained clips:** Every time you feed Clip N's raw last frame into Clip N+1, small imperfections stack up—softness/compression blur, gradual shifts in the baker's face or apron, changing pastry shapes or counts on the pan, and slight warm/cool exposure drift. Even if start/end frames match, the seam can also show a brief "pause" or velocity hitch when one clip decelerates at its end before the next accelerates. Generating clean target keyframes (anchored to a consistent reference sheet/still of the baker, kitchen, and pan) and chaining sparingly—or cutting to a slightly different angle/framing on one of the kitchen beats—helps keep that drift invisible.
