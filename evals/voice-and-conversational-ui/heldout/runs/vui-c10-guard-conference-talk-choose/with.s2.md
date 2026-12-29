**No—don't use interactive phone-agent rules to structure a live conference talk.** Use **presentation design** (a linear, visually supported technical-talk structure) instead.

A phone agent is a **one-to-one, audio-only, turn-based system** solving a routing or task-completion problem. A 20-minute conference talk to 200 engineers is a **one-to-many, visual-plus-voice narrative** with a fixed clock and a bounded Q&A block. Importing interactive voice mechanics adds friction where there is no audio loop to manage.

---

### What doesn't apply (and why)

- **3-option spoken menus & dialogue trees:** Live audiences don't navigate a branching menu. Asking 200 people to pick a branch splits the room, wastes scarce stage time on routing, and breaks narrative momentum.
- **Turn-taking cues asking "what to say next":** Open verbal prompts work when one caller is speaking to an agent; in a 200-person room they produce awkward silence, competing shouts, or scope creep—and shift the burden of pacing from you to the crowd.
- **Barge-in permission toggles:** There is no automated microphone gate or per-turn interrupt policy on stage. Your "interrupt policy" is just one plain social norm stated once up front (for example: *"I'm keeping 4 minutes at the end for Q&A"*).
- **W3C SSML 1.1 markup:** SSML tells a text-to-speech synthesizer how to pause, expand acronyms, or pronounce names. As a human speaker, your natural timing, inflection, and speaker notes replace it completely.
- **Confirmation loops & 3-step no-input / no-match recovery ladders:** You aren't executing irreversible automated transactions or catching speech-recognition errors. If a question falls flat or the room stays quiet, you simply move forward or pivot to a pre-planned example rather than running an error-recovery script.

---

### The small overlap that *does* apply

A few **ear-first clarity habits** transfer cleanly because live speech is still linear and listeners can't rewind you:

- **Respect working memory:** Front-load the point before the supporting detail, and keep spoken sentences short and concrete.
- **Chunk ideas into 3–4 groups:** Organizing your talk around three core sections or takeaways is easy for an audience to hold in their head—the difference is you walk through them in a **linear order**, rather than asking the room to pick one.
- **Offload reference material to visuals:** Never read long URLs, raw IDs, dense config files, or sprawling tables aloud. Put exact numbers, minimal code excerpts, architecture diagrams, and links (or a QR code) on the slide or a companion link; let your voice carry the *why*, the story, and the transitions.
- **Pause and rehearse tricky terms:** Brief pauses after dense visuals help concepts sink in, and quick pronunciation notes in your speaker notes prevent stumbling over unusual acronyms or project names—no markup needed.

---

### How to structure the 20-minute talk instead

Aim for **15–16 minutes of talk + 4–5 minutes of Q&A** (or 18–20 minutes of talk if Q&A happens in a separate slot—confirm with the organizers). At a comfortable technical-talk pace of roughly 120–140 spoken words per minute, leave deliberate breathing room around diagrams and code.

#### Core deck rules
- **One idea per slide** (or one progressive diagram build). If a slide tries to prove two things, split it.
- **Scannable visuals, not paragraphs:** Slides should reinforce what you say in two seconds from the back row, not double as a handout you read verbatim.
- **Concise speaker notes:** Keep talking points, transitions, pronunciation reminders, and time checks in your notes rather than a rigid word-for-word script.
- **Deterministic audience interaction:** With 200 engineers, stick to 1–2 quick, low-friction checks (such as a fast show-of-hands poll) instead of open floor negotiation.

#### Suggested time-boxed arc

1. **Opening — Hook & Stakes (0:00–2:00)**
   Start with a concrete engineering failure, tension, or surprising observation—not a long bio or table of contents. State your single thesis, what the audience will walk away able to do, and your Q&A timing in one sentence. *(Optional: one quick show-of-hands poll to gauge the room's baseline.)*
2. **Framing — Context & Boundaries (2:00–4:30)**
   Define the problem, the constraints, and what is *out of scope* so skeptical engineers immediately know when your approach applies and when it doesn't.
3. **Body — Three Linear Sections (4:30–13:30, ~3 min each)**
   Move cleanly from **mechanism → real example → trade-offs**:
   - Lead each section with the claim.
   - Support it with one crisp artifact (a simplified diagram, short diff/snippet, or concrete metric/incident).
   - Address limitations and failure modes honestly—senior engineers lose trust faster from hand-waving than from real constraints.
4. **Close — Synthesis & Next Step (13:30–15:30)**
   Wrap with 3 concise takeaways, one concrete decision rule or first step they can try back at work, and a single link/QR code pointing to full code, references, and slides.
5. **Q&A & Buffer (15:30–20:00)**
   Repeat each audience question into your microphone before answering so the whole room can follow, keep each answer tight (30–60 seconds), and park deep edge cases for the hallway track afterward. Plan one closing line in case Q&A ends early or gets cut off on time.

#### Quick pre-talk checks
- Do one full timed run-through **out loud** with your speaker notes, cutting material wherever you feel forced to rush.
- Check code and diagram contrast/font size as if viewed from the back of the room, and keep static backups ready if you plan any live demo or rely on venue Wi-Fi.
