Both glitches come from the prompt asking for things it then tries to forbid, while relying on words that steer video models toward cuts and camera movement.

### Why it cuts to a glass refrigerator
1. **Two locations in one 10-second prompt.** `"Then she walks over to the refrigerator and grabs a bunch of roses"` introduces a second story beat in a different part of the shop. In video training data, a `"then [walks to new location]"` transition inside a short clip is most often resolved with a midpoint hard cut rather than a slow, unbroken walk across the room.
2. **Inline negation activates what you ban.** Most video models treat negative phrasing weakly (or invert it) inside the main prompt. `"don't cut"` keeps the concept of a `cut` active in attention—especially paired with `"cutting"` in the opening sentence.
3. **Contradiction with your actual goal.** Your prompt literally asks for the refrigerator and roses even though you only want the eucalyptus workbench shot.

### Why the camera slowly tilts upward
1. **`"don't tilt the camera"` puts `"tilt"` in the prompt.** Without a positive anchor keeping the camera motionless, mentioning `tilt` primes the model to generate vertical camera motion.
2. **Buzzwords pull toward drifting camera moves.** `"Moody cinematic lighting"` carries a strong bias toward slow tilts, pushes, and reveals learned from film footage. Meanwhile `"8k"` and `"photorealistic"` are still-image tags that don't ground the camera or physical textures.
3. **The fridge beat demands vertical headroom.** Preparing to show a florist walking to a tall refrigerator pulls framing upward away from the workbench and toward eye level.
4. **Same negation trap on details.** `"no weird hands, no extra shoppers"` keeps those concepts in the positive prompt instead of describing steady hands and an empty shop (or moving unwanted items into a dedicated negative-prompt field).

*(One extra pitfall: leaving the brand name `"Moss & Briar"` literally in the video prompt can make the model invent a hanging sign and tilt up to show it—usually with garbled text. Translate the brand into materials and colors instead.)*

---

### Rewritten prompt (single unbroken 10-second shot)

> A single, continuous 10-second take inside a quiet, intimate botanical flower shop. A static camera sits on a locked tripod at counter height, angled slightly downward with fixed framing and a level horizon from start to finish. A lone florist in a dark olive linen apron stands behind a weathered brushed-zinc workbench, her torso and hands centered in the frame. She works calmly at the table, holding brass floral shears in her right hand and a bunch of silver-dollar eucalyptus in her left, slowly trimming individual stems at an angle and laying each freshly clipped sprig flat across the zinc surface. Scattered leaves, damp twine, a stoneware pitcher, and dark ceramic vessels rest beside her on the counter. Soft, diffused overcast daylight falls from a side window, bringing out cool metallic highlights on the zinc, muted mossy greens in the foliage, and gentle shadows across dark timber shelving softly out of focus behind her. Clean natural color, 50mm lens with shallow depth of field locked on her steady hands and the eucalyptus stems, and subtle natural film texture. The unhurried motion of her hands, the brass shears, and the gently shifting eucalyptus leaves provides all movement inside the motionless frame.

### Dedicated negative prompt *(only if your model has a separate field for it)*
```text
camera tilt, pan, drift, zoom, scene cut, jump cut, hard cut, refrigerator, glass cooler, roses, wall signage, text, extra people, shoppers, deformed hands, extra fingers, flickering
```

### Practical tips to lock it down further
- **Split the fridge beat into Shot 2.** If you still want roses from the cooler in your final video, generate that as a separate clip and join them in your edit.
- **Avoid `"Moss & Briar"` as prompt text** unless you're using an image-to-video starting frame that already shows approved branding on an apron, stamp, or tag.
- **Use hardware/UI controls if available.** A model's built-in **static/locked camera** toggle or **first-frame image input** holds pitch and framing far more reliably than text alone.
- **Keep `"cutting"` out of the text.** Using `"trimming"` and `"clipped"` avoids repeating the word `"cut"` anywhere in the positive prompt.
