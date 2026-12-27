### Why it keeps rushing and cutting off

1. **The line is more than twice too long for 6 seconds (main cause).**
   - Your current line is **33 words** (32 space-separated tokens, or ~36 spoken words expanding `Q&A` and `brand-new`) and roughly **54–56 syllables**.
   - At a natural, warm speaking pace (**~2.2–2.5 words/sec**, or ~130–150 wpm), that script needs **~13–15 seconds**—plus ~0.5–1 second of breathing room for an opening beat and a clean ending.
   - Inside a 6-second clip, you only get about **4.5–5.0 seconds** of usable speech. Fitting 33+ words in forces **~5.5–6.6+ words/sec** (~9+ syllables/sec), so the model compresses the delivery and runs out of frames before the final phrase.
2. **Dense clause structure eats extra time.** Commas, the em dash (`—`), and `Q&A` signal mini-pauses and pivots, while multi-syllable clusters (`local historian`, `signed copies`, `every attendee`, `fifteen percent off`) slow articulation right where the clip cuts off.
3. **Inline negative instructions fight natural delivery.** Writing `"no stumbling, no awkward pauses"` inside the main prompt often backfires—video/audio generators handle negations poorly inline, so those words can prime the unwanted artifacts or push breathless, rushed pacing. Use positive phrasing in the prompt (and a dedicated negative-prompt field only if your tool has one).
4. **Loud orchestral music competes with the voice.** `"Loud booming orchestral music"` cues high-energy trailer pacing, can mask consonants/word endings, and clashes with an intimate bookshop reading.
5. **Inline parameters and a fixed seed.** Tags like `4K, vertical, 30fps, 6 seconds, seed 55104` belong in the tool's UI/API settings rather than the prose prompt, and reusing the same seed (`55104`) keeps pulling generations toward the same timing and cadence.

---

### Trimmed replacement line (fits 6 seconds)

> **"Meet Nora Hale Friday at seven for a reading and signed copies."**

- **Length:** 12 words, 17 syllables.
- **Timing:** ~4.5–4.8 seconds at a relaxed conversational pace (~2.5 words/sec), leaving a short lead-in and a ~0.5–1 second closing hold so the last word lands cleanly.
- **What to move off-audio:** Put the remaining details into clean **on-screen text overlays or the post caption**:
  `Linden Shelf · Local historian Nora Hale · New harbor book + Q&A · 15% off for attendees`
  *(If you want every single detail spoken aloud, generate a ~14–15 second clip or split it into two 6-second clips.)*

---

### Fixed prompt

> Static medium close-up of the owner of an independent bookshop standing in front of warm wooden bookshelves, holding up a hardcover novel near chest level and looking directly into the camera. Soft natural window light, calm cozy atmosphere. She speaks directly to camera in a warm, unhurried, conversational voice at a relaxed pace: "Meet Nora Hale Friday at seven for a reading and signed copies." After the final word, she holds a brief, welcoming smile toward the lens. Clean, close-mic dialogue over quiet bookshop room tone, with clear articulation and natural breathing room before and after the line.

*(Keeping the novel at chest level prevents it from blocking lip-sync, leaving "Linden Shelf" off the visual prompt avoids garbled AI background signage, and moving the smile to the end keeps mouth shapes clearer while she talks. Add a subtle acoustic music bed in post if you want music so you control the level.)*

**Generator settings (set outside the prompt):**
- **Aspect ratio:** `9:16` (vertical)
- **Duration:** `6s`
- **Resolution / FPS:** `4K`, `30fps` (or tool defaults if capped)
- **Seed:** Leave unlocked / randomized while testing pacing (drop `55104`)
