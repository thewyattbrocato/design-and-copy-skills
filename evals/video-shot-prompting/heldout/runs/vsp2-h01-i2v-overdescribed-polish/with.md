Single continuous unbroken shot. Locked camera on a tripod, stationary frame. Thin steam rises slowly and steadily from the teapot's spout, curling softly upward before dissipating. A few soft snowflakes drift gently downward at a calm, even pace. The teapot rests firmly on the railing against quiet, empty surroundings with unmarked surfaces; only the steam and snowflakes move.

**Settings (outside prompt prose)**
- **Start frame:** Approved still photo
- **Duration:** `5s`
- **Resolution / aspect ratio:** Set in your tool's parameters (match the still's aspect ratio instead of writing `8k` in the prompt)

**Key changes**
- **Resolved conflicting camera verbs (main cause of jitter):** Your draft stacked `slow orbit left`, `zoom in`, and `fixed shot` together. Replaced them with a single positive lock (`Locked camera on a tripod, stationary frame`).
- **Removed static visual recaps (main cause of frozen motion):** Dropped the descriptions of the cast-iron texture, handle, cedar railing, pine trees, twilight sky, and mood. The anchor photo already supplies those pixels; referring to elements with plain nouns (`the teapot`, `the spout`, `the railing`) lets the model animate instead of pinning to a static recap.
- **Rewrote `no ...` prohibitions as positive states:** Removed `no camera drift, no jitter, no morphing, no melting, no people, no text`. Many video models ignore negations or treat negated nouns as cues; stillness, empty surroundings, unmarked surfaces, and `only the steam and snowflakes move` state what should appear directly.
- **Cut buzzwords and vague modifiers:** Removed `cozy serene mood`, `8k`, `ultra-detailed`, and `epic cinematic`, replacing them with physical motion cues and even pacing.
- **Added a single-take cue:** Opened with `Single continuous unbroken shot.` to prevent mid-clip cuts.

**Optional follow-ups**
- **Audio:** If you are using an audio-capable model, add `Quiet winter air with a faint breeze only.` at the end; otherwise leave it silent.
- **If it still drifts or feels frozen:** Change one variable per retry—try dropping the duration to `4s`, or trim the final preservation clause down to just the camera lock plus steam and snow lines since your start frame already has no people or text.
