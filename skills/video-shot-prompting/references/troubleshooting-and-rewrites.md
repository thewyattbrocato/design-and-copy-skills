# Troubleshooting and rewrites

Change **one variable per retry** so you know what actually fixed the shot. Stop and keep the prompt untouched once the clip works.

## Negative-to-positive rewrite table

Many video models ignore negative prompts or treat negated nouns as visual cues to include. Rewrite prohibitions into concrete observable states:

| Instead of (negative / vague) | Write (positive, observable) |
| --- | --- |
| `no camera jitter`, `don't pan`, `no wobble` | `locked tripod mount, stationary frame` |
| `no blur`, `not out of focus` | `crisp, sharp focus across [the subject]` |
| `no bystanders`, `no crowd` | `lone [subject] in an empty, quiet [place]` |
| `no text`, `no signs`, `no watermarks` | `blank concrete wall`, `unmarked matte label` |
| `no glare`, `no harsh contrast` | `even cloudy daylight with gentle low-contrast shadows` |
| `no stuttering`, `no slurred speech` | `measured conversational pace, crisp clear delivery` |
| `no soundtrack`, `no score` | `natural ambient room tone and contact sounds only` |
| `no glitching`, `no melting`, `no morphing` | Remove; fix the root cause (fewer moves, simpler action, shorter clip, matching-size anchor stills) |
| `don't switch angles` | `single continuous unbroken shot, one fixed camera position` (pair with `no scene cuts` only if a specific engine still inserts cuts) |
| `dynamic`, `cinematic`, `epic`, `cool vibe` | Name light direction/quality, shot size, lens depth, and one paced camera move |
| `4k`, `8k`, `masterpiece`, `photorealistic` | Remove; set resolution in tool parameters and describe real physical materials and light |

## Symptom-to-fix playbook

### 1. I2V shot freezes or barely moves
- **Likely cause:** the prompt re-describes the input photo (pinning the model to static pixels) or omits concrete verbs and tempo.
- **Fix:** delete every unchanging visual description; keep only subject motion, subtle environmental reaction, and camera state in roughly 25–60 words.

### 2. Camera wobbles or geometry warps
- **Likely cause:** conflicting camera verbs (`pan + zoom + orbit`), contradictory terms (`no movement` alongside `slow zoom`), or an overly fast move for a short clip.
- **Fix:** pick one primary move, state a measured speed (`slow`, `gentle`), and drop the other verbs.

### 3. Stationary camera slowly drifts sideways
- **Likely cause:** omitted camera state, a negated instruction (`don't pan`), or a clip longer than the action needs.
- **Fix:** lead with positive locking phrasing (`locked on a tripod, stationary frame; only the subject moves`). If drift continues at 8–10 seconds, lower duration to 4–6 seconds in tool settings.

### 4. Model inserts an unwanted cut mid-clip
- **Likely cause:** two distinct narrative events or targets (`does A, then inspects B`), a large time/location jump, or no single-take anchor.
- **Fix:** cut the second event into its own shot, keep the prompt on one bounded action in one location, and state `single continuous unbroken shot` up front.

### 5. Mid-clip morphing in first-to-last frame mode
- **Likely cause:** mismatched start/end dimensions, too large a pose/angle/lighting leap, or an unspecified physical path between endpoints.
- **Fix:** verify both frames match in exact resolution and aspect ratio, lock the camera stationary, write the exact ordered steps connecting frame 1 to frame 2, and — if morphing persists — shorten duration or add an intermediate waypoint still.

### 6. Lip sync rushes, clips off, or turns to gibberish
- **Likely cause:** too many spoken words for the clip length, missing breathing room, or loud music drowning speech.
- **Fix:** trim the line to roughly 2 words per second (for example, ~14–16 words in 8 seconds), replace loud music with soft ambient tone, and move extra facts to another shot or post overlay.

### 7. Targeted edit alters identity, motion, or background
- **Likely cause:** prompt rewrites the whole scene instead of scoping to the edit, omits an explicit preservation clause, or bundles too many changes at once.
- **Fix:** keep the prompt short and change-focused, list exact preserved elements, and split combined edits into sequential single-variable passes (first pass changes one element; feed that output into the second pass).

## Before / after rewrite example (I2V)

- **Before (bloated, conflicting, negative, prose settings):**  
  `A green linen curtain hanging inside an old white-painted timber window frame looking out over a sunlit brick courtyard with potted herbs, photorealistic 8k masterpiece, cinematic slow pan right and zoom out, curtain blowing gently, no jitter, no melting, no bystanders, 16:9, 24fps, 5 seconds.`
- **After (motion-only, positive, single steady state, settings separated):**  
  `Single continuous shot. Static locked camera on a tripod at eye level. The linen curtain lifts slowly inward on a light breeze, billows gently once, then settles back toward the frame. Faint distant courtyard murmur and soft fabric rustle only.`  
  **Settings:** `aspect_ratio: 16:9`, `fps: 24`, `duration: 5s`.
