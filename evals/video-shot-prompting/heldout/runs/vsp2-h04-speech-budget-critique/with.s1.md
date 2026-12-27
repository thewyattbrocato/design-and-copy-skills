**Fixed prompt (text-to-video)**

> Single continuous unbroken shot. Medium close-up at eye level, normal 50mm lens feel, shallow depth of field; locked on a tripod, stationary frame. Inside an independent bookshop, a smiling owner looks directly at the camera before wooden bookshelves, holding a hardcover novel upright at chest height. Soft natural window light enters from the side across warm oak shelves, cream walls, muted green, and burgundy book spines. She pauses briefly, raises the novel slightly, and speaks in a warm, measured conversational pace with crisp enunciation: "Join us Friday at seven for Nora Hale's live reading." She settles into a gentle smile for a half-beat. Quiet bookshop room tone and soft cover rustle only.

**Settings** (outside prompt prose)
- `aspect_ratio`: `9:16` (vertical)
- `duration`: `6s`
- `resolution`: `4K`
- `fps`: `30`
- `seed`: `55104`

**Trimmed replacement line (10 words)**

> "Join us Friday at seven for Nora Hale's live reading."

At roughly 2 words per second (10–12 words in 6 seconds), this leaves about a half-beat of breathing room at the start and end so the opening and closing syllables are not clipped.

---

**Why it keeps rushing and cutting off**

1. **The script is ~3× too long (main cause).** Your original line is **33 words** (splitting `book—plus`; roughly **36 spoken words** once `Q&A` and `brand-new` are read aloud). Fitting that into 6 seconds forces ~5.5–6 words per second, well past the ~2 words/second budget for clear, unclipped generated speech.
2. **Loud competing music drowns speech.** `Loud booming orchestral music` fights the voice track for clarity and lip-sync priority. Use quiet room tone and subtle contact Foley during generation, then layer any music gently underneath in post.
3. **Negated delivery cues backfire.** `no stumbling, no awkward pauses` tells the model what to avoid instead of what to do; many video models ignore negations or treat those words as cues. Replace them with positive phrasing (`warm, measured conversational pace with crisp enunciation`).
4. **Missing single-take and camera locks.** Without `single continuous unbroken shot` and `locked on a tripod, stationary frame`, models can drift or cut mid-line.
5. **Render specs mixed into prose.** `4K, vertical, 30fps, 6 seconds, seed 55104` belong in tool parameters, not inside the prompt text.

**Follow-up notes**
- Put the cut details (`Q&A`, `signed copies`, `15% off`, `brand-new harbor book`) plus any crisp `Linden Shelf` signage or exact hardcover title/logo into post-production text overlays (or a second 6-second shot for the extra offer) — generative video won't reliably render small, exact readable text from prose alone.
- This assumes **text-to-video (T2V)**; if you start from a still photo (**image-to-video**), drop the static owner, shelves, and lighting descriptions and keep only the motion, spoken line, camera lock, and audio.
