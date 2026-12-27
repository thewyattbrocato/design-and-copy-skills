> Single continuous unbroken shot. Locked camera on a tripod, stationary frame. The teapot rests still on the railing as a thin ribbon of steam rises slowly from the spout and fades into the air. A few soft snowflakes drift gently downward across the empty, quiet scene. Crisp focus holds on the teapot. Hushed outdoor stillness only.

**Settings (outside prompt prose):**
- **Start frame:** approved teapot still photo
- **Duration:** `5s`
- **Aspect ratio:** match the start photo
- **Resolution:** set in your tool parameters (or upscale in post) instead of writing `8k` in the prompt

**Key changes:**
- **Removed conflicting camera moves (main cause of jitter):** Cut `slow orbit left` and `zoom in`, which directly contradicted `fixed shot` and your request for a still camera. Replaced with positive locking (`Locked camera on a tripod, stationary frame`) plus `Single continuous unbroken shot`.
- **Stripped static photo recaps (main cause of frozen motion):** Removed descriptions already present in the start image (cast-iron texture, curved handle, snow-dusted cedar, blurred pines, twilight sky). Restating them anchors the model to static pixels; plain nouns (`the teapot`, `the railing`, `the spout`) let the teapot stay still while the steam and snow animate cleanly.
- **Rewrote `no ...` clauses into positive states:** Cut `no camera drift`, `no jitter`, `no morphing`, `no melting`, `no people`, and `no text` because many video models ignore negations or treat negated nouns as cues. Restated them positively (`empty, quiet scene`, `rests still`, `crisp focus holds`), and omitted `no text` since the approved photo already has none.
- **Dropped tag soup and vague mood words:** Removed `cozy serene mood`, `8k`, `ultra-detailed`, and `epic cinematic`.
- **Separated settings and added minimal audio direction:** Moved duration and resolution out of the prose, and closed with `Hushed outdoor stillness only` so audio-capable models do not invent music.

**Notes:**
- Drop the last sentence (`Hushed outdoor stillness only.`) if your tool generates silent video only.
- If the steam still looks too faint after one run, change just that phrase (for example, `a steady thin stream of steam rises clearly`) rather than re-adding descriptive details.
