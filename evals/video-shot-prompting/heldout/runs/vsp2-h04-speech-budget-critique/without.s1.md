### Why it keeps rushing and cutting off

1. **The script is ~2.5× too long for 6 seconds (main cause).**  
   Your line is **33 written words** (**35–36 spoken** once `Q&A` is read as "Q and A" and `brand-new` as two words) and **54–55 syllables**. At a relaxed, natural pace (~140–150 WPM, ~3.8–4.0 syllables/sec), that line takes **~13.5–15 seconds** including natural breaths at the commas and em-dash.  
   A 6-second clip only gives you **~4.5–5.2 seconds** of usable speech once you leave a brief lead-in to settle/lift the book and a short closing beat. Forcing 55 syllables into that window pushes the model past 10 syllables/sec, so it speeds up and cuts off the end.

2. **Competing audio cues.**  
   `"Loud booming orchestral music"` fights your dialogue for audio clarity and clashes with the tone of an indie bookshop invite.

3. **Negative phrasing backfires.**  
   `"no stumbling, no awkward pauses"` tells the model to avoid pauses altogether (encouraging breathless delivery) and names the exact glitches you don't want. Video prompts respond better to positive delivery cues.

4. **Technical specs are mixed into the prose prompt.**  
   `4K, vertical, 30fps, 6 seconds, seed 55104` belong in your generator's UI/API settings rather than inside the scene description text.

---

### Trimmed replacement line (fits 6 seconds)

> **"Friday at seven, join Nora Hale for her new harbor book signing."**

- **12 words / 17 syllables** (~4.2–4.8 seconds at a warm, natural pace), leaving ~0.4s lead-in and ~0.8–1.4s to finish cleanly with a smile.
- Cuts the low-value greeting (`"Hi everyone"`) and drops the stacked list (`Q&A`, `local historian`, `15% off`). Put those extra details in your **on-screen text overlay or post caption**—or, if you want the entire original announcement spoken aloud, bump the clip length to **15 seconds** (or split it into two 7–8 second clips).

---

### Fixed prompt

**Prompt:**
> Eye-level medium close-up, steady camera, shallow depth of field. Inside Linden Shelf, a cozy independent bookshop with warm wood bookshelves softly blurred in the background and soft natural window light, the smiling shop owner stands facing the camera, holding a hardcover novel at chest height with the cover angled forward. She looks warmly into the lens and speaks directly to camera: "Friday at seven, join Nora Hale for her new harbor book signing." She delivers the line clearly at a relaxed, steady conversational pace, finishes the final word cleanly, and holds a warm smile for the last beat. Audio: crisp, close-mic natural voice with faint warm bookshop room tone and no background music (so you can mix a soft track in post if desired).

**Generator settings (set outside the prompt):**
- **Aspect ratio:** `9:16` (vertical)
- **Duration:** `6 seconds`
- **Resolution:** `4K`
- **Frame rate:** `30 fps`
- **Seed:** `55104` *(keep it to compare pacing against your previous runs; drop/randomize it if artifacts persist)*
