**No — skip the two-column A/V script, memorization, and teleprompter.** For a live 10-minute engineering lightning talk, all three create more risk and friction than they solve:

- **Two-column A/V script:** Built for video shoots and multi-person AV crews where camera cues, B-roll, and voiceover have to lock to the second. For one speaker and 5 slides, it’s overhead that pushes you to perform cues instead of explain a system.
- **Teleprompter:** Creates a stiff cadence and flat eye contact. Engineers in a lightning talk want to hear the person who lived through the migration, not someone reading polished prose. It also breaks down the second timing shifts or the room laughs.
- **Word-for-word memorization:** With a week left, it’s a brittle use of rehearsal time. Under adrenaline, forgetting one phrase can derail your flow while you hunt for the exact next line.

*The one exception:* Write out exact wording for **just three things** — your opening 2 lines, your closing takeaway, and any precise metric or tricky technical claim you don’t want to fumble. A full script only earns its keep for pre-recorded video, strict legal/compliance wording, or a heavily produced keynote with timed stage cues.

---

### What to build instead: a bulleted beat sheet

With 5 slides and 10 minutes, aim for **~8.5–9 minutes in rehearsal** (live talks usually run 10–15% longer). Give each slide **3–5 keyword bullets**, any specific number/story, and **one transition line** into the next slide — not full sentences.

A structure that works well for cron → event queue:

| Slide | Target | Beat |
| :--- | :--- | :--- |
| **1. What broke** | 1.5 min | One real failure mode or incident cron couldn’t survive (missed runs, overlapping jobs, silent failures, thundering herd). End with your thesis in one sentence. |
| **2. Before** | 1.5 min | Simple diagram of the cron setup and *exact* point where it hurt. |
| **3. Why an event queue** | 2.0 min | Why a queue beat smaller fixes (distributed locks, retries, managed cron), plus the main tradeoff you accepted (idempotency, ordering, DLQ, ops overhead). |
| **4. After + gotcha** | 2.0 min | Simple diagram of the new flow + one real migration lesson (dual-running, poison messages, deduplication, cutover surprise). |
| **5. Result + rule of thumb** | 1.5 min | Before/after outcome and when someone *should* still just keep cron. |

Put those bullets in presenter view (or a single index card if there’s no presenter view) and keep the slides visual so you aren’t tempted to read them.

---

### How to prep between now and next week

1. **Lock slides + beat sheet (Days 1–2):** One main point per slide; simplify diagrams until every label is readable from the back of the room.
2. **Do 3–4 timed run-throughs out loud (Days 3–4):** Use *only* the bullets. Let the exact phrasing change each run — that’s how you build recall of the ideas instead of fragility around specific words. Record one pass and listen back once to spot rambling or rushed spots; adjust the bullet, not a sentence.
3. **Cut to ~9 minutes and set a checkpoint (Days 5–6):** Note where you should be on the clock when you hit **Slide 3 (~4:30)**. Decide in advance one detail on Slide 4 you can drop if you’re running behind.
4. **Prep 3 likely Q&A answers:** *"Why not locks/retries or a managed scheduler?"*, *"How do you handle idempotency, retries, and dead letters?"*, and *"What broke during cutover?"*

If you share your rough notes (what broke, what queue you picked, and one migration lesson), I can turn them into the 5-slide beat sheet and transition lines.
