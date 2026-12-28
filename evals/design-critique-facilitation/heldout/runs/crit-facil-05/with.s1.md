### 1. Split the Friday meeting into three distinct forums

Your current Friday session fails because it combines three incompatible jobs at the worst point in the week. Separate them cleanly:

| Forum | Purpose | Timing in lifecycle | Output |
| :--- | :--- | :--- | :--- |
| **Collaborative ideation** | Explore raw directions, sketch, and frame problems together. | Early, before a single direction has concrete form. | Multiple rough concepts to narrow or test. |
| **Design critique** | Analyze a concrete design against shared user and product goals. | Mid-stream—concrete enough to inspect, early enough that structural changes are still cheap. | Prioritized risks and open questions; **the designer owns what to change.** |
| **Design review (sign-off)** | Confirm build readiness, align on edge cases, and approve for handoff. | Late-stage, after critique rounds are resolved. | Go / no-go decision or explicit release conditions (no new structural overhauls). |

---

### 2. Async vs. live split for PT / ET / CET

With a 9-hour spread between PT and CET, your shared synchronous window is narrow (roughly **8:00–10:00 AM PT / 11:00 AM–1:00 PM ET / 5:00–7:00 PM CET**). Treat that overlap as scarce:

* **Default to async** for context sharing, 2–4 minute walkthrough recordings, routine single-decision checks, early pulse checks, and final sign-off confirmations. Always give a **24-hour comment window** so PT, ET, and CET each get a full workday to respond.
* **Reserve live overlap** strictly for mid-stream critiques where async comments revealed real trade-offs, cross-functional tensions (design vs. engineering constraints vs. PM scope), or occasional early ideation workshops. If async feedback is already aligned, cancel the live slot.

---

### 3. Recommended weekly cadence (5-person squad)

Move critique to **early/mid-week** so designers have 2–3 days to iterate before Monday handoff, and turn Friday into a low-drama async readiness check:

| Day | Mode | Ritual | Who | Goal |
| :--- | :--- | :--- | :--- | :--- |
| **Mon** | Async (24h window) | **Critique Pre-Read** (Figma + 2–4 min Loom + 4-part brief) | Presenter posts; full squad comments | Share context and collect independent reactions/questions across all time zones before talking live. |
| **Tue or Wed** | Live (30–45 min in PT/ET/CET overlap, e.g., 8:30 AM PT / 11:30 AM ET / 5:30 PM CET) | **Cross-Functional Design Critique** (1–2 pieces max) | All 5 (2 designers, 2 engineers, 1 PM) | Resolve the highest-risk trade-offs surfaced in async comments while structure is still cheap to change. |
| **Wed–Thu** | Async + 10–15 min ad-hoc pair checks | **Iteration & Close-the-Loop Post** | Designers + relevant engineer/PM | Designers iterate, do quick 1:1 checks on specific decisions, and post a short summary of what changed and what stayed the same. |
| **Thu PM / Fri AM** | Async (24h window) | **Design Review (Sign-off)** | Presenter posts; PM + engineers confirm | Final go/no-go for Monday handoff. Scope is locked to blocking edge cases, feasibility, and polish QA—not new structural ideas. |
| **Ad-hoc** | Live (30 min) or async board | **Collaborative Ideation** | Relevant subset or all 5 | Scheduled only when kicking off an ambiguous problem; never mixed into critique or sign-off. |

---

### 4. Required format for async posts and live kickoffs

Stop bare-link posts ("thoughts?"). Every async critique post and live kickoff must start with this four-part framing block:

> **Critique needed by `[Day, Time + TZ]`** — `[Flow / feature name]` (`[Figma link]`)
> * **Goal:** `[User problem and product/business outcome]`
> * **Constraints & fidelity:** `[Locked technical/policy constraints + stage: rough wireframe, mid-fi flow, or near-final]`
> * **In scope (2–3 questions):** `[Specific decisions still open right now]`
> * **Out of scope:** `[What to skip—e.g., visual polish, icon weight, final copy]`
> * **Reviewers & next step:** `[Who weighs in by role; presenter will synthesize and post next steps by Day/Time]`

---

### 5. Running the 45-minute live critique (5-person team)

**Roles (rotate each piece):**
* **Presenter:** Frames context, listens without defending, answers factual constraint questions, and owns the final design call afterward.
* **Facilitator (the *other* designer, never the presenter):** Protects timeboxes, enforces scope boundaries, parks live redesigns and roadmap debates, and balances airtime.
* **Note-taker (rotating engineer or PM):** Captures themes, open questions, and parking-lot items so the presenter can listen instead of typing.

**Timed agenda (1–2 pieces):**
1. **Kickoff & ground rules (3 min):** Confirm this is analytical critique (not brainstorming or sign-off) and name the note-taker.
2. **Framing recap (5 min):** Presenter recaps the 4-part brief and highlights the top 2–3 open tensions from the async pre-read (do not walk through every screen chronologically).
3. **Silent review & note capture (5 min):** Everyone drops last notes in Figma/chat before anyone speaks aloud so louder or senior voices (e.g., PM) don't anchor the room.
4. **Focused critique discussion (25 min):**
   * Invite engineering and peer-design lenses first before PM/leadership weighs in.
   * Keep comments anchored to **specific element + user/product goal + why it helps or hurts**.
   * Convert gut reactions (*"feels cluttered"*) by asking which element triggered it and why; convert prescriptive directions (*"make it a dropdown"*) by asking what user risk the suggestion is trying to solve, then parking the UI idea.
   * Park roadmap/priority debates (*"should we build this?"*) for a separate PM sync.
5. **Wrap-up & ownership (7 min):** Presenter recaps what they heard, notes parked items, and states when they will post the closing-the-loop update.

**Closing the loop (required after every critique):**
Before moving to Thursday/Friday sign-off, the presenter replies in the original thread with three short bullets:
1. **What changed and why** (tied to user/product goals).
2. **What stayed the same and why** (brief, factual rationale for major suggestions not adopted).
3. **What is still open** (any parked items or follow-ups).

---

*Note: Adjust the illustrative live overlap slot (`8:30 AM PT / 11:30 AM ET / 5:30 PM CET`) during the two weeks per year when US and European daylight saving transitions don't align.*
