You can fix all three jarring seams using only the room tone, ambience, and clip handles already in your footage—no music, no re-recording, and no transition effects needed. Assuming a calm, observational documentary tone at your current `02:15` runtime (`135 s`), the issue comes from audio-seam drops and picture/sound cuts landing on the exact same frame across starkly different spaces.

### Seam-by-seam plan

| Timeline point | What goes wrong now | Editorial fix | Starting overlap / fade |
| --- | --- | --- | --- |
| **[00:24–00:26]** (cough cut, same room) | 2 s of digital zero breaks the fluorescent hum and fan noise | Fill continuously with matching indoor room tone; optionally tighten gap if the shot is static | ~1–3 frame (~20–100 ms) constant-power micro-crossfades at splice edges |
| **[00:55]** (indoor room → outdoor kiln shed) | Clipped `'t'` tail, sliced breath, simultaneous audio/video hard cut | Restore tail & breath from clip handles, then **J-cut** the kiln-shed ambience in before the picture cut | Incoming shed bed enters ~0.5–2 s early (~00:53–00:54.5), fading up gently |
| **[01:40]** (outdoor kiln shed → indoor room) | Loud hiss/rumble cuts dead into quiet room, making it sound hollow | Cut picture on Mateo setting the mug down, **L-cut** the shed ambience out over the return, and match the opening room-tone level | Outgoing shed bed trails ~1.0–2.0 s past the cut (~01:40–01:42) |

---

### 1. Checkerboard your audio tracks first
Before touching individual edits, separate the wheel-throwing room (dialogue + indoor bed) and the outdoor kiln shed (dialogue + shed bed) onto alternating audio tracks. That lets fades overlap naturally without one clip choking the other, and lets you run a single continuous wheel-throwing room-tone bed straight through the indoor scenes.

### 2. Patch the silence hole at [00:24–00:26]
- **Lay matching room tone across the gap:** Pull a clean 2+ second stretch of just the fluorescent ballast hum and ceiling fan air noise (no speech, bumps, or clothing rustle) from elsewhere in the wheel-throwing footage. Run it underneath `[00:24–00:26]`—or softly beneath the whole `[00:00–00:55]` section—so the room never snaps to digital zero and back. On headphones, a steady floor disappearing is what reads as a glitch.
- **Keep splice fades short:** Put ~1–3 frame (~20–100 ms) constant-power micro-crossfades on the dialogue splice edges at `00:24` and `00:26` to remove clicks. Avoid long wide overlaps over two stacked copies of the steady hum and fan noise, which briefly double the noise floor.
- **Check whether the full 2 seconds earns its hold:** The close-up of his hands holding the mug already hides the visual splice as a neutral cutaway, so you don't need a punch-in or extra shot. If his hands are moving meaningfully (turning the mug to show a detail), hold the beat long enough for the motion to finish cleanly without double-action replay. If the hands are nearly static, tightening that pause down to roughly **0.3–0.6 s** (after a finished thought) or **0.6–1.0 s** (before a new beat) keeps the moment natural rather than stalled—bringing total runtime from `02:15` down to roughly `02:13.5–02:14` (`24 + [0.5–1.0] + 29 + 45 + 35`).

### 3. Smooth the indoor-to-outdoor turn at [00:55]
- **Restore the ending of "iron spot":** Extend the outgoing dialogue OUT point past the final `'t'` (if handle exists) by roughly **0.3–0.6 s** so the consonant release and indoor room decay ring out naturally before the cut. Add a ~1–3 frame (~20–100 ms) micro-crossfade on the dialogue clip tail so it never ends on a hard edge. Because this is a major location change, leaving **~0.6–1.0 s** of breathing room after the finished word helps the viewer reset before the shed begins.
- **Restore Mateo's breath on the incoming line:** Pull the kiln-shed dialogue IN point back to recover the full natural inhale (roughly **0.15–0.25 s**) before his first word. If the raw clip cut right into the syllable with no earlier handle, add a gentle ~20 ms fade-in to soften the sharp consonant start.
- **Lead with sound (J-cut):** Bring *only* the outdoor kiln-shed ambience—the propane burner hiss and distant road rumble, not Mateo's next line—in **~0.5–2 s before** the picture cuts (around `00:53–00:54.5`). Ease it up gradually underneath the tail of "iron spot" while easing the indoor hum/fan down slightly, keeping the `'t'` clearly intelligible above the rising hiss. Let the picture cut at `00:55` land once the ear has already registered the outdoor space—which also cushions any visual eye-trace jump from the indoor bench to the covered shed.

### 4. Take the hollow drop out of [01:40–02:15]
After 45 seconds of loud broadband burner hiss and road rumble, your ears calibrate upward; snapping straight back into a quiet room creates an instant vacuum.
- **Cut on action and trail the shed bed (L-cut):** Place the `01:40` picture cut during Mateo's physical motion as he brings the fired mug toward the worktable (trimming any repeated fraction of the motion so it doesn't play twice). Keep the kiln-shed ambience playing past the picture cut for roughly **1.0–2.0 s** (`01:40–01:42`), tapering it smoothly down while the mug settles indoors.
- **Match the opening indoor room tone:** Fade the *exact same* wheel-throwing room tone (same ballast hum and fan level as `[00:00–00:55]`) softly up under that tapering shed bed so the floor settles onto a familiar texture instead of hollow emptiness. Double-check that the `[01:40–02:15]` recording's room tone isn't noticeably quieter or differently filtered than `[00:00–00:55]`; if it is, letting your continuous extracted room-tone bed carry the gap fixes the tonal mismatch instantly.
- **Let the mug touchdown anchor the return:** Time the shed bed's fade so it clears right before—or just as—the fired mug meets the worktable, keeping that real recorded contact sound crisp with a brief calm hold (~0.3–0.6 s or longer) afterward to close the scene.

---

- Check raw **clip handles** around `00:55` before locking the overlap: if there is no recorded tail past `'t'` or pre-roll before Mateo's breath, pull the indoor decay from the room-tone patch and tighten the J-cut purely to ambient hiss/rumble from elsewhere in the shed clip.
- If the `[00:24–00:26]` close-up shows continuous hand movement vs. a static hold, let that decide whether you keep the full `2 s` (`02:15` total) or tighten it toward `0.5–1.0 s`.
