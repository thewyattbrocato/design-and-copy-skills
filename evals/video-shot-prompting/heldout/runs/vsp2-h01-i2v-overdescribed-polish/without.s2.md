### Rewritten prompt

> Static locked-off tripod shot, steady framing throughout. Thin, wispy steam rises slowly from the spout of the cast-iron teapot, curling gently upward and fading into the cold air. A few sparse, soft snowflakes drift slowly downward across the frame, some lightly out of focus in the foreground. The teapot, cedar railing, background pines, and pale blue dusk light stay completely still and unchanged in calm, real-time motion over 5 seconds.

**Optional negative prompt** *(only if your tool has a separate negative-prompt field — omit from the main prompt)*:
> `camera movement, zoom, pan, orbit, shake, jitter, flickering, morphing, melting, warping, heavy snowfall, people, text`

---

### Key changes

- **Removed conflicting camera instructions:** `"slow orbit left and zoom in"` directly clashed with `"fixed shot"` and `"no camera drift"`, which is the main cause of frame jitter and warping. Replaced with one clear affirmative cue: `"Static locked-off tripod shot, steady framing throughout."`
- **Cut redundant still-image descriptions:** Since your approved photo already defines the teapot's texture, handle, railing, and sky, re-describing them invites the model to re-render details (causing subtle teapot shifting). Kept only short anchors so the model knows where the steam starts and what stays locked.
- **Dropped T2V quality buzzwords:** `"8k, ultra-detailed, epic cinematic"` add nothing to an existing photo, and `"epic cinematic"` pushes video models toward dramatic camera moves and lighting shifts.
- **Pulled negations out of the main prompt:** Phrases like `"no jitter, no morphing, no melting, no people, no text"` put those concepts into the positive prompt where models often ignore the `"no"` and drift toward them instead.
- **Specified subtle motion physics:** Expanded vague `"steam rising, snow falling"` into concrete speed, density, opacity, and depth cues (thin/wispy steam that fades; sparse, soft snowflakes with slight foreground blur) while explicitly locking the teapot and scenery so all movement stays in the steam and snow.

*(Tip: if your generator has a UI camera control or motion slider, set camera movement to **static/locked** and keep motion intensity low — that usually matters as much as the text prompt.)*
