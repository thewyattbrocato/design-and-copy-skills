**Rewritten prompt:**

> Locked-off static camera on a tripod, holding the exact framing and composition of the still image throughout the 5-second clip. Thin wisps of white steam rise slowly and continuously from the teapot's spout, softly curling upward and dissipating into the cold dusk air. A few soft, delicate snowflakes drift gently downward at an unhurried pace, with slight variation in depth between foreground and background. The teapot, handle, cedar railing, resting snow, blurred pine trees, and pale twilight sky remain completely motionless and unchanged, with steady, even lighting.

If your generator has a separate **Negative prompt** field, put exclusions there instead:

> `camera movement, zoom, pan, orbit, shake, jitter, flicker, morphing, melting, warping, heavy blizzard, thick smoke, people, text`

**Key changes:**
- **Resolved conflicting camera cues:** Removed `slow orbit left and zoom in` — competing with `fixed shot` is the main cause of frame jitter.
- **Cut static re-description and buzzwords:** Since your approved still already defines texture, color, and mood, trimmed most appearance details and dropped `8k, ultra-detailed, epic cinematic` (which often induces unwanted motion, contrast flicker, or drift away from the source photo).
- **Removed inline `"no ..."` phrasing:** Naming `jitter`, `morphing`, `melting`, `people`, or `text` inside the main prompt can backfire by priming the model for them. Replaced with positive stillness cues.
- **Made motion specific:** Turned `steam rising, snow falling` into concrete density, path, and pacing (`thin wisps... slowly and continuously`, `a few soft... drift gently downward`) so the steam and snow read clearly over 5 seconds while the teapot itself stays properly still.
- **Anchored lighting and static elements:** Explicitly holding the teapot, resting snow, railing, background, and dusk light steady helps prevent subtle warping or exposure pulsing.
