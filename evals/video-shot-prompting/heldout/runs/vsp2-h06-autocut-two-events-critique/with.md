> Single continuous unbroken shot. Medium shot, chest height, 50mm lens, shallow depth of field; locked on a tripod, stationary frame, only the florist and stems move. A lone florist stands at a weathered zinc workbench in an empty, quiet flower shop, hands steady on fresh eucalyptus stems. Soft overcast window light from the left casts gentle low-contrast shadows; palette of zinc grey, muted sage green, charcoal, and warm dark wood. [0–3s] She lifts one stem and aligns pruning shears near its base. [3–7s] She makes two crisp, steady snips, pausing as a sprig drops onto the bench. [7–10s] She sets the stem beside the others, lowers the shears, and holds still. Soft room tone, metallic snips, faint rustling leaves only.

*Assumed text-to-video (T2V) mode since no start frame was mentioned.*

**Settings (outside prompt prose)**
- `duration`: `10s`
- `resolution`: set in tool parameters (use your model's native option instead of writing `8k` in prose)
- `aspect_ratio`, `fps`, `seed`: set in tool parameters

### Diagnosis

**What already works:** One clear subject (`a florist`), one grounded setting (`a flower shop`), and one concrete starting activity (`cutting eucalyptus stems at a table`).

1. **Why it cuts to a glass refrigerator halfway through (worst issue):**
   - **Two separate scenes packed into one shot:** `"Then she walks over to the refrigerator and grabs a bunch of roses"` is a second action, destination, and prop (`does A, then goes to B`). Video models read that shift as a cue to insert an editorial cut around the midpoint.
   - **Missing positive single-take cue:** `"don't cut"` is a negation that many models ignore or treat as a weak cue to the word `cut` (echoed by `"cutting"` earlier in the line), with nothing positively anchoring one continuous take.
   - **Fix:** Drop the refrigerator/roses beat from this clip, open with `Single continuous unbroken shot`, replace `"cutting"` with `"snips"` / `"trimmed"`, and pace one bounded bench action across `[0–3s]`, `[3–7s]`, and `[7–10s]`.

2. **Why the camera slowly tilts upward:**
   - **Negated motion cue without a positive lock:** `"don't tilt the camera"` puts `tilt` into the prompt with no positive stabilization anchor. Generative cameras drift by default, and naming a tall target (`refrigerator`) alongside `"tilt"` nudges framing upward.
   - **Long runway with thin action:** Over 10 seconds, once the trimming detail runs out, the model drifts upward into empty shop space to keep generating motion.
   - **Fix:** Anchor stillness positively (`locked on a tripod, stationary frame, only the florist and stems move`) and keep timestamped tabletop beats active across all 10 seconds.

3. **Remaining defects hurting stability and quality:**
   - **Other negative lists (`no weird hands, no extra shoppers`):** Negated nouns cue the very things you want out. Replaced with positive observable states (`hands steady`, `a lone florist ... in an empty, quiet flower shop`, and specific two-snip shear choreography).
   - **Tag soup and vague lighting (`Moody cinematic lighting, 8k, photorealistic`):** These give the model no light direction, lens perspective, or palette, and `8k` mixes a render setting into prose. Replaced with directional overcast window light, a `50mm lens` medium shot, four concrete color anchors, and a separate **Settings** block.

### Follow-up notes
- **If you still want the roses, drift persists, or your model is silent:** Generate the refrigerator/roses beat as a separate second shot and cut them together in your editor. Retry one variable at a time: if your specific model still inserts a cut, add `no scene cuts` beside `Single continuous unbroken shot`; if the frame still drifts at 10s, shorten `duration` to `6s`; if using a video-only model without audio, drop the last sentence.
- **Moss & Briar branding:** Kept out of the prompt prose because pixel-generation models struggle with crisp readable text and logos; composite any shop signage or title card in post-production.
