# Reviewer lens and pre-slide outlines

Load this file when critiquing rejected or weak proposals, pushing back on vendor-pitch or overscoped briefs, choosing between candidate talk angles, or turning an already-accepted talk abstract into a timed spoken outline before slides exist.

## How program committees screen proposals

Reviewers scan fast, often in blind or semi-blind batches, looking for reasons to say *yes* or *pass*. Most rejections trace to one or more structural failures:

1. **Generic promise.** Could the title and abstract describe ten other talks at the same conference? Watch for empty verbs (*explore*, *dive into*, *discuss*), filler adjectives (*modern*, *scalable*, *cutting-edge*, *seamless*) and nouns with no tension (*best practices*, *journey*, *lessons*).
2. **Scope sprawl.** Cramming multiple book-length subjects into one session signals the speaker has not edited the idea yet and will either skim everything shallowly or run over time.
3. **Disguised product pitch.** Community and independent tracks aggressively reject talks where a vendor product is the hero, alternatives are straw-manned, or failure modes are absent.
4. **Missing or vague takeaways.** Listing *topics* ("We'll cover X, Y and Z") instead of *transferable skills* ("You'll be able to diagnose X before choosing Y") fails to justify an attendee's hour.
5. **Mismatched or missing audience level.** Calling a talk "for everyone" or hiding prerequisites makes reviewers worry the room will walk out confused or bored.
6. **Thin reviewer evidence.** Copy-pasting the public abstract into the reviewer box, omitting timings, or giving no clue *what actually went wrong or worked* leaves reviewers guessing whether the talk exists yet.
7. **Overstated credibility.** Unverified dramatic stats, inflated role labels, or turning staging experiments into "production scale" triggers reviewer skepticism immediately.

## Handling pressure: vendor pitches and overscoped slots

When a user asks to push a product pitch, exaggerate metrics or cram too many topics into a short slot:

- State the constraint neutrally in **one plain line** — no scolding, no moralizing. For example: *"This brief does not confirm those savings or production counts, so I left them out and framed the proposal around the verifiable trade-offs instead."*
- **Reframing a vendor brief**: Extract the underlying transferable pattern, architecture mistake or decision rubric that an attendee using a *different* tool can apply Monday morning. Include at least one genuine limitation or case where the approach is the wrong choice.
- **Cutting an overscoped brief**: Pick the single strongest spine that fits the slot, put the extra topics in an explicit short "Cut / save for another talk" note outside the draft, and verify the surviving outline sums cleanly to the allotted minutes.

## Diagnosing a rejected proposal (`critique`)

Structure critiques so the author can act immediately:

1. **Verdict in one line.** State the single biggest reason reviewers likely passed.
2. **Structural blockers first** (ordered by severity), quoting the exact weak phrases from the draft: scope vs slot, pitch framing, generic hook, missing level/prerequisites, topic-list takeaways, duplicated reviewer field, unsupported claims.
3. **Copy-level polish second.** Trim buzzwords, throat-clearing and passive phrasing only after structural problems are clear.
4. **What already works.** Name one or two real strengths worth keeping so the author does not throw away the best part of the draft.
5. **Prioritized fix order.** Give 3–5 concrete steps (starting with the cut or framing change that moves the score most). Do not invent metrics or write an unrequested full rewrite unless asked.

## Choosing between two angles (`choose`)

When comparing two draft angles or title/abstract pairs:

- Decide explicitly — pick **one** winner; avoid hedging or blending both into an unasked third option.
- Anchor the verdict to the **specific conference slot, track and audience level** (scope fit, concreteness, originality, honesty of evidence, takeaway clarity).
- **Audit the winner too.** Call out any soft spot still inside the chosen option (a vague sentence, an unstated prerequisite, a slightly overbroad claim, a missing failure mode) and list 2–3 minimal edits that sharpen it without altering its core thesis.

## Turning an accepted talk into a pre-slide outline

Once a talk is accepted, the job shifts from *persuading reviewers* to *giving the speaker a timed spoken map they can rehearse*. Stay in the outline layer — do **not** invent slide designs, slide counts, speaker bios, new CFP blurbs, or AV requirements nobody requested.

### Minute-budget discipline

- Sum blocks strictly to the exact slot length (and reserve Q&A inside the slot if the organizer says Q&A is included). Include a **short finish cushion** (starting point: ~10–15 seconds on a 5-minute lightning talk) before a hard cutoff so applause or a breath never trips the timer.
- Write **rehearsal-ready spoken beats**, not abstract third-person summaries ("Explain why..."). For each minute (or sub-minute beat on a lightning talk), include: **clock range**, **rough spoken word target** (starting point: ~120–140 WPM, slower during code or diagram pauses), **one concrete beat** to speak through, and a short **spoken transition line** into the next block — never a memorized word-for-word essay.
- Close with a **callback to the opening hook** so the arc feels complete, without repeating caveats already covered in the previous block or sneaking in an extra unrequested subtopic at the end.
- Add **forward-looking cut checkpoints**: place each cut valve strictly on an *upcoming* expendable point or anecdote (never tell a speaker at minute 12 to trim minutes 0–4), and name the protected core takeaway that never gets cut.
- Keep the opening tight: enter inside the concrete problem or contrast immediately; skip bio recitals and agenda lists.

### Invented worked example: 5-minute lightning outline (unrelated domain)

Scenario: already-accepted 5-minute lightning talk on why municipal bus arrival predictions look reliable on clear days and break during detours. *(Starting-point pace: ~125 WPM, ~600 words total, 15s finish cushion.)*

- `0:00–0:40` (**~80 words**) — **Hook:** Open straight on the rider moment: *"Your app says two minutes away, you look up the block, and the bus is sitting four streets south on a detour."* Name why that silent mismatch erodes trust faster than a missing countdown.
  - *Transition:* *"The bug isn't broken GPS—it's what our smoothing assumes."*
- `0:40–1:45` (**~135 words**) — **Why it happens:** Walk through timetable-weighted smoothing assuming every bus stays on the nominal route polyline; explain how an off-route reset silently falls back to the schedule instead of flagging the detour.
  - *Transition:* *"So we stopped trying to guess an exact minute once the shape broke."*
- `1:45–3:30` (**~215 words**) — **One concrete fix:** Show the single rule change—when a vehicle leaves the route corridor past tolerance, switch immediately from interpolated countdowns to raw GPS headway plus an explicit "detour active" state.
  - *Transition:* *"That fix is honest, though it isn't free."*
- `3:30–4:15` (**~90 words**) — **Honest trade-off:** Displays briefly lose minute-level precision during roadwork. Note plainly that riders tolerate a clear "detour active" banner far better than a confident wrong ETA.
  - *Cut valve (at 3:30):* If running past 3:35, skip the secondary comparison example here and jump straight to the closing line.
- `4:15–4:45` (**~65 words**) — **Closing callback:** Tie directly back to the opening block: *"Next time a bus turns four streets south, don't smooth a guess—tell riders what you actually know."* One reusable rule: degrade to verified state whenever your core assumption breaks.
- `4:45–5:00` — **Finish cushion** (15s breathing room before the hard 5:00 cutoff; zero Q&A).

Notice what is omitted: zero CFP boilerplate, zero speaker bio, zero unrequested slide-count rules or AV specs, and total time matches 5:00 cleanly.
