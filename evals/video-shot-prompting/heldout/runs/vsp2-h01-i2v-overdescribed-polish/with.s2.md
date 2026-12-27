```text
Single continuous unbroken shot. Static locked camera on a tripod, stationary frame. The teapot rests still on the railing while thin steam rises slowly from the spout and dissipates softly upward. A few soft snowflakes drift gently downward across the quiet, empty porch.
```

**Settings (outside prompt prose)**
- **Start frame:** your approved still photo
- **Duration:** `5s`
- **Resolution:** set in your tool's output controls rather than in the prompt text (matches your photo's aspect ratio)

**Key changes**
- **Removed static visual recaps:** Cut descriptions of texture, color, handle, railing, pine trees, and dusk sky because the start frame already defines them. Re-describing static pixels pins the model and suppresses steam/snow movement; plain nouns (`the teapot`, `the spout`, `the railing`) bind motion directly to the image.
- **Resolved conflicting camera moves:** Dropped `slow orbit left and zoom in` next to `fixed shot`. Stacking translation, zoom, and a static instruction causes jitter and warping. Replaced with one positive stillness lock (`Static locked camera on a tripod, stationary frame`).
- **Converted negatives to positive states:** Removed `no camera drift, no jitter, no morphing, no melting, no people, no text`. Many video models ignore negations or treat negated nouns as cues; positive phrasing (`stationary frame`, `rests still`, `quiet, empty porch`) communicates the intended result cleanly, while removing conflicting camera moves addresses morphing/melting at the root.
- **Cut buzzwords and added pacing + single-take anchor:** Removed `cozy serene mood, 8k, ultra-detailed, epic cinematic` (moving resolution into settings), added `Single continuous unbroken shot` to prevent mid-clip cuts, and turned `steam rising, snow falling` into measured physical motion.

**Optional notes**
- If your tool generates audio, append: `Quiet winter hush and a faint breeze only.`
- If steam or snow still barely moves on retry, adjust one variable at a time in your tool settings (such as lowering motion resistance/strength, enabling a native static-camera lock if offered, or trimming to `4s`).
