# Camera and timing

Use exact cinematography verbs so the model knows whether the camera's physical position, viewing angle, or focal length changes. All numeric ranges below are starting points.

## Camera moves compared

| Move | Physical mechanism | Parallax / depth effect | Best used for |
| --- | --- | --- | --- |
| **Static / locked** | Fixed on tripod or mount | None; only subject and scene move | Calm observation, product I2V, first-to-last frame alignment |
| **Dolly-in / push-in** (or **dolly-out / pull-out**) | Camera moves physically forward or backward through space | Strong parallax shift; foreground passes by, background expands or recedes | Drawing the viewer physically into a scene or revealing depth behind a subject |
| **Zoom in / out** (optical) | Camera stays planted; lens focal length changes | No parallax shift; enlarges and flattens/compresses foreground and background | Mechanical magnification, emphasis, or stylized retro/crash zoom |
| **Pan** (left/right) / **Tilt** (up/down) | Camera stays planted; head rotates on a fixed pivot | No parallax shift; sweeps across width or height | Following a stationary-origin look, scanning a horizon, revealing vertical scale |
| **Truck** (left/right) / **Tracking** (follow) | Camera slides laterally or travels alongside/behind a subject | Clear lateral or forward parallax shift | Staying level with a moving subject; gliding past foreground objects |
| **Orbit / arc** | Camera moves along a curved path around a subject | Continuous 360-style parallax shift | Showcasing three-dimensional form (keep arc modest in 4–6s clips) |
| **Pedestal** (up/down) / **Crane** | Entire camera body rises or lowers vertically | Vertical parallax shift | Rising over an obstacle or lowering to ground level (distinct from tilt) |
| **Rack focus** | Focus ring shifts from one depth plane to another | Depth of field moves while camera stays fixed | Redirecting attention from foreground to background without cutting |

**Dolly vs. zoom:** choose a **dolly-in / push-in** whenever the viewer should feel physically moving closer past foreground elements. Choose **zoom** only when you want flat optical magnification or a sharp crash-zoom feel.

**One-move rule:** commit to **one primary camera trajectory** per 4-to-10-second shot. Physical cinema rigs can combine moves (such as a dolly-in with a pan), but generative video models are far less reliable when splitting attention across competing axes in a short clip. Pair your single move with speed and height modifiers (`slow steady dolly-in at waist height`, `gentle lateral truck right`), never with a second competing move (`pan and zoom while orbiting`).

**Intentional handheld vs. accidental drift:** a calm default is `locked on a tripod, stationary frame`. When a brief explicitly calls for raw handheld or documentary energy, keep the requested texture while still specifying **one coherent primary path** and **motivated shake** (for example, `shoulder-height handheld camera walking briskly beside the courier, natural footstep sway, 16mm grain`) rather than dropping into vague chaos.

## Framing, angle, and lens cues (T2V)

- **Shot sizes:** extreme close-up / macro (tiny texture or mechanism), close-up (face or single object), medium close-up (chest up), medium shot (waist up, balancing subject and context), wide / establishing shot (full figure and room or landscape).
- **Camera angles:** eye-level (neutral), low angle (heroic, looming, or ground-level immediacy), high angle (overview, smallness, or tabletop clarity), overhead / top-down (flat-lay geometry), Dutch angle (deliberate tilt for unease — use only when asked).
- **Lens and focus cues:** wide lens (24–28mm feel, exaggerated depth and space), normal lens (35–50mm feel, natural perspective), short telephoto (75–85mm feel, compressed depth and softer background), shallow depth of field (isolated subject, soft background), deep focus (foreground and background both crisp). Do not confuse **film gauge/format** (for example, `16mm film stock` or `35mm film grain`) with **lens focal length** (`16mm wide lens` or `35mm lens`).

Note: skip framing and angle cues in I2V and first-to-last frame prompts unless the camera intentionally reframes, because the input still already locks the composition.

## Pacing actions in beats

Video models distort or rush open-ended verbs (`prepares a meal`, `crosses the harbor`). Anchor action with counts, micro-steps, and brief pauses:

- **Short clips (4–6s):** one action with 2–3 tight micro-beats.
  - *Example:* "The violinist draws the bow slowly downward for one sustained note, pauses half a beat at the tip, then lifts the bow cleanly off the string."
- **Longer clips (8–10s):** break the timeline into sequential beats or bracketed timestamps while keeping the **same single location and continuous shot**.
  - *Example:* `[0–3s] Static wide shot as the lighthouse beam sweeps slowly across dark fog. [3–7s] The camera begins a slow steady push-in toward the lantern room glass as rain streaks softly across the panes. [7–10s] The beam passes across the lens axis once, briefly brightening the mist.`
- **One scene, one target:** if a timestamp shifts to a separate room or a brand-new subject angle, split it into a second shot instead of hoping the model avoids an awkward cut.

## Spoken dialogue and audio budgets

- **Speaking pace:** budget roughly **2 words per second** as a starting point for clear, natural-sounding generated speech with reliable lip sync (leave roughly 0.5–1 second of breathing room at the start or end so syllables are not clipped).
  - 4-second clip: roughly 6 to 8 words.
  - 6-second clip: roughly 10 to 12 words.
  - 8-second clip: roughly 14 to 16 words (up to ~18 if brisk and crisp).
  - 10-second clip: roughly 16 to 20 words.
- **When a script is too long:** count the supplied words, show why it exceeds the clip window, deliver one trimmed line that fits comfortably, and move extra claims, dates, or promo codes into follow-up shots or post-production text overlays.
- **Audio layering:** name (1) ambient room tone, (2) concrete contact Foley tied to visible motion (cloth rustle, gravel crunch, latch click, rain on tin), and (3) quoted dialogue with positive delivery cues (`calm conversational cadence, crisp enunciation`). Keep ambient sound soft beneath speech, and leave loud or tempo-locked music to post-production.
- **Silent models:** if a user is running a video-only model (no native audio track), omit the audio sentence or place it in a separate note so tokens stay focused on visuals and motion.
