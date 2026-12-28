**No — keep it short and plain-language.** Her current brief is already close to ideal for a single-pass edit. Rewriting it into a rigid template would likely make the result *worse*, not better:

- **Formal camera specs and lighting diagrams add competing instructions.** Because an image editor already sees the source 1920×1080 frame, describing focal length, f-stop, or lighting setups introduces extra text targets that nudge the model to re-render or shift exposure/depth of field globally instead of matching the pixels already there.
- **20 negative-prompt keywords usually dilute or backfire.** Most modern instruction-based editors don't take a separate negative prompt field (and even those that do don't benefit from kitchen-sink lists). Inline "no X" lists put those concepts directly into the prompt and steal attention from the actual corner edit. A short, specific preservation clause ("keep the rest unchanged, preserving...") works better.
- **Longer boilerplate doesn't make the model "take it more seriously."** Clarity and locality win; padding lowers the weight on the few words that actually matter.

*(The only time camera/lighting specs earn their keep is generating a shot from scratch—or if a first pass visibly misses the background match, in which case add one targeted correction rather than a full template.)*

---

### Review of her draft

**What already works well (keep):**
- Scopes the edit to one region (`upper-left corner`).
- Names both parts of the object and traces its path (`black foam microphone boom tip and its thin metal arm extending from the top edge down toward the bookshelf`).
- Describes what should *replace* it positively (`out-of-focus walnut bookshelf slats and soft warm wall`).
- Anchors look-matching to the source (`shallow depth-of-field bokeh and natural tungsten falloff`).
- Protects the highest-risk details (`hair flyaways, face, clothing, lighting, framing, or color grade`).

**Small gaps worth tightening:**
1. **Slats and top-edge continuity:** Background lines are the first giveaway in an inpaint. Asking to keep slat spacing and alignment continuous up to the top border prevents warped or faded seams.
2. **Sensor grain / texture:** Cleaned-up corners often look slightly too smooth next to real 1080p footage. One phrase matching the existing subtle grain keeps it from looking pasted in.
3. **Any cast shadow:** If the boom or arm throws even a faint shadow on the wall or slats, explicitly covering *any* shadow avoids leaving a ghost behind.

*(Minor note: keeping `hair flyaways` in the preserve list is sensible if they're near the corner. If the host sits well away from the upper-left corner, it's mostly harmless inside a "keep everything else unchanged" clause—though a mask is far more reliable than wording alone.)*

---

### Polished brief (ready to paste)

> Edit only the upper-left corner to remove the black foam microphone boom tip, its thin metal arm extending from the top edge down toward the bookshelf, and any shadow they cast. Reconstruct the area behind them by continuing the out-of-focus walnut bookshelf slats and soft warm wall cleanly to the top edge, keeping slat spacing and alignment continuous while matching the existing shallow depth-of-field bokeh, natural tungsten falloff, and subtle sensor grain. Leave the rest of the 1920×1080 frame unchanged, preserving exact framing, lighting, color grade, and the host's hair flyaways, face, and clothing.

---

### Production safeguard (beats any amount of prompt wording)

- **Mask it—or composite it back:** If the tool supports a mask, paint tightly over the boom, arm, and any shadow with a soft feather. If it only accepts the full frame unmasked, lay the AI output over the original 1920×1080 plate in your editor and mask just the upper-left corner back in. That guarantees the host, hair flyaways, and grade stay mathematically identical instead of relying on prompt compliance.
- **If this is for moving video (not a still thumbnail):** Don't run a single-pass prompt frame-by-frame—use the cleaned corner as a still clean plate (tracked if the camera moves) so it doesn't shimmer.
