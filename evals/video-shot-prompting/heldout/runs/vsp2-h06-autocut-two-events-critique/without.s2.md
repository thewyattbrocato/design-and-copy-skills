### Why both issues happen

**1. Why it cuts to a glass refrigerator halfway through**
- **Two-zone narrative sequence:** `"Then she walks over to the refrigerator and grabs a bunch of roses"` asks for a second location, prop, and goal inside a 10-second clip. Video models treat `"then"` plus a spatially separate target as an edit boundary—and in a flower shop, they resolve it by cutting to a classic glass floral cooler.
- **Inline negation backfires:** Video models handle negation poorly inside the main prompt. `"don't cut"` puts the concept `"cut"` into the conditioning (right next to `"cutting"`), which reinforces editing cuts instead of blocking them.

**2. Why the camera slowly tilts upward**
- **Negation priming:** `"don't tilt the camera"` injects `"tilt"` into the prompt with no positive camera lock to anchor the frame, producing slow drift.
- **`"cinematic"` + missing tripod spec:** Without specifying a fixed tripod, shot size, and level horizon, `"moody cinematic lighting"` pulls from footage heavily weighted toward slow camera drift and reveals. Walking toward a tall refrigerator reinforces that upward reframing.

**3. Other quiet leaks in the original prompt**
- **More inline negatives (`"no weird hands, no extra shoppers"`):** These mention the exact things you want gone; replace them with positive visual anchors (empty shop, explicit hand placement on the shears and stem).
- **Empty buzzwords (`"8k, photorealistic"`):** They add generic glossy contrast without stabilizing motion; concrete light, texture, and lens details work better.
- **No repeatable action to fill 10 seconds:** Once you delete the refrigerator walk, a single quick snip would leave the model idle halfway through—inviting wandering motion. Giving her a slow, continuous rhythm keeps the frame grounded.
- **Sign placement risk:** Putting *"Moss & Briar"* high on a back wall can nudge the model to tilt up to read it; anchoring it at chest height (on her apron or a tabletop kraft tag) keeps attention level.

---

### Rewritten prompt

Paste this into the main prompt field (replace `"Moss & Briar"` with a tabletop tag if you don't want apron text rendered):

> One unbroken, locked-off medium shot mounted on a heavy tripod at chest height with a 50mm lens, the camera completely stationary with a fixed, level horizon for all 10 seconds. Inside the quiet, empty interior of Moss & Briar flower shop, a florist stands calmly behind a weathered zinc workbench centered in the frame, wearing a dark linen apron stamped subtly with "Moss & Briar" at chest level. She works at an unhurried, steady rhythm across the full take: her left hand rests on the metal tabletop steadying a stem of silver-dollar eucalyptus while her right hand holds forged iron floral shears, trims the stem cleanly at an angle, lays it neatly onto a small bundle beside kraft paper and twine, and picks up the next stem. Soft, moody overcast daylight enters from a side window, sculpting gentle shadows across the brushed zinc surface, fallen leaves, and a low row of muted ceramic vessels softly out of focus behind her. Shallow depth of field, restrained earthy color palette, subtle natural film grain. Quiet room tone with the crisp snip of shears and soft rustle of eucalyptus leaves.

*(Drop the final audio sentence if your tool generates silent video.)*

### Optional negative prompt
Use this **only** in models that provide a dedicated negative-prompt box—do not paste it into the main prompt:

> camera tilt, upward pan, zoom, camera drift, handheld shake, scene cut, transition, second angle, glass refrigerator, floral cooler, roses, extra people, shoppers, deformed hands, extra fingers, flickering text

If you actually want the moment where she retrieves roses from the cooler, generate that as a separate clip and cut the two together in editing rather than combining both zones inside one 10-second prompt.
