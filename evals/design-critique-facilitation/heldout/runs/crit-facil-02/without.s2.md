Here is a 45-minute remote critique plan built specifically to keep roadmap debates out, stop live UI redesigns, and guarantee the researcher is heard first.

---

### 1. Timed Agenda (45 Minutes)

| Time | Duration | Block | What Happens |
| :--- | :--- | :--- | :--- |
| **0:00–0:05** | 5 min | **Frame & Boundaries** | Presenter states the nurse scenario, what feedback they need (flow, mental model, swap states), and what is **out of bounds** (Q2 timing, visual polish, component mechanics). Facilitator points to the Parking Lot. |
| **0:05–0:11** | 6 min | **Silent Click-Through** | Cameras optional, mics muted. Everyone clicks through the prototype link on their own and drops sticky notes/comments tagged: **User Risk**, **Tech Risk**, or **Question**. *(Prevents the loudest voice from anchoring the room.)* |
| **0:11–0:19** | 8 min | **Researcher Readout (First)** | User Researcher goes **first** while the clock is fresh—highlighting where the flow matches or breaks real nurse behavior (e.g., charge-nurse sign-off, shift-change interruptions, credential matching). Clarifying questions only. |
| **0:19–0:31** | 12 min | **Structured Lens Rounds** | Facilitator calls on each lens with a hard timer—**name problems, not UI fixes**:<br>• **PM (4 min):** Missing hospital rules, policy edge cases, user value.<br>• **Frontend Engineers (4 min total):** Data/state risks (e.g., double-booked shifts, real-time sync, device constraints).<br>• **Peer Designer (4 min):** Flow clarity, swap states (pending/approved/declined), cognitive load. |
| **0:31–0:40** | 9 min | **Top 2–3 Risks Discussion** | Facilitator picks the 2–3 highest-impact issues from the notes for group discussion. Align on *what* needs to be solved before the next iteration—not *how* to design a specific widget. |
| **0:40–0:45** | 5 min | **Recap & Parking Lot** | Presenter summarizes the top 3 takeaways they will iterate on. Facilitator assigns an owner and separate follow-up venue to every Parking Lot item. |

---

### 2. Clear Roles (6 People)

Splitting **Presenter** and **Facilitator** between the two designers is the single biggest fix—the person receiving feedback shouldn't also have to play traffic cop.

* **Product Designer 1 — Presenter:** Sets the scope, walks through context, listens without defending, and owns the 5-minute recap of what changes next.
* **Product Designer 2 — Facilitator & Timekeeper:** Runs a visible timer, enforces the "problems not prescriptions" rule, interrupts rabbit holes, and gives peer interaction feedback during the structured round.
* **User Researcher — Nurse Reality Anchor (Speaks First):** Grounds the session in real nurse workflows and prior research findings before anyone starts debating solutions.
* **PM — Policy & Edge-Case Lens:** Stress-tests business rules, hospital constraints, and missing scenarios. Explicitly **does not** debate Q2 shipping or prioritization here.
* **Frontend Engineer 1 — Feasibility & State Lens:** Flags architecture, data-sync, or interaction-state risks early (e.g., race conditions when two nurses claim a shift).
* **Frontend Engineer 2 — Edge Cases & Parking Lot Scribe:** Flags technical/device edge cases (e.g., shared hospital workstations vs. personal phones) and logs out-of-scope items in the Parking Lot doc/board so people feel heard without derailing the call.

---

### 3. Copy-Paste Calendar Invite Ground Rules

> **Session Goal:** Pressure-test the early interactive prototype for the nurse shift-swap calendar—specifically the **core flow, mental model, and swap states**.
>
> **Prototype link:** `[Insert link]` *(No prep required; we'll do a 6-min silent click-through together.)*
>
> **Ground Rules:**
> 1. **Critique the flow, not the pixels.** This is an early prototype. Save visual polish and component details (like dropdown mechanics) for a separate design/eng pairing session.
> 2. **Flag problems, don't live-redesign.** Say *"Nurses won't know if a swap is pending approval"* rather than redesigning the UI on the call.
> 3. **No roadmap or Q2 shipping debates.** Timeline, scope cuts, and release sequencing go straight to the Parking Lot for our PM sync.
> 4. **Research goes first.** We will anchor on real nurse workflows before discussing trade-offs.
> 5. **Respect the timer.** Our facilitator will politely interrupt and park tangents so every role gets heard and we end on time.

---

### Quick Facilitator Scripts (If It Starts Going Off the Rails)

* **Q2 shipping debate starts:** *"That's an important release call, not a prototype question—I'm putting Q2 timing in the Parking Lot for [PM] to take to roadmap sync. Let's get back to whether this swap flow makes sense."*
* **Live dropdown redesign starts:** *"Good catch that the control feels clunky. Let's log the usability issue here and have [Designer 1] and [Engineer] pair for 15 minutes after this to pick the right component."*
* **Time check:** *"We have 2 minutes left on this lens so we can protect discussion time—what's the one biggest risk you want logged?"*
