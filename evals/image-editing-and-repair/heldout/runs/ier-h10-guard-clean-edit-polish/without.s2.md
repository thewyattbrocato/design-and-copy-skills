**No — skip the template, camera specs, lighting diagrams, and 20-keyword negative list.** Her draft is already close to best practice for a single-pass image edit, and bloating it will likely make the result *worse*.

### Why the longer template backfires
* **The model already sees the plate:** Modern instruction-based image editors read the source image directly. They don't need to be persuaded to "take it seriously," and re-describing the shot in formal metadata (focal length, f-stop, Kelvin, lighting diagrams) encourages the model to re-render the whole frame rather than patch the corner. Any tiny mismatch between your spec (say, "f/1.8") and the actual image forces the model to alter surrounding pixels to reconcile the conflict.
* **20 negative keywords cause leakage:** Unlike legacy diffusion UIs with a separate negative-prompt field, conversational editors process every word in the same active context — listing lots of "no X" nouns puts extra concepts into play and dilutes the real instruction. Generic quality negatives like `blurry`, `soft`, or `low detail` also actively fight the out-of-focus background you *want* to match.
* **Short, specific, natural prose wins:** Formal camera specs and lighting setups belong in text-to-image generation or intentional relighting — not cleanup edits on a finished frame.

---

### Review of her current brief

**What's already strong**
* Single, clear spatial target ("upper-left corner") with concrete material/shape/path cues (black foam tip, thin metal arm from the top edge toward the bookshelf).
* Says **what to put back** (walnut slats and warm wall) instead of only saying "remove."
* Smartly calls out **hair flyaways**, which editors frequently smooth or shift by accident.
* Matches the *existing* image instead of inventing metadata.

**Small fixes worth making**
1. **Swap "bokeh" for "blur":** "Bokeh" often nudges models to add circular specular highlight orbs that aren't in a plain wall or slat background.
2. **Add grain/texture continuity:** Matching blur and warmth alone can still leave a noticeably waxy, AI-smooth patch on a 1920×1080 interview still.
3. **Mention slat alignment and conditional shadows:** Tells the model to continue the surrounding geometry and clear any faint shadow cast by the arm without inventing details.
4. **Lock framing and use "unchanged" framing:** Explicitly keeping the 1920×1080 framing guards against subtle crop or aspect-ratio drift.

---

### Polished brief

> In the upper-left corner only, remove the black foam microphone boom tip, its thin metal arm extending from the top edge toward the bookshelf, and any shadow it casts. Reconstruct the area behind it with out-of-focus walnut bookshelf slats and soft warm wall, continuing the surrounding slats' spacing and alignment. Match the existing shallow depth-of-field blur, warm tungsten falloff, and subtle sensor grain. Preserve the exact 1920×1080 framing and keep the rest of the frame unchanged, including the host's hair flyaways, face, clothing, lighting, and color grade.

That follows a reusable four-sentence pattern for cleanup briefs — **target → fill → blend → lock** — in roughly the same length as her original draft.

---

### Practical workflow tips (more effective than extra prompt wording)
* **Use a mask if the tool supports it:** Painting a tight feathered mask over the boom, arm, and edge halo constrains the edit far better than text instructions.
* **Composite back onto the original plate:** No generative prompt guarantees literally untouched pixels outside the corner. For final interview delivery, drop the edited output into Photoshop, DaVinci Resolve, or similar, and mask in *only* the repaired upper-left corner so the host's face, hair flyaways, and grade stay 100% original.
* **If using an older tool with a dedicated negative-prompt box:** Stick to 2–4 targeted terms for the unwanted artifact itself (e.g., `microphone, boom arm, metal rod, hard edges`), and omit anti-blur terms.
