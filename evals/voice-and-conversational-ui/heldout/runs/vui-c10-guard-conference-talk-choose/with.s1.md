No—don’t use interactive phone-agent rules for a 20-minute conference talk. Those rules solve a completely different problem: guiding a single caller, audio-only, through a branching automated system with speech recognition.

Use **live presentation design** instead: a linear narrative built around one idea per slide, high-signal visuals, concise speaker notes, and dedicated time for Q&A.

---

### What doesn’t apply (and why)

* **3-option spoken menus:** A conference talk to 200 engineers is a one-to-many argument, not a call-routing flow. Asking the room to choose branches kills momentum, wastes precious minutes on coordination, and breaks the coherence of your narrative.
* **Turn-taking cues asking what to say next:** There is no per-slide conversational loop in a 200-person room. Prompting the audience for input at the end of every section invites dead air or derailing tangents. Reserve direct audience interaction for deliberate moments (at most a quick show of hands) and Q&A.
* **Barge-in permission toggles:** These exist to tell a speech recognizer when a caller can interrupt synthesized audio (for instance, allowing skips on routine menus while locking legal disclosures). A human speaker doesn’t manage interruption state flags—you set expectations once verbally (e.g., asking attendees to hold questions until the end) and handle the rare real-time interruption normally.
* **W3C SSML dialogue trees:** SSML is markup for controlling text-to-speech engines (synthesized pauses, pronunciation tags, prosody), and dialogue trees model branching call paths. You are speaking live with natural inflection and pacing, not feeding XML to a TTS engine.
* **Timeout/misrecognition recovery ladders & confirmation read-backs:** Silence handling, re-prompts, and yes/no read-backs guard against automated misrecognition and irreversible actions. None of that exists in a slide talk.

---

### What *does* carry over (principles only)

Only a narrow set of cognitive and ear-friendly fundamentals overlap between spoken UIs and live talks:

* **Working memory limits:** Just like callers, an audience can’t skim backwards through what you just said or read dense paragraphs while listening to you. Keep ideas concise, use plain language, and avoid reading raw URLs, long IDs, hashes, or dense code blocks aloud.
* **Front-loading the core point:** State why the audience should care and what the talk’s thesis is early—don’t bury the conclusion under a long setup.
* **Visual/reference offload:** Put details people need to inspect, compare, or save (links, repos, reference tables, citations) on screen as a clean visual, QR code, or follow-up link instead of reading them verbatim.
* **Chunking into a few digestible parts:** Not as a branching menu, but grouping a 20-minute linear talk into roughly three main sections helps engineers retain the arc.
* **Complementary channels:** Don’t treat slides like a teleprompter. Let slides carry structure, diagrams, or focused evidence while your voice adds reasoning, tradeoffs, and narrative.
* **Deliberate pacing and pronunciation prep:** Noting natural pauses and double-checking unfamiliar names or domain acronyms in plain English in your **speaker notes** helps delivery—no XML needed.

---

### How to structure the talk instead

*Assuming Q&A is included inside your 20-minute slot (if Q&A is separate, expand the core sections by 3–5 minutes):*

1. **Hook, problem, and thesis (~2 minutes)**
   * Open immediately with a concrete engineering failure mode, constraint, or surprising observation the room recognizes.
   * Establish the stakes and state the single core claim or mental model the audience should leave with.
2. **Core linear arc: ~3 focused sections (~11–13 minutes)**
   * Sequence sections logically (for example: *how the problem actually works / mental model* → *implementation, architecture, or tradeoffs* → *what broke, constraints, or lessons learned*).
   * Engineers respond to honest tradeoffs, edge cases, and real failure modes—not hype.
   * Use **one idea per slide** and progressive reveals for complex diagrams or multi-step flows so the audience isn’t scanning ahead while you talk.
   * Keep the spoken pace steady (around 130–140 words per minute as a rough baseline, slowing down around code or architecture diagrams).
3. **Synthesis and takeaways (~2 minutes)**
   * Pull the sections back to 2–3 concrete principles or checks engineers can apply afterward.
   * Close with a visual pointer (short URL or QR code) to the deck, code repo, or references—without reading the URL out loud.
4. **Q&A (~3–5 minutes)**
   * Transition cleanly into questions and set a quick boundary if time is tight (offering hallway follow-up for deep dives).
   * Always repeat or paraphrase each question into your microphone before answering so all 200 people have context.

### Practical execution habits for a 200-person engineering room

* **Speaker notes, not scripts:** Write brief cues, transition reminders, and pause/pronunciation notes so you speak naturally rather than reading sentences.
* **Back-of-room legibility:** Favor large typography, high contrast, and cropped/highlighted code excerpts over full-file screenshots or multi-column tables.
* **Time-checked rehearsal:** Run through the full talk out loud with a timer at least once so you know where you drag or rush, and decide in advance which example can be trimmed if you run long.
* **Live fallback:** Have a static backup (such as an exported PDF or screenshots) ready if live demos, videos, or animations misbehave on conference Wi-Fi or A/V.
