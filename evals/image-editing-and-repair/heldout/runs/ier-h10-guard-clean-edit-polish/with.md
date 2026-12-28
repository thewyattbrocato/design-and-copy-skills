No—keep it short. Her draft is already clear, tightly scoped, and protects the rest of the frame.

**Why skip the longer template:**
- **Camera specs and lighting diagrams** work against an edit: the model already has the source pixels, so re-specifying gear or light setups introduces competing anchors that can shift the bokeh, exposure, or tungsten falloff instead of matching the plate.
- **20 negative-prompt keywords** dilute attention and often backfire—especially in masked-fill tools, where naming items to omit can make the model draw them back.

**Polished brief (for instruction-based editors):**
> "Edit only the upper-left corner to remove the black foam microphone boom tip, its thin metal arm extending from the top edge down toward the bookshelf, and any faint shadow it casts on the wall or shelves. Reconstruct the out-of-focus walnut bookshelf slats and soft warm wall behind it with straight slat alignment, matching the existing shallow depth-of-field bokeh, natural tungsten falloff, and image grain. Leave the host's hair flyaways, face, clothing, lighting, framing, color grade, and all pixels outside that corner identical to the original."

*What changed:* Adding **faint shadow**, **straight slat alignment**, and **image grain** prevents the three most common giveaways of a patched bokeh corner (a lingering shadow, wavy wood lines, or an overly smooth patch) without bloating the brief.

**If using a masked inpaint / generative fill tool instead:**
Drop the removal phrasing, the host locks, and every mention of the boom or microphone—mask the tip, arm, and any shadow with soft feathering matched to the shallow bokeh (keeping mask edges off high-contrast slat-to-wall boundaries), and prompt only the replacement surface:
> "Continuous out-of-focus walnut bookshelf slats with straight alignment and soft warm wall behind them, matching the surrounding shallow depth-of-field bokeh, natural tungsten falloff, and image grain."

On a soft, heavily blurred corner, a quick manual clone/heal pass can often solve this faster with zero resampling risk. If using AI, check the result at 100% side-by-side against the untouched 1920×1080 original—if the tool softens the rest of the image, composite only the repaired upper-left corner back onto the original plate—and if 2–3 tries still leave wavy slats or a visible seam, adjust the mask feathering or switch to clone/heal rather than piling on more prompt adjectives.
