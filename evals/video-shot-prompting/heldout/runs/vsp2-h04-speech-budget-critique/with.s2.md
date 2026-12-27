### Fixed prompt
*(Assumes text-to-video; no start frame provided.)*

> Single continuous unbroken shot. Medium close-up at eye level, shallow depth of field; locked on a tripod, stationary frame. Inside an independent bookshop, a smiling owner in a forest-green sweater holds a matte slate-blue hardcover novel in front of wooden bookshelves. Soft afternoon window light enters from the left; palette of walnut, cream paper, forest green, slate blue, and amber lamp glow. She lifts the hardcover slightly toward the camera, pauses half a beat, then looks straight into the lens and says in a calm, conversational cadence with crisp enunciation: "Join us Friday at seven for Nora Hale's live reading." She holds her smile for a final beat. Quiet bookshop room tone and faint sleeve rustle only.

### Settings
- `aspect_ratio`: `9:16` (vertical)
- `resolution`: `4K`
- `duration`: `6s`
- `fps`: `30`
- `seed`: `55104`

*(Keep these in your tool/API parameters rather than inside the prompt prose.)*

### Trimmed replacement line (10 words)
> "Join us Friday at seven for Nora Hale's live reading."

For a 6-second clip, budget roughly **2 words per second**—about **10 to 12 words**—so there is brief breathing room at the start and end and the final syllable does not clip.

### Why it keeps rushing and cutting off
1. **Far too many words for 6 seconds:** Your original line is **33 written words** (splitting `book—plus` at the em-dash)—or **36 spoken words** counting `Q&A` as "Q and A" and `brand-new` as two words. Over 6 seconds that is **5.5–6.0 words per second**, nearly **3×** the safe ~2 words/sec pace, forcing the model to speed-read and run out of clip time before `off.`
2. **Loud competing music:** `Loud booming orchestral music` fights speech clarity and pulls lip sync and pacing off a natural conversational cadence. Use soft room tone only during generation and add music in post.
3. **Negated delivery instructions:** `no stumbling, no awkward pauses` tells the model what *not* to do using the exact failure words; many video models ignore negatives or treat those nouns as cues. Replace them with positive direction (`calm, conversational cadence with crisp enunciation`).
4. **Missing take and camera locks:** Without `single continuous unbroken shot` and `locked on a tripod, stationary frame`, takes can drift or rush transitions.
5. **Render specs inside the prose:** `4K, vertical, 30fps, 6 seconds, seed 55104` belong in tool parameters, not prompt text.

### Follow-up notes
- **Put the cut details in post overlays or a second shot:** Add *Linden Shelf*, "local historian," Q&A, signed copies, the harbor book title, and **15% off for attendees** as crisp post-production text overlays (leaving clean lower-frame space if needed) or in a separate 6-second follow-up clip—don't ask the pixel generator to cram them into speech or render tiny readable book-cover/shop signage.
- **If you animate a still instead (I2V):** Delete the visual, wardrobe, lighting, and color descriptions and keep only the tripod lock, lift-and-smile motion, spoken line, and room tone. (If you want a longer line of ~14–16 words, raise `duration` to `8s` in Settings.)
