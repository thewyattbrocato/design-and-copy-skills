> Single continuous unbroken shot. Medium shot at eye level, shallow depth of field; locked on a tripod in a stationary frame as only the florist moves. Alone in a quiet, empty flower shop, a florist stands at a brushed zinc workbench trimming eucalyptus stems with steel shears. Cool directional window light falls from the left into deep, soft shadows; palette of brushed zinc gray, sage green, charcoal, and dark weathered wood. [0–3s] With steady hands, she isolates one stem above the bench. [3–7s] She makes one clean snip and lays the trimmed stem beside the bundle. [7–10s] She lifts a second stem and pauses calmly. Quiet room tone, crisp shear snip, and soft leaf rustle only.

**Settings** (set outside the prompt prose):
- `duration`: `10s` (drop to `5s–6s` if drift persists)
- `resolution`: highest native option in your tool (upscale separately if you need 8K)
- `aspect_ratio`: set in tool UI
- `fps`: `24`

*Assumed mode: text-to-video (no start frame supplied), medium eye-level framing, audio-capable model.*

### Diagnosis

What already works in your draft: the single flower-shop setting, clear subject, and concrete opening action (`cutting eucalyptus stems`) give a usable core.

Issues, worst first:

1. **Why it cuts to the glass refrigerator:** `"Then she walks over to the refrigerator and grabs a bunch of roses"` packs a second event and a second location into one shot. Video models usually resolve a `"does A, then goes to B"` jump by inserting an auto-cut halfway through, and `"don't cut"` is a negation that rarely stops it. **Fix:** keep the prompt on trimming at the zinc workbench only, and open with `Single continuous unbroken shot.`
2. **Why the camera slowly tilts upward:** `"don't tilt the camera"` puts the word `tilt` into the prompt with no positive stillness lock, and `"Moody cinematic lighting"` gives no shot size or mount instruction—so across 10 seconds the model adds default camera drift. **Fix:** specify eye-level medium framing and reinforce stillness positively (`locked on a tripod in a stationary frame as only the florist moves`).
3. **Negated element lists (`no weird hands`, `no extra shoppers`):** Many video models ignore negations or treat the negated nouns as cues to include them. **Fix:** rewrite to observable positive states (`steady hands`, `Alone in a quiet, empty flower shop`).
4. **Quality tag soup and vague mood phrasing (`8k`, `photorealistic`, `Moody cinematic lighting`):** `8k` belongs in tool parameters or upscaling, and generic tags do not describe light direction, shadow quality, or materials. **Fix:** name the light source/direction (`Cool directional window light... from the left into deep, soft shadows`) and four concrete color anchors.
5. **Unpaced 10-second duration:** One open-ended verb (`cutting`) over 10 seconds gives the model extra runway to wander or invent a second event. **Fix:** break the single action into bounded `[0–3s]`, `[3–7s]`, and `[7–10s]` beats at the same bench.

### Follow-up notes

- **One-variable retries:** If a 10-second take still drifts, change only `duration` down to `5s–6s` first. If your specific model still inserts cuts despite the unbroken-shot cue, add `no scene cuts` right after `Single continuous unbroken shot.` If your tool is video-only, delete the final audio sentence.
- **Brand text and the roses beat:** Composite any **Moss & Briar** signage or logo in post-production rather than asking the video model to generate crisp lettering, and film the refrigerator/roses action as a separate Shot 2 joined in the edit.
