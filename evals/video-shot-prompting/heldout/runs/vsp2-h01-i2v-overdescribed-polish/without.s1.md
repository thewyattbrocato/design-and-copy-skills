**Rewritten prompt**

> Static, locked-off tripod shot with fixed framing. The cast-iron teapot, its curved handle, the snow-dusted cedar railing, and the blurred pine background remain completely still and solid. A thin, wispy ribbon of pale steam rises slowly and steadily from the spout, curling gently upward before fading into the cool dusk air. A few soft, out-of-focus snowflakes drift slowly downward through the foreground and background at a calm, even pace. Lighting and exposure remain steady and unchanged throughout the 5-second clip.

**Optional negative prompt** *(only if your tool has a dedicated negative-prompt field)*

> camera movement, orbit, pan, zoom, shake, jitter, flicker, morphing, warping, melting, heavy snowfall, people, text

**Key changes**

- **Removed conflicting camera directions:** `"epic cinematic slow orbit left and zoom in"` directly contradicted `"fixed shot"` (and `"no camera drift"`), which is the main cause of jitter and unstable framing. Replaced with a single, unambiguous static lock (`"Static, locked-off tripod shot with fixed framing"`).
- **Cut redundant visual description:** Because the source photo already defines textures, colors, and mood, phrases like `"heavy textured"`, `"rustic"`, `"soft blurred dark green"`, and `"cozy serene mood"` only invite re-rendering and flicker. Only minimal anchor nouns remain so motion attaches to the right spots (teapot, spout, railing, pines).
- **Moved inline negatives out of the main prompt:** Video models often pay attention to words like `"jitter"`, `"drift"`, `"morphing"`, and `"melting"` even after `"no"`. Those terms belong in a separate negative-prompt box (without `"no"`), while the main prompt states stillness and steady lighting positively.
- **Dropped image-gen buzzwords:** `"8k"`, `"ultra-detailed"`, and `"epic cinematic"` don't help video resolution and tend to nudge the model toward dramatic motion or sharpening shimmer.
- **Specified the actual motion:** Expanded `"steam rising, snow falling"` with origin, density, speed, and trajectory so the model has clear, continuous motion to animate across 5 seconds (and note that in this locked-off shot, the teapot itself *should* stay still—the steam and snow carry all the movement).

*Quick tip:* If your generator exposes a **camera control** toggle or **motion strength** slider, lock the camera there and keep motion low to reinforce the prompt.
