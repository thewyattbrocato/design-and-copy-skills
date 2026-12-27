Right now, that Slack message sets the meeting up to fail before anyone joins the call. It invites executives to judge unfinished greyboxes on visual taste, gives neither leader a job to do, and burns a 30-minute window without a decision rule.

---

### 1. What’s going to go wrong in this meeting

Look at what the draft actually triggers:

* **Wrong fidelity, wrong critique ("cleanest," "most modern," "pop," "warmer"):** Greyboxes have no color, typography, or imagery. Asking about visual polish guarantees stakeholders critique things that aren't in the artifact—and gives them permission to do it immediately in Slack before the call.
* **Subjective taste contest (and Frankenstein design):** `"Which layout looks cleanest"` has no criteria. In a room with two senior peers from different functions, the loudest opinion wins—or you leave with a split decision and a compromised "take the header from A and the cards from B" mandate that nobody actually tested.
* **Misaligned stakeholder roles:**
  * The **VP of Marketing** will naturally anchor on aesthetics, brand feel, and "pop"—especially because the message literally handed them those words.
  * The **Head of Operations** needs to validate required fields, approvals, edge cases, handoffs, and support-ticket risk—none of which were asked about. They will either stay quiet while Marketing debates headers (leaving operational blockers hidden until build) or derail the second half of the call with late objections.
* **No pre-read context, no decision, and no clock:** `"Attached are the wireframes"` drops people in cold with no goal, no constraints, no indication of what's already locked, and no single decision to make in 30 minutes. Static loose screenshots also hide flow, sequencing, and error/approval states.
* **No "parking lot" boundary:** Because the designer wrote `"open to thoughts on..."`, shutting down off-stage styling comments mid-meeting will feel abrupt and defensive instead of prepared.
* **Predictable outcome:** 20 minutes debating header emphasis and "warmth," zero locked decisions on onboarding steps or Ops requirements, a follow-up meeting added next week, and wasted rework tinting greyboxes whose structure still changes.

---

### 2. Rewritten Slack invite

Send a **single clickable/numbered flow link** (not loose unlabeled attachments), use realistic draft labels instead of lorem ipsum, and **recommend an option** rather than serving a neutral buffet.

> **Pre-read for tomorrow’s 30-min partner portal review (greybox — structure only)**
>
> Here’s the clickable greybox flow covering partner onboarding from `[invite/signup]` through `[first live action]`: `[link]` *(steps are numbered 1–N; no colors, imagery, or final copy yet).*
>
> **Decision we’re locking tomorrow:** Are the steps, order, and information on each screen right to move into visual design next `[week/date]`? *(If sharing two layouts: We’re recommending **Option A** over **Option B** because `[one-line workflow reason]`, and we want to confirm whether that trade-off holds.)*
>
> **Before we meet (5 min), please look at:**
> * **`[Head of Operations]`:** Are any required fields, documents, approval gates, or exception paths missing? Anywhere you’d expect manual follow-up or support tickets?
> * **`[VP of Marketing]`:** Is the onboarding story clear for a brand-new partner, and do we set the right expectations and co-marketing touchpoints on `[Screens X–Y]`?
>
> **Out of scope tomorrow (parking lot):** Visual style, header emphasis, colors/warmth, and final copy. We’ll review visual direction separately at the `[date/milestone]` high-fi check-in—so feel free to drop early brand notes in a thread, and I’ll hold them for that review.
>
> **30-min agenda:** 3 min frame & goal · 5 min end-to-end walkthrough · 12 min Ops & Marketing review · 6 min resolve trade-offs · 4 min recap & next step.

**Why this works:**
* Telling Marketing **when** visual warmth and brand direction will be reviewed removes the fear that they won't get a say later.
* Framing any two layout options around **workflow trade-offs** (e.g., linear wizard for fewer errors vs. checklist hub for out-of-order tasks) prevents a beauty contest.
* Naming specific questions per leader ensures both show up ready to contribute in their lane.

---

### 3. How to steer the 30-minute review

#### Prep before the call
* Agree internally (with PM/lead) on **2–3 evaluation criteria** (e.g., fewer partner drop-offs, fewer Ops back-and-forth emails, handles non-linear approvals) and **who breaks ties** if Ops and Marketing disagree on a flow step.
* Number every screen/step (`Step 1`, `Step 2a`) so people refer to exact moments instead of gesturing vaguely at "that box."
* Prepare a visible **Parking Lot** doc or sticky-note column on screen.

#### Minute-by-minute run of show
* **0:00–0:03 — Set the frame:** Read the single decision aloud. Restate: *"These are greyboxes—we're locking flow and required steps today, not visual polish. Aesthetic and brand-warmth notes go straight to our parking lot for `[date]`."*
* **0:03–0:08 — Story walkthrough (not a UI tour):** Walk the critical path as a partner trying to finish onboarding (*"A new partner gets an email, clicks in, submits X, waits on Ops..."*). Don't explain every button; highlight the 2–3 open decisions.
* **0:08–0:20 — Role-ordered critique:** Go **Operations first, Marketing second** so you confirm feasibility and required inputs before debating framing or emphasis.
  * For **Ops:** *"On Step 3, is this enough for your team to approve without emailing the partner? What happens if they upload the wrong document?"*
  * For **Marketing:** *"Reading Steps 1–2 as a new partner, is it obvious why they're doing this and what they get next?"*
  * Keep every comment tied to the **partner task or business outcome**, not personal taste.
* **0:20–0:26 — Decide against criteria:** If comparing two layouts, score them verbally against your 2–3 criteria and summarize your recommendation. Don't negotiate hybrid Franken-layouts live—identify the unresolved constraint, assign one owner and a 24-hour deadline if deadlocked.
* **0:26–0:30 — Lock and close:** Read back three lists out loud:
  1. **Decided today** (locked flow/structure)
  2. **Parking lot** (visuals/copy + the exact date they return)
  3. **Open items** (owner + due date)

#### Live redirect scripts
Executives will still comment on look and feel. Acknowledge the **underlying goal**, park the **visual solution**, and pivot straight back to structure:

* **"Make the header pop" / "try a warmer look":**
  > *"Good call on wanting partners to feel welcomed and see the primary action fast—I’m putting visual warmth and header emphasis on the high-fi review list for `[date]`. Looking at just the greybox: is the **content and action** in that header the right one for Step 1?"*
* **"Can we use A’s top half with B’s layout?":**
  > *"Before we merge them, which problem does B solve for you that A misses? Let’s check whether combining them breaks `[progress visibility / Ops approval order]`."*
* **Marketing dominates styling while Ops is quiet:**
  > *"Before we move past Step 2—`[Head of Ops]`, does this give your team what you need to process a partner without a manual follow-up?"*
* **Scope creep / edge-case rabbit hole:**
  > *"Is that a launch blocker for v1 onboarding, or a Phase 2 case? If a partner hits it in month one without a new screen, what’s the fallback?"*
* **2 minutes left and stalling:**
  > *"To keep visual design on schedule, I’m hearing no blockers on Steps 1–3, and the one open call is `[X]`. Can we lock Steps 1–3 now, and I’ll close `[X]` async with `[owner]` by tomorrow at noon?"*

#### Within 2 hours after the meeting
Post a 5-bullet recap in the same Slack thread: **Locked decisions**, **Changes before high-fi**, **Parking lot items (with review date)**, and **Open actions with owners/deadlines**. That paper trail stops someone from reopening structural decisions once the portal finally gets color and "warmth."
