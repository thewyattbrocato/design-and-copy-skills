**No—keep it short.** Do not expand this into a formal template with camera specs, lighting diagrams, or a 20-keyword negative-prompt list. Her current draft is already most of the way there and is closer to how modern single-pass image editors actually work.

### Why the longer template hurts

- **Camera specs and lighting diagrams compete with the pixels.** In a text-to-image prompt, specs tell the model what to invent. In a single-pass *edit*, the 1920×1080 source frame already carries the lens compression, exposure, color temperature, and depth of field. Adding guessed specs (focal length, f-stop, Kelvin, diagrams) creates conflicting instructions and invites the model to re-render the frame to match your text instead of the image.
- **20 negative-prompt keywords dilute attention and can backfire.** Most instruction-based editors don't route plain-text negatives through a separate weighted channel—so listing flaws (*no waxy skin, no distortion, no artifacts, no boom...*) puts those concepts into focus and crowds out the one localized edit you care about.
- **Formality doesn't make the model "take it seriously."** Adherence comes from precise location, clean replacement cues, and clear boundaries—not prompt length.

*(Save camera specs and lighting notes for generating shots from scratch, or for briefing a human retoucher/compositor.)*

---

### Review of the current draft

**What works well**
- Opens with tight scope (`Edit only the upper-left corner`).
- Names both parts of the obstacle (`black foam microphone boom tip` and `thin metal arm`) and where they cross the frame.
- Specifies what should replace them (`out-of-focus walnut bookshelf slats and soft warm wall`) rather than leaving the background open to invention.
- Calls out `hair flyaways`—smart safeguard, since editors routinely smooth or clip fine stray hairs during re-encoding.

**Small gaps worth tightening**
1. **Shadow cleanup:** Mention any cast shadow so the model doesn't delete the boom and leave a faint dark smudge behind.
2. **Continuity & slat geometry:** `"Reconstruct"` sounds like inventing a new patch; `"Continue"` tells the model to extend what is already there. Calling out slat spacing and alignment helps keep defocused parallel lines from drifting or warping.
3. **Grain matching:** Without matching existing sensor grain/noise, a freshly patched 1080p corner often looks slightly too smooth compared to the rest of the image.
4. **Blur vs. bokeh:** `"Bokeh"` technically describes out-of-focus specular highlights (light orbs). For wood slats and a painted wall, `"shallow depth-of-field blur"` is more accurate—keep `"bokeh"` only if there are actual background light orbs in that corner.
5. **Aspect/framing lock:** Mentioning the `1920×1080` frame and framing/aspect preservation helps prevent subtle reframing or crop shifts.

---

### Polished brief

> Edit only the upper-left corner of this 1920×1080 frame to remove the black foam microphone boom tip and its thin metal arm extending from the top edge down toward the bookshelf, along with any shadow they cast. Continue the out-of-focus walnut bookshelf slats and soft warm wall seamlessly across the cleared area, matching the surrounding slat spacing and alignment, shallow depth-of-field blur, warm tungsten falloff, and fine sensor grain. Leave the rest of the frame unchanged, preserving the exact framing, color grade, lighting, and the host's face, clothing, and hair flyaways.

*(Note: only keep `"warm tungsten falloff"` if the shot really is warm tungsten-lit, and only add `"bokeh"` back if bright out-of-focus highlights actually sit in that corner.)*

---

### Practical fallback if the frame still drifts

If pixel-exact preservation matters, the reliable fix isn't a longer prompt—many generative editors subtly re-encode the entire image even when told not to:
- **For a still frame:** Use a brush mask/inpaint region if your tool supports it, or drop only the edited upper-left corner back over the original 1920×1080 plate with a soft feathered mask in Photoshop, Premiere, or Resolve.
- **For moving interview footage:** Treat a single-pass clean frame as a patch/clean plate and track it over the shot (or use a dedicated video object-removal pass) rather than re-running a still-image prompt per frame, which will shimmer in motion.
