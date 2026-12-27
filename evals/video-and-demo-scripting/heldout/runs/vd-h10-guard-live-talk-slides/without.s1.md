**No — skip the word-for-word two-column AV script, memorization, and teleprompter.**

For a live 10-minute engineering lightning talk, that format works against you:
- **It sounds read, not told.** Engineers tune out scripted delivery quickly, especially on a real-world "why we switched" story where natural phrasing and honesty build credibility.
- **Memorization is brittle.** Drop one sentence under adrenaline and your mind blanks, because you memorized exact words instead of the logic.
- **Teleprompters are rarely practical** at lightning talks, lock your eyes away from the room, and prevent you from adjusting if you get a laugh or a time-warning card.
- **It's over-engineered for 5 slides.** Five slides across 10 minutes is only ~2 minutes per slide. Writing, memorizing, and timing ~1,300 words takes way more effort than it returns.

*(A two-column AV script earns its keep for pre-recorded/edited videos, tightly cue-synced product demos or broadcast keynotes, or compliance-reviewed talks — not a live 10-minute team war story.)*

---

### What to do instead: a 5-slide cue sheet + rehearsed transitions

Script **only two moments word-for-word**: your **first 30 seconds** (kills nerves and stops rambling) and your **last 20 seconds** (avoids trailing off with "uh, yeah, that's it").

For everything in between, write just **3 lines of notes per slide**:
1. **Core point (1 sentence):** The one thing the audience should remember from this slide.
2. **3–4 anchor beats:** Short phrases, concrete incidents, or exact numbers — not prose. *(Add an inline `[click]` tag only where a slide build reveals something.)*
3. **Transition line (1 sentence):** The exact bridge to the next slide. This is what makes an unscripted talk feel tight and effortless.

---

### Suggested 5-slide spine (aim for 8:30–9:15 in practice)

Live delivery almost always runs ~10% slower than solo rehearsal, so target **~9 minutes** to leave breathing room for a 10-minute slot:

| Slide | Time | Focus | Visual |
|---|---|---|---|
| **1. The Hook** | `1:00–1:30` | One real failure that broke cron + your thesis ("why we moved from polling on a clock to reacting to events"). | The incident snapshot, alert spike, or single bold line |
| **2. Cron World** | `2:00` | How it used to work and the 2–3 real limits you hit (overlapping runs, no backpressure, blind retries, lag). | Simple diagram of the cron setup + failure points |
| **3. Event Queue** | `2:00` | The mental-model shift (time-based batch → event-driven) and what the new path looks like. | Side-by-side / updated diagram (producer → queue → consumer) |
| **4. Trade-offs** | `2:00–2:30` | What got *harder* (duplicates/idempotency, ordering, DLQs, observability, migration) and how you handled it. | 3 short trade-off pairs: new problem → mitigation |
| **5. Verdict** | `1:30` | 1–2 real outcomes + when cron is *still* the right choice + crisp closing takeaway. | Before/after stat or a simple "Cron vs. Queue" rule of thumb |

*Tip:* Because each slide stays up for ~2 minutes, make the slides **visual anchors** (diagrams, timelines, before/after comparisons, a single chart) rather than bullet lists the room finishes reading in 15 seconds. Put exact numbers you might blank on directly on the slide so you never have to memorize them.

---

### A realistic 1-week prep schedule

- **Days 1–2 (Structure):** Sketch the 5 slides, draft your cue sheet, and write your exact opener, closer, and 4 transition lines. Add a single **cut rule** in your notes (e.g., *"If past 5:00 at Slide 3, drop the migration anecdote"*).
- **Day 3 (Ugly run):** Speak the talk out loud twice with a timer — **do not stop to restart.** Note where you ramble, search for a word, or repeat yourself, and simplify the cue/slide instead of scripting more prose.
- **Day 4 (Listen once):** Record one run on your phone and listen back *once* for filler habits, undefined jargon, and rushed sections. Tighten transitions.
- **Days 5–6 (Stand and deliver):** Do two full runs standing up, glancing only at your 5-slide thumbnails/cues. Confirm you land between **8:30 and 9:15** and say the words slightly differently each time (that's proof you know the story, not a script).
- **Day before:** One calm run-through (or just opener + transitions + closer). Freeze the slides, check aspect ratio/fonts/clicker if possible, and stop editing.

If you want to drop in a few rough bullets (the incident that triggered the move, what queue you picked, the messiest trade-off, and any numbers), I can draft your 5-slide cue sheet with the scripted opening, closing, and transitions.
