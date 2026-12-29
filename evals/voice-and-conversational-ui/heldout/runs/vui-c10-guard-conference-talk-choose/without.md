**Use a different framework.** Interactive phone-agent (IVR/VUI) rules are built for a **1-to-1, audio-only, task-routing loop** where the system doesn’t know what the caller wants yet. A 20-minute conference talk for 200 engineers is the opposite: a **1-to-many, audiovisual, speaker-led narrative** where the audience showed up specifically because *you* have already chosen the best path through the material.

Using phone-agent mechanics to run the room will burn your clock, dilute your point of view, and make the talk feel stalled and unfocused.

---

### Why the Two Formats Don’t Match

- **Channel:** Phone agents rely on serial audio with no persistent screen, so they must speak state and menus aloud. In a conference room, slides carry structure, diagrams, and memory so your voice can focus on reasoning and tradeoffs.
- **Turn cost at scale:** A turn with 1 caller takes seconds. An open turn with 200 engineers triggers hesitation, mic-passing lag, acoustic noise, and capture by the loudest 2–3 people—deadly inside a fixed 20-minute slot.
- **Authority & curation:** Callers want to self-route to *their* task. Conference attendees expect an opinionated, edited arc with honest technical tradeoffs—not a live choose-your-own-adventure.

---

### What Does *Not* Apply (and Why)

| Phone-agent rule | Why it breaks in a 20-min / 200-engineer talk |
| :--- | :--- |
| **3-option spoken menus** | Reading route choices aloud burns time and working memory while signaling you didn’t edit the talk. Visual orientation on slides is far faster than spoken menus, and 200 people cannot jointly pick one branch cleanly. |
| **Turn-taking cues asking what to say next** | Open prompts stall momentum, invite off-topic tangents, and let a vocal minority dictate what the other 197 engineers hear. You lose control of your 20-minute ending. |
| **Barge-in permission toggles** | Barge-in exists in telephony for echo cancellation, endpointing, and letting impatient callers cut off TTS. Switching the room between “interrupt me” and “hold questions” mid-talk creates social friction and awkward silence—engineers won’t know when it’s safe to speak. |
| **W3C SSML dialogue trees** | SSML is XML markup for controlling speech-synthesis engines (pauses, pitch, pronunciation), and dialogue trees encode branching state machines. Humans don’t perform from XML, and branching decks multiply prep and rehearsal work while leaving good material unused. |

*(One narrow exception: if the **subject** of your talk happens to be voice agents or IVR design, a brief audio demo comparing a bad vs. good phone prompt works as a single teaching artifact inside one beat—just not as the architecture of the deck itself.)*

---

### What *Does* Apply (Translated from Voice Design to Live Speaking)

Your teammate’s instinct isn’t completely off—several **underlying human-factors principles** behind voice design genuinely help on stage, once stripped of telephony mechanics:

1. **Working-memory limits (the real reason behind “3 items”):** Instead of 3-option spoken menus, cap your talk at **3 core sections or takeaways** (and 1 idea per visual beat).
2. **Signposting for orientation:** Callers need to know where they are in a flow; conference attendees who glance down at their laptop or notes need the same. Use brief visual section markers or a recurring anchor visual rather than spoken navigation prompts.
3. **Prosody and pausing (the human equivalent of SSML `<break>`, `<emphasis>`, and `<prosody>`):** Skip XML, but deliberately rehearse **pauses after key claims or dense diagrams**, **pace shifts** (slow down for tradeoffs and numbers; move briskly through familiar context), **vocal emphasis**, and **pronunciation of acronyms or proper nouns**. Plain cues in your speaker notes do this cleanly.
4. **Explicit turn norms set *once*:** Like a voice prompt clarifying when to speak, state the room contract once at the opening (whether questions wait until the end, go to a live Q&A tool, or move to the hallway track)—never toggle modes mid-talk.
5. **Graceful fallback instead of branching:** Plan *recovery paths*, not dialogue trees: one pre-marked optional section you can skip cleanly if you’re running 2 minutes late, plus static backup visuals in case a live demo fails.

---

### What Framework to Use Instead

Use a **linear, single-thesis engineering narrative** (often framed as *Situation → Complication → Resolution*, or *Problem → Approach → Tradeoffs → Takeaways*) with **at most one optional accordion cut** for time management.

A 20-minute slot holds roughly **2,400–2,800 spoken words** at a clear technical speaking pace (~120–140 words per minute—slower than casual conversation because listeners need processing time for unfamiliar concepts and visuals). That realistically supports **one core argument** and **two to three supporting sections**.

#### Recommended 20-minute structure

*(First confirm with organizers whether Q&A is inside your 20 minutes or separate; the timing below assumes Q&A is separate or kept to a brief wrap.)*

1. **0:00–1:30 — Hook, promise, and room contract**
   - Open with the concrete engineering pain, failure mode, or surprising observation that makes the room care. Skip long bios and dry table-of-contents readouts.
   - State the single thesis or outcome the audience will walk away with.
   - Set the Q&A norm in one sentence.
2. **1:30–4:00 — Context & complication**
   - Establish just enough shared terminology so engineers across different stacks and seniority levels are oriented.
   - Show why the default or obvious approach falls short (the real constraint, bottleneck, or failure condition).
3. **4:00–15:00 — Core body (2–3 tight sections, ~3.5–4 min each)**
   - Walk one logical arc (for example: constraint → mechanism → tradeoff/gotcha, or naive approach → refined approach → limits).
   - Prioritize **honest tradeoffs, failure modes, and boundaries** (“when *not* to use this”)—engineering audiences tune out pure happy-path stories.
   - Mark one segment in section 3 as your **optional cut** so you can compress by 2 minutes smoothly if needed.
4. **15:00–18:00 — Synthesis & decision heuristics**
   - Compress the talk into **3 concrete takeaways or rules of thumb** engineers can apply Monday morning, paired with clear non-goals or caveats.
5. **18:00–20:00 — Clean landing & Q&A handoff**
   - Finish on your strongest summary point *before* opening questions—never let the talk trail off awkwardly.
   - *If Q&A is inside the 20 minutes*, shift the core body slightly earlier so you finish speaking around **16:00–17:00**, leaving space for 1–2 quick questions; otherwise use the final minute to point people to the hallway track or a reference link.

#### Audience-interaction and visual rules

- **Interaction budget (0–2 low-friction beats total):** Keep the room engaged via **rhetorical questions** (pause 1–2 seconds so listeners commit mentally before you answer) and, at most, **one quick closed show-of-hands** early on to gauge familiarity and calibrate how fast you move through background context—never to choose a different talk branch.
- **Keep critical path independent of the room:** Don’t gate your main argument on audience responses, live mics, or live polling succeeding.
- **Split the workload between voice and visuals:** Let visuals reveal structure, comparisons, and focused architecture or code excerpts progressively (step-by-step builds), so the room follows your pace without walls of text or spoken menus.
- **Rehearse to finish 1–2 minutes under:** Time at least one full spoken run with your pacing and pause notes marked, and test your time-cut skip point once so cutting it on stage feels intentional rather than rushed.

---

### Bottom Line

Keep your teammate’s focus on **low cognitive load, clear signposting, and deliberate vocal pacing**, and drop the **menus, turn-taking prompts, barge-in toggles, and SSML/branching trees**. Run a tight, linear, opinionated technical story where you control the path, visuals carry the structure, and audience interaction stays bounded and low-friction.

*(If you want to map out a specific topic, audience seniority mix, or whether Q&A sits inside the 20 minutes, share those details and I can help tighten the arc.)*
