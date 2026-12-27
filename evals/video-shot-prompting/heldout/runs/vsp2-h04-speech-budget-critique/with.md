**Fixed prompt** *(assumes text-to-video with no start image and an audio-capable model)*:

> Single continuous unbroken shot. Medium close-up at eye level, 50mm lens feel, shallow depth of field; locked on a tripod, stationary frame. Inside a quiet independent bookshop, a smiling owner faces the camera before softly blurred wooden bookshelves, leaving uncluttered space at top and bottom. Soft side window light shapes a palette of warm oak, cream, charcoal, muted sage, and deep navy. Opening with a half-beat smile, she lifts a plain navy hardcover novel to chest height and says directly to the lens: "This Friday at seven, Nora Hale reads her new harbor book." She holds steady with a small nod for the final half-second. Quiet room tone, faint cover rustle, calm conversational pace, crisp enunciation.

**Settings** *(set in tool/API parameters, outside the prompt text)*:
- **Aspect ratio:** vertical (`9:16`)
- **Duration:** `6s`
- **Resolution:** `4K` *(if the model caps native output lower, generate at its native resolution and upscale)*
- **Frame rate:** `30fps`
- **Seed:** `55104`

**Trimmed replacement line (11 words)**

> "This Friday at seven, Nora Hale reads her new harbor book."

**Why it keeps rushing and cutting off**

1. **Far too many words for 6 seconds (primary cause).** Your original line is **33 written words** — counting `book` and `plus` separately across the em-dash and `brand-new` as one — and roughly **35 spoken words** once `Q&A` is pronounced `"Q and A"`. In a 6-second clip that forces **5.5–5.8 words per second** with zero room to start or finish. A safe starting point for natural lip sync and clean endings is roughly **2 words per second** (**10–12 words** for 6 seconds), leaving about 0.5–1 second of breathing room across the start and end.
2. **Loud music competing with speech.** `"Loud booming orchestral music"` competes directly with dialogue inside generation and muddies pacing and enunciation. Swap it for quiet room tone and subtle contact Foley, and lay music underneath in post.
3. **Negative phrasing instead of delivery cues.** `"No stumbling, no awkward pauses"` tells the model what to avoid rather than what to perform; many video models ignore negations or echo the negated words. Use positive cues (`calm conversational pace, crisp enunciation`) instead.
4. **Settings and missing shot locks.** `4K, vertical, 30fps, 6 seconds, seed 55104` belong in tool parameters rather than prose, and adding `single continuous unbroken shot` with `locked on a tripod, stationary frame` helps prevent drift and mid-clip cuts. Leaving `Linden Shelf` and cover text out of the prompt also avoids garbled AI-rendered lettering.

**Follow-up notes**

- **Keep the remaining details out of this single take.** Put `Linden Shelf`, `local historian`, `Q&A`, `signed copies`, and `15% off` into clean post-production text overlays in the uncluttered top/bottom margins (or give them a second clip if you want them spoken).
- **If you want her to keep the full script:** split the dialogue across two or three 6–8 second shots (~10–16 words each) instead of forcing it into one 6-second generation. If you are animating a still photo (image-to-video) rather than generating from text, remove the shelf, lighting, and palette descriptions and keep only her motion, the line, audio, and tripod lock.
