### Why it rushes and cuts off

1. **The line is more than 2× too long for 6 seconds.**  
   Your script is **33 written words / 36 spoken words** (reading `Q&A` as *“Q and A”* and `brand-new` as two words) and **~54 syllables**. At a warm, natural conversational pace (~2.5 words/sec), that takes **~14 seconds**—before accounting for comma pauses, the em-dash (`—`), and longer words like *historian* and *attendee*.  
   In a 6-second clip, you also need ~0.5 s lead-in and ~0.5–0.8 s tail so the last word doesn’t clip. That leaves **~4.5–5.0 seconds of actual speech**—room for roughly **11–14 words (~15–20 syllables)**.

2. **Secondary prompt issues making it worse:**
   - **“Loud booming orchestral music”** fights the dialogue for audio bandwidth, clashes with an intimate bookshop feel, and pushes the pacing faster.
   - **Negative phrasing inside the prompt** (*“no stumbling, no awkward pauses”*) tends to prime video models toward the exact artifacts you’re trying to avoid. Describe the desired delivery positively instead (or move exclusions to a dedicated negative-prompt field, if your tool has one).
   - **Render parameters inside the prose** (`4K, vertical, 30fps, 6 seconds, seed 55104`) are inconsistently parsed as text—set them in your generator’s UI/API controls instead.
   - **Missing pacing and hold cues** give the model no reason to leave a breath at the start or hold after the final word.

---

### Trimmed replacement line

> **“Nora Hale reads and signs her new harbor book this Friday at seven.”**

- **13 words, 17 syllables** (~4.0–4.5 s spoken at a relaxed, warm pace), leaving comfortable room for a brief opening breath and a closing smile.
- Put the dropped details (*Linden Shelf*, *local historian*, *Q&A*, and *15% off*) as on-screen text overlays or in the post caption—or split *Q&A + 15% off* into a second 6-second clip.

---

### Fixed prompt

```text
Static medium close-up of a smiling independent bookshop owner standing in front of warm wooden bookshelves packed with books, holding a hardcover novel steady at chest height and looking directly into the camera. Soft, natural bookshop lighting with a shallow depth of field. After a brief half-second breath, she speaks at a relaxed, warm, unhurried conversational pace, clearly enunciating every word: "Nora Hale reads and signs her new harbor book this Friday at seven." She finishes with a gentle smile and holds eye contact for a beat. Clean, close-mic spoken audio over faint, warm bookshop room tone.
```

**Generator settings (set in controls, not prompt text):**
- **Aspect ratio:** `9:16` (vertical)
- **Resolution / FPS:** `4K` / `30 fps` (or your model’s nearest supported native tier)
- **Duration:** `6 s`
- **Seed:** `55104`
- **Negative prompt (only if your tool has a separate field):** `music, orchestral score, rushed speech, stumbling, cut-off audio, awkward pauses`

*(Add a light acoustic music bed and the “Linden Shelf” branding/signage text in post so the voice stays crisp and the model doesn’t try to render garbled text on a wall sign.)*
