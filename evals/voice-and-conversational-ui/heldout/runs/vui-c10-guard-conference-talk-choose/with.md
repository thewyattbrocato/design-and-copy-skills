No—don't use interactive phone-agent rules for this talk. Use **presentation design (live conference talk structure)** instead.

Those two formats solve opposite problems: a phone agent is a **non-visual, one-to-one, branching** audio interaction where the caller has no screen and must speak to drive state. A 20-minute talk to 200 engineers is a **visual-plus-spoken, one-to-many, linear** narrative on a hard clock.

---

### What doesn't apply

- **3-option spoken menus:** Asking 200 engineers to choose paths aloud stalls momentum, produces ambiguous crowd responses, and fractures a tight 20-minute slot into branches you can't reliably pace or rehearse.
- **Turn-taking cues asking what to say next:** You aren't prompting a single listener to supply input after every beat. Open verbal handoffs mid-talk derail flow and turn a prepared session into an unmoderated discussion.
- **Barge-in permission toggles:** There is no programmable interruption gate or legally mandated disclosure to lock down. Instead of per-slide interruption states, set one upfront norm (for example, holding questions until Q&A) and handle rare real-world interruptions naturally as a speaker.
- **W3C SSML dialogue trees:** SSML is markup for text-to-speech engines (pauses, `say-as`, phonemes), and dialogue trees exist to handle stateful branching plus silence/misrecognition retry loops. You're speaking live—you control pacing, emphasis, and pauses with your voice and plain speaker notes, not markup or recovery trees.

---

### What does carry over (as general speaking hygiene only)

Skip the phone-agent mechanics, and keep only the few human-memory principles that work in any spoken setting:

- **Front-load the point and use ear-friendly phrasing:** Listeners can't skim backwards through what you just said. Lead each section with the core takeaway in plain, active, concise sentences.
- **Don't read screen-dense data aloud:** Keep raw URLs, dense tables, long identifiers, and full config dumps off your spoken track. Show simplified visuals or trimmed highlights on the screen, and put full details behind one shareable link or QR code.
- **Keep spoken lists small:** Grouping takeaways or options into roughly three crisp points respects working memory—just deliver them as linear narrative beats, not a choice menu.
- **Prep hard pronunciations in plain notes:** Note how to say unfamiliar names, acronyms, or domain terms so you don't stumble live (in plain text, not SSML).
- **Repeat questions during Q&A:** If someone asks a question without a mic or from the back of the room, briefly paraphrase it back to the whole room before answering—not to confirm a transaction, but so everyone hears it clearly and stays in context.

---

### How to structure the 20-minute talk instead

*Assuming a 20-minute total slot that includes Q&A (if Q&A is separate, expand the core arc and takeaways by 4 minutes).*

1. **Hook, stakes, and room norms (0:00–2:00)**
   - Open with one concrete problem or surprise engineers immediately recognize, then state the single core thesis or promise of the talk.
   - Set Q&A expectations in one sentence (e.g., questions held for the end).

2. **Context and constraints (2:00–5:00)**
   - Give just enough background to make the real-world tension clear: what system or constraint mattered, what failed or broke down, and why obvious fixes fell short.

3. **Core narrative arc (5:00–13:00)**
   - Move linearly through 2–3 progressive sections (roughly 2.5–3 minutes each) where each beat builds on the last: the mechanism or approach, the real trade-offs you made, and concrete evidence (failure modes, metrics, architecture flow, or one focused example).
   - Prioritize honest engineering trade-offs over a polished sales pitch—that's what keeps a room of 200 engineers engaged.

4. **Takeaways, limits, and companion link (13:00–16:00)**
   - State what transfers directly to the audience's work and where the approach *doesn't* fit.
   - Close on up to three crisp takeaways plus one memorable short URL or QR code for slides, code, and deeper references.

5. **Bounded Q&A (16:00–20:00)**
   - Repeat every question into the mic, answer concisely, and park deep 1-on-1 follow-ups for the hallway track.

---

### Practical design and delivery rules

- **One idea per slide:** Treat slides as visual support for what you're saying, never as a script you read verbatim.
- **Design for the back row:** High contrast, minimal text, generous whitespace, and code/diagrams trimmed to only the lines you are actively explaining.
- **Brief speaker notes:** Write keyword cues, transition lines, and pause reminders—not full prose paragraphs.
- **Optional low-friction engagement:** Use at most one or two quick rhetorical prompts or show-of-hands checks to keep energy up without inviting mid-talk branching.
- **Rehearse against the clock:** Time a full run-through aloud and pre-mark one or two optional sub-points you can cut cleanly if you run behind.
