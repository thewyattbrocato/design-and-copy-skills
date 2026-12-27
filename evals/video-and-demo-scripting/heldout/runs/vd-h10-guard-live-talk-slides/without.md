**No—skip the full two-column AV script, verbatim memorization, and teleprompter.**

Two-column AV scripts are designed for **produced video**, where editors and cameras need frame-accurate cues synced to exact narration. For a live 10-minute lightning talk with 5 slides (only 4 transitions), that format creates a lot of overhead with little live payoff. Worse:

- **Memorizing word-for-word makes you brittle.** One tripped phrase, room laugh, or slide hiccup breaks the chain and makes you either freeze or sound robotic.
- **Reading a teleprompter kills room connection.** Even good prompter readers sound slightly detached, lose natural eye contact, and can’t adjust when an engineer in the front row nods or looks confused.

*(The main exceptions: if the talk is actually being recorded as a polished video, if you’re presenting in a non-native language and exact wording cuts anxiety, or if phrasing requires legal/PR precision. Even then, keep it simple rather than a full AV production script.)*

---

### What to write instead: a 1-page cue sheet

If writing prose helps you clarify your thinking, draft it once—then **distill it down before rehearsing** into a short cue sheet (or brief speaker notes):

- **Write verbatim for only 3 spots:**
  1. Your **opening line** (first 15–20 seconds)
  2. **1–2 key punchlines or slide transitions**
  3. Your **closing line** (last 15–20 seconds)
  
  Knowing your exact start, end, and transitions removes most stage anxiety while keeping the middle natural.
- **Use 3–5 word bullet beats for everything else.** Trigger *ideas and concrete stories*, not full sentences.
- **Pin exact facts/numbers** (failure counts, backlog time, migration duration) so you never blank on them.
- **Add target clock checkpoints** next to each slide—that’s the only extra “column” worth having live.

---

### A pacing map for 5 slides / 10 minutes

Aim for **~9:00 in rehearsal**, not 10:00. Live talks run slightly slower, and lightning-talk timers rarely bend.

| Slide | Target Time | Goal / Beat |
|---|---|---|
| **1. Hook** | 0:00–1:30 | Start with the specific failure or pain that forced the change—not background history. |
| **2. Why cron broke** | 1:30–3:30 | The core architectural mismatch (e.g., overlapping runs, silent failures, polling waste, bursty load). |
| **3. The event queue** | 3:30–5:30 | One clean diagram: producer → queue → worker, plus the main trade-off you accepted. |
| **4. One real gotcha** | 5:30–7:30 | The scar tissue engineers care about (idempotency, DLQ/poison pills, ordering, backpressure, observability). |
| **5. Results & rule of thumb** | 7:30–9:00 | Concrete before/after outcome + *when to keep cron* vs. *when to move to a queue*. |
| **Buffer** | 9:00–10:00 | Closing line and cushion for live slippage. |

Since each slide stays up ~1.5–2 minutes, treat slides as **visual anchors** (a diagram, a before/after, one headline metric), not a disguised script the audience reads while tuning you out.

---

### How to prepare over the next week

1. **Talk before you polish.** Set a timer and talk through your 5 slides roughly once into a voice memo. Pull your cue-sheet bullets from *how you naturally explained it*, not how you’d write a blog post.
2. **Do 3–5 full runs out loud, standing up.** Silent reading runs ~2× faster than speaking and gives a false sense of timing.
3. **Record yourself once and watch it back.** It’s mildly painful and very high-leverage: catch rushed explanations, filler loops, and awkward transitions.
4. **Practice keeping going + pick one cut.** Do a run where you don’t restart when you stumble. Pre-decide one detail to drop (usually on Slide 4) if you hit the **5:30** mark behind schedule.
5. **Check the room setup.** Don’t assume presenter view or a visible countdown timer will work—keep your cue sheet on a single index card or half-sheet of paper as backup.
