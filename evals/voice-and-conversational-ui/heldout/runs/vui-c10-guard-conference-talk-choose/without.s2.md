**No—don’t use phone-agent rules to structure the talk.** Use a **linear, time-boxed technical conference talk framework** instead (paired with progressive visual slides and one-to-many speaker pacing).

Phone-agent (IVR/voice-UI) rules are designed for the opposite medium: a **blind, half-duplex, 1-on-1 audio channel** where a single caller has no screen and must verbally navigate a branching workflow to complete a task. A 20-minute talk to 200 engineers is a **one-to-many broadcast with a shared visual canvas and a fixed clock**. Applying voice-agent mechanics directly fights the format.

*(The only exception: if your talk is actually **about** voice agents, you can show an SSML snippet or dialogue tree as a visual example on a slide—just don’t use it to run the talk itself.)*

---

### What Doesn’t Apply (and Why)

| Phone-agent rule | Fits a 200-person live talk? | Why it breaks | What to use instead |
| :--- | :--- | :--- | :--- |
| **3-option spoken menus** | No | Menus hide two paths so one caller can pick one. In a room of 200, polling splits attention, lets the loudest 5 people decide for the other 195, and leaves unchosen branches wasted. | **One shared path** promised up front (e.g., cover 3 ideas sequentially for everyone). |
| **Turn-taking cues asking what to say next** | No | Unscripted handoffs create mic-runner delays, awkward silence, and 30–90 seconds lost per exchange. Four or five loops eat a quarter of a 20-minute slot. | **One-way broadcast pacing** plus at most one 5-second zero-speech poll (show of hands) for energy/calibration—without changing your plan. |
| **Barge-in permission toggles** | No | You aren’t a TTS engine running in a loop, and 200 engineers can’t practically interrupt mid-sentence without derailing the room. | **One upfront Q&A contract** (“Hold questions for the final 3 minutes / hallway track”) and an optional passive backchannel (e.g., conference Q&A tool) if available. |
| **W3C SSML dialogue trees** | No | Human speakers don’t read XML prosody/break markup, and branching state machines (with retry/fallback paths) bloat prep, confuse the narrative arc, and break recorded videos or shared decks. | **Linear argument** with plain speaker cues (`[PAUSE]`, `[DROP IF LATE]`) and one pre-planned cut if you run behind. |

---

### What *Does* Apply (The Underlying Principles)

Your teammate’s suggestion points at real human-factors constraints—just wrapped in the wrong protocol. These underlying principles genuinely transfer:

* **Keep chunks to 3 max:** Don’t turn "3" into a spoken menu, but do cap your main takeaways, failure modes, or core sections at **three**. Working memory limits still apply in a conference hall.
* **Explicit signposting:** Phone agents prevent callers from feeling lost; live speakers should do the same with clear transitions (“that’s the failure mode—now here’s the mechanism”) so anyone who zoned out for 15 seconds can rejoin effortlessly.
* **Intentional pauses and vocal emphasis:** Skip SSML tags, keep the habit. A brief deliberate pause after revealing a diagram, surprising number, or punchline lets the room absorb what’s on screen before you keep talking.
* **Progressive disclosure:** Just as good voice prompts avoid dumping a wall of text in one turn, good slides reveal one layer, idea, or line of code at a time rather than putting everything up at once.
* **Spoken-register clarity:** Write talk tracks for the ear—short sentences, active verbs, minimal nested clauses, and sparing jargon—without sounding scripted or robotic.

---

### What Framework to Use Instead

Use a **single-spine technical narrative** (*Problem → Complication → Mechanism → Tradeoffs → Takeaway*) designed around **one idea per visual moment**. Engineers in a 20-minute slot want concrete mechanisms and honest tradeoffs fast, not long bios or theatrical choose-your-own-adventure branching.

#### Suggested 20-minute arc
*(Assumes a 20-minute slot including buffer/Q&A; if Q&A is strictly outside the 20 minutes, give those ~3 minutes to deeper proof or tradeoffs in Section 3.)*

1. **Hook & Contract (0:00–2:00)**
   * Start immediately with a concrete failure, symptom, or surprising result engineers recognize—skip the multi-slide bio and table of contents.
   * State your **one central promise** (what they’ll understand or do differently by minute 20).
   * Set the **Q&A rule** in one sentence. Optionally use a quick show-of-hands check to read the room without branching.
2. **Minimum Context & Why the Default Fails (2:00–5:30)**
   * Establish only the shared vocabulary/baseline the room actually needs (don’t lecture senior engineers on textbook basics).
   * Show the common/obvious approach and isolate the exact constraint or failure mode that motivates your core idea.
3. **Core Argument — 2 to 3 Beats (5:30–14:30, ~3 min each)**
   * Keep a repeatable internal loop for each beat: **claim → concrete example/visual → tradeoff or gotcha**.
   * Include at least one explicit **where this breaks / limitation**—engineering audiences trust tradeoffs far more than victory laps.
   * Use crisp signpost transitions between beats.
4. **Synthesis & Takeaway (14:30–16:30)**
   * Close the loop back to the opening problem.
   * Leave **one memorable mental model** plus **2–3 concrete actions** they can inspect, measure, or try back at work.
   * End on a deliberate closing line—don’t trail off.
5. **Q&A / Buffer (16:30–20:00)**
   * Repeat each question into your mic before answering (most of a 200-person room and any recording won’t hear the asker), and cap answers at ~45 seconds.
   * If you want to respect hard stops without dialogue trees, park deep/edge-case questions for the hallway track or a link.

---

### Practical Execution Rules (Without Writing the Slides)

* **Split the channels:** Let visuals carry architecture, comparisons, cropped code, and anchor phrases; let your voice carry the reasoning, sequence, and nuance. Avoid prose paragraphs—rooms read faster than you talk and tune you out.
* **Build sequentially, not densely:** Step through complex diagrams across multiple visual states rather than dropping everything onto one slide. Measure pacing by *ideas* (12–15 distinct beats max), not total slide count.
* **Design for the back row:** High contrast, large type, and only the few lines of code or config that actually prove your point.
* **Plan checkpoints, not branches:** Pick two clock checks (e.g., halfway and 5 minutes left) and pre-select **one optional example** inside Section 3 that you can drop cleanly if you’re running late—without breaking the story or skipping the ending.
* **Use lightweight notes:** A few scannable cue words per visual plus plain markers (`[PAUSE]`, `[DROP IF LATE]`) beat both verbatim scripts and markup languages.
