Both failures come from contradictions and weak negative phrasing inside the prompt—plus a few common video-model training priors.

### Why it cuts to a glass refrigerator halfway through
1. **A two-beat sequence triggers an edit boundary:** `"Then she walks over to the refrigerator and grabs a bunch of roses."` introduces a second action at a second station in a 10-second clip. Models typically split the duration down the middle (~5s per beat) and solve the spatial jump between a tabletop view and a distant cooler by cutting instead of staging a continuous walk.
2. **Unwanted nouns stay active:** If your desired shot is only trimming eucalyptus at the workbench, mentioning `"refrigerator"` and `"roses"` puts them straight into the generation plan.
3. **Ambiguous `"cutting"` + negated `"don't cut"`:** Most video models handle negations unreliably in the main prompt field. Writing `"don't cut"` leaves the token `cut` active—reinforced by `"cutting"` earlier in the sentence—which leans toward both floral cutting and film cuts. `"Trimming"` is cleaner.
4. **Nothing fills 10 seconds at the workbench:** Without small, continuous actions on the table, the model tries to "use up" the second half of a 10-second runtime by inventing a second beat.

### Why the camera slowly tilts upward
1. **Negated `"don't tilt the camera"` primes tilting:** Without a separate negative-prompt field, naming `"tilt"` in the main prompt often fails to suppress—or actively introduces—tilt motion.
2. **No positive lock-off anchor:** The prompt never states what the camera *is* doing (tripod-mounted, fixed height, level horizon, stationary frame edges), so the model defaults to gentle drift.
3. **Vertical motion cue inside the scene:** Moving conceptually from a low horizontal surface (`"table"`) toward a standing figure and an upright fixture (`"refrigerator"`) biases the model to tilt up from the tabletop.
4. **`"Moody cinematic lighting, 8k, photorealistic"`:** In video training data, `"cinematic"` strongly correlates with slow drifting camera moves—especially upward reveals in atmospheric interiors—while `"8k"` and `"photorealistic"` are generic buzzwords that displace concrete physical cues (lens, lighting source, materials, framing).

*(Secondary fix: `"no weird hands"` and `"no extra shoppers"` suffer the same negation leak; describe natural hands and a solo florist directly instead. Also note that `"Moss & Briar"` and `"zinc workbench"` were missing from your original prompt.)*

---

### Rewritten 10-second prompt

Paste this into the **main prompt** field (zero negations, zero trigger words, one continuous workbench loop):

> Single continuous, unbroken 10-second static shot from a locked-off tripod at a fixed chest-level angle, level horizon, and stationary frame edges. Inside the quiet Moss & Briar flower shop, the florist stands alone behind a weathered zinc workbench in a medium shot centered on her torso, forearms, and the tabletop workspace, with the workbench surface spanning the lower third of the frame. Soft, diffused overcast window light enters from the side, casting gentle shadows across the matte brushed zinc, a linen apron, a stoneware pitcher, a folded kraft paper wrap resting flat on the bench, and brass floral shears. In a calm, unhurried rhythm, she selects a silver-green eucalyptus branch from the bundle on the table, steadies the stem with relaxed, natural hands, trims the end cleanly at an angle with the shears, brushes off two lower leaves, and lays the finished sprig flat beside the bundle before reaching for the next stem. A shallow depth of field keeps the dark plaster rear wall softly blurred behind her. Shot on a 50mm lens with subtle natural film grain, deep muted shadows, realistic skin and metal textures, soft sage greens, and cool slate-gray zinc tones.

### Optional field & quick tips
- **If your tool has a dedicated Negative Prompt box**, put exclusions *there* (not in the main prompt):
  `cut, scene change, camera tilt, camera pan, camera zoom, camera drift, handheld movement, refrigerator, roses, extra people, shoppers, deformed hands, extra fingers, text overlay`
- **Watch out for `"Moss & Briar"` signage:** Don't ask for a wall sign above the florist—that gives the model an excuse to tilt upward to show it (and risk garbled lettering). If your model still invents a shop sign because of the name, remove `"Moss & Briar"` from the prompt and keep the rest identical.
- **If a specific model still creeps vertically:** Generate one still image matching that exact locked medium framing first and run it in image-to-video mode with the action paragraph above—anchoring frame 0 locks camera geometry much more reliably than text alone.
