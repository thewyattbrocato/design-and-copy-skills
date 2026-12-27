### 1. What’s going to go wrong in this meeting

The draft Slack message sets a **greybox structural review** up to be judged like a **visual beauty contest**. With 30 minutes and these two execs, several predictable things will break:

* **Visual bikeshedding will eat the clock.** Asking *"cleanest," "most modern," "make the header pop,"* and *"warmer look"* invites aesthetic opinions on artifacts that have no color, typography, or imagery yet. You'll burn 20+ minutes debating adjectives that can't even be evaluated in greyscale and leave with zero flow decisions.
* **The wrong execs will review the wrong things.** Without directed lenses, a VP of Marketing naturally indexes on brand feel, tone, and header polish—while a Head of Operations either tunes out during aesthetic debate or gets pulled into layout taste instead of catching workflow gaps (missing fields, approval steps, SLA handoffs, exception states, support load).
* **No criteria, no recommendation = design by committee.** *"Let me know which layout..."* turns a workflow decision into a personal preference vote. When the two leaders split, the default outcome is *"can we mix A and B?"* or *"send another round."*
* **You'll lose the first 10 minutes defending fidelity.** Dropping unframed attachments invites overnight Slack comments and live interruptions about placeholder copy, missing branding, or intentionally deferred features (*"Why isn't [X] on here?"*).
* **No decision gate or parking lot.** If nobody knows what counts as "approved" at minute 30—or *when* they'll get to comment on warmth, brand, and polish—people force those comments into this meeting out of fear they won't get another chance.
* **Low-conviction phrasing invites takeover.** *"Open to thoughts on..."* reads as *"we don't have a strong point of view yet,"* which prompts executives to start art-directing live.

---

### 2. Rewritten Slack message

This keeps it scannable for execs, replaces taste questions with decision criteria, gives each leader a specific job, and explicitly promises Marketing a real visual pass later so they feel heard instead of shut out.

> Hey `[Marketing VP]` and `[Ops Head]` — ahead of tomorrow’s 30-min review, here are the **greybox wireframes** for the partner onboarding portal: `[Link with numbered frames, e.g., A1–A5]`
>
> **What we’re locking tomorrow:** Flow, step order, and what information appears on each screen — so we can move into visual design (`[target date]`) and engineering scoping without reworking the skeleton later.
>
> **What’s out of scope for this round:** Color, brand warmth, header polish, and final copy. I’ve parked all look-and-feel feedback for the **Visual Direction review on `[Day/Date]`**, when you’ll see real type, color, and tone.
>
> **Recommendation (`[5-min pre-read]`):** I put together two flow options, and I’m recommending **Option A** because `[one-line tradeoff, e.g., it gets partners to first task faster with fewer drop-off points, whereas Option B puts compliance docs upfront to reduce Ops rework]`. We’ll walk through Option A end-to-end unless you flag a blocker.
>
> **Specific things I need from each of you:**
> - **`[Ops Head]`:** On Frames `[X–Y]`, are we missing any required fields, approval/handoff states, or common exception paths that would create manual tickets at launch?
> - **`[Marketing VP]`:** On Frames `[X–Y]`, does the sequence tell a clear story to a brand-new partner—specifically, do they understand *why* to complete Step 1 and what value they get next?
>
> If you have 5 minutes before tomorrow, drop your #1 blocker or question in this thread by referencing the frame number (e.g., *“Frame 3: partners won’t have X ready yet”*).

---

### 3. How to steer the 30-minute review

#### Prep before you walk in (10 minutes)
* Put a visible label across the top of the canvas: **`GREYBOX — Flow & Priority Only (Ignore colors, styling, and draft copy)`**.
* Keep **one visible Parking Lot** on screen (three buckets: *Visual/Brand*, *Copy*, *Edge Cases & Open Questions*) so stakeholders watch their feedback get captured instead of repeating it.
* Number every screen (`A1`, `A2`...) so feedback maps to an exact spot. Have your tie-breaker/decision owner agreed in advance (usually whoever owns the primary onboarding metric).

#### Run-of-show (30 minutes)
* **0:00–0:03 — Set the frame and exit criteria.** Restate what stage this is, what's parked for the visual pass (`[date]`), and the one decision needed: *“When we leave at :30, we want to know if this step order and screen inventory are safe to take into visual design.”*
* **0:03–0:10 — Scenario walkthrough, not a box tour.** Walk your **recommended** option through one realistic partner task (*invite click → required setup → waiting/approval state → first active step*). Don't say *"What do you think of this page?"* Surface the second option **only** to highlight the single structural tradeoff between them.
* **0:10–0:18 — Operations pass first.** Catching missing data, role handoffs, approval bottlenecks, or exception flows is hardest to unwind later. Ask: *“Where does a real partner get stuck here, and what manual email/Slack ticket does this create for your team?”*
* **0:18–0:25 — Marketing pass second.** Keep it on comprehension and narrative flow, not styling: *“At Step 1, does a partner immediately understand what we need and why it’s worth finishing? Is anything out of order relative to how we sell the program?”*
* **0:25–0:30 — Recap, park, and gate.** Read back: (1) structural changes agreed, (2) items in the Visual/Copy parking lot with review date, (3) open questions with owner + deadline. Close with the explicit check: *“If we make `[these X changes]`, are we agreed this flow is locked for visual design?”*

#### Live pivot scripts when the meeting drifts
* **“Can we make the header pop more / feel warmer / look modern?”**
  > “Fair point on tone — I’m logging ‘warmer, stronger header presence’ in the Visual Pass list for `[Date]`, where we’ll test real color and typography. For today’s greybox, does the *information* in that header tell a new partner what to do first?”
* **Someone critiques placeholder wording:**
  > “Treat those lines as slot labels just to hold space. Flag it if the *concept* or *requirement* is wrong — otherwise I’ll route copy polish to the copy pass.”
* **“Can we combine Option A’s top with Option B’s bottom?”**
  > “Before I merge them, which problem are we solving — speed to finish Step 1, or upfront visibility into requirements? Combining both adds `[tradeoff]`. Let’s agree which constraint wins for v1, and I’ll adjust cleanly.”
* **Ops dives deep into a rare internal edge case:**
  > “Good catch — putting that in the Edge Cases list with `[Ops Head]`. Is this a launch blocker, or can we handle it manually in v1 while keeping the core partner flow clean?”
* **Split room at minute 24 with no clear winner:**
  > “We’re trading off `[partner completion]` against `[internal review effort]`. With what we know now, I recommend **Option A** because `[reason]`. Unless we want to hold the schedule to pull data, are we okay moving forward with A as our working flow?”

#### Close the loop within an hour
Post a 5-line recap in the same Slack thread: **Flow Locked**, **Changes We’re Making**, **Parked for Visual Pass (`[Date]`)**, and **Open Items (`Owner — Due Date`)**. That prevents hallway relitigation when high-fidelity mocks arrive.
