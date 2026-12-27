# Modes and templates

Pick the template that matches what the model already receives as input. All word counts below are starting points; adjust for genuine visual or timing detail without padding.

## 1. Text-to-video (T2V)

**Target length:** roughly 50 to 120 words.  
**Order:** single-take cue + framing/lens + one camera move -> subject and observable state -> setting, light direction/quality, and 3–5 color anchors -> sequenced action beats -> optional grounded audio.

```text
[Single continuous unbroken shot.] [Shot size, angle, lens/focus; one camera move.]
[Subject and key concrete details.] [Location, time of day, light source/direction, palette anchors.]
[Beat 1]; [Beat 2 / pause]; [Beat 3].
[Optional audio: ambient room tone, concrete contact Foley, or short quoted dialogue.]
```

**Worked example (6 seconds, T2V):**

> Single continuous unbroken shot. Medium shot at eye level, shallow depth of field; slow steady dolly-in. Inside a dim harbor workshop, a glassblower wearing a faded denim shirt turns a steel blowpipe holding a glowing amber gather. Warm orange furnace light strikes from the left against cool slate walls, charcoal tools, and weathered pine; palette of amber, slate blue, charcoal, and raw pine. The gather rotates twice steadily, pauses briefly as a thin flame licks the rim, then lowers slightly toward a wet wooden block. Soft furnace roar, faint steam hiss on wet wood, quiet workshop tone only.

**Settings (outside prompt prose):** `aspect_ratio: 16:9`, `duration: 6s`, `resolution: 1080p`.

## 2. Image-to-video (I2V, start frame)

**Target length:** roughly 25 to 60 words.  
**Rule:** the start image already defines subject appearance, colors, texture, props, and fixed lighting. Omit them unless they change during the shot. Refer to visible elements with plain nouns (`the ferry`, `the curtain`, `the figure`) so the model binds motion to the existing pixels rather than inventing a second object.

```text
[Single continuous shot.] [Camera state, reinforced positively if static.]
[Primary subject motion and tempo.] [Secondary environmental reaction.]
[Optional grounded audio.]
```

**Worked example (5 seconds, I2V from a still of a red commuter ferry in harbor fog):**

> Single continuous shot. Static locked camera on a tripod at pier height. The red ferry glides slowly forward toward the left edge of the frame as pale fog drifts softly across the water. Gentle dark ripples lap steadily against the pilings. Low distant diesel hum, soft water slap, faint gull call.

## 3. First-to-last frame (and multi-keyframe waypoints)

**Target length:** roughly 25 to 75 words.  
**Rule:** both anchor stills must share the exact same aspect ratio and pixel dimensions. The model pins the endpoints only and interpolates the middle; your prompt owns the physical path, order of motion, and state shift connecting them.

- Describe **how** the change happens (hinge pivot, roll, slide, turn, light warming) rather than repeating frame 1 and frame 2 descriptions.
- Keep the camera stationary (or one simple matching glide) so endpoint alignment stays clean.
- State whether any intermediate actor enters, or confirm the movement runs mechanically/on its own.
- For 3+ ordered waypoints, state sequential transitions across each gap and set an explicit duration in tool settings.

**Worked example (5 seconds, first frame: closed brass metronome on a piano lid; last frame: cover lifted, pendulum swinging left):**

> Single continuous shot. Locked stationary camera at eye level. In the first two seconds, the wooden front cover lifts smoothly upward and slides clear on its own, revealing the metal plate beneath. Next, the brass pendulum releases and begins a steady, even swing from center toward the left at a calm tempo. Soft click of the latch followed by a crisp wooden tick.

## 4. Targeted single-clip edit (video-to-video)

**Target length:** roughly 25 to 65 words.  
**Rule:** name the exact target element and the exact replacement, include any physically required secondary reaction (for example, changing bright noon sun to twilight also drops hard glare and warms practical lamps), and close with an explicit preservation clause listing everything that stays locked.

```text
Replace [exact original element] with [exact new element], [matching physical secondary change if any].
Keep everything else identical to the source video: [identity/face, motion and timing, remaining wardrobe,
props, background, lighting/shadows if unchanged, and exact camera movement].
```

**Worked example (4 seconds, single-variable edit):**

> Change the cyclist's bright yellow rain poncho to a matte charcoal windbreaker, keeping natural fabric folds and wind ripples matched to the original motion. Keep everything else identical to the source video: the rider's face, helmet, pedaling speed, bicycle, wet cobblestone bridge, overcast sky, reflections, and smooth parallel tracking camera.

If a task calls for two unrelated edits at once (for example, replacing a prop *and* altering time of day), run them as two sequential single-variable passes whenever the first combined attempt shifts identity or motion.

## Separating container settings from prompt prose

Keep machine-read parameters in a compact block outside the prompt text:

| Parameter | Where it belongs |
| --- | --- |
| Aspect ratio (widescreen, vertical, portrait, square) | Tool / API parameter |
| Resolution (`720p`, `1080p`, `4K`) | Tool / API parameter (or separate upscaler) |
| Frame rate (`24fps`, `30fps`, `60fps`) | Tool / API parameter (or post interpolation) |
| Duration (`4s`, `5s`, `6s`, `8s`, `10s`) | Tool / API parameter |
| Seed / guidance / step count | Tool / API parameter |
| Reference images, start/end stills, source clip | Tool / API media input slots |
| Dense scrolling text, crisp logos, frame-exact holds | Post-production editor or code-rendered motion |

When a tool does not expose a native control for one of those items (for example, a precise three-and-a-half-second hold on a logo), state that honestly and route the timing or overlay to post-production instead of claiming prose guarantees it.
