### Main Breakdowns

1. **No framing or feedback boundaries (Presenter / Facilitator)**
   Opening with *"tell me what you think"* gives the room no problem statement, fidelity stage, or constraints. Without specific questions, people default to random opinions, visual taste, and scope creep.
2. **Unanchored taste feedback (Designer A)**
   *"Love the blue pill button!"* is surface-level praise disconnected from user goals or usability. It burns time without validating whether the design actually works.
3. **Scope creep disguised as UI prescription (PM)**
   Two breakdowns in one sentence: reopening a previously settled scope decision mid-critique, and prescribing a UI widget (*"add a repeat toggle"*) instead of naming a user problem.
4. **Defensive pushback instead of calm boundary-setting (Presenter / Facilitator)**
   Because locked decisions weren't stated upfront, the PM didn't have shared context, and the presenter snapped back defensively. That tension also makes quieter participants less likely to speak up.
5. **Silent engineering followed by an async ambush (Facilitator / Senior Engineer)**
   Discovering 6 blocking technical issues *two hours after* the critique means the live session failed its highest-value job. This usually happens when engineers see the design cold, aren't explicitly invited to weigh in on feasibility, or check out once the meeting goes off the rails.
6. **No timeboxing or closeout (Facilitator)**
   Running out of time mid-sentence leaves everyone guessing what feedback was accepted, what was rejected, and what happens next.

---

### Concrete Plan for Next Week's 30-Minute Critique

#### 1. Require a 4-line pre-read (at least 2 hours before the call)
Have the presenter post the Figma link + four bullets in Slack or the invite:
- **User problem & goal:** What this modal must accomplish.
- **Stage & locked decisions:** What is *not* up for debate (e.g., *"Scheduled exports are out of scope for v1 — decided last month"*).
- **2–3 specific questions:** What feedback is needed today (include at least one feasibility question for Engineering).
- **Out of bounds:** What *not* to critique yet (e.g., visual polish, microcopy).

Ask the Senior Engineer to skim beforehand and drop any quick technical flags in Figma before the call so live time is spent resolving blockers, not discovering them.

#### 2. Assign a dedicated Facilitator (not the Presenter)
The presenter shouldn't have to share their work, defend scope, watch the clock, and manage the room at the same time. One person owns the timer, enforces ground rules, parks off-topic items, and pulls in quiet voices.

#### 3. Do two quick 2-minute resets before the meeting
- **With the Senior Engineer:** *"Your 6 comments were super valuable, and we'd rather catch them live. If we send a pre-read and give you a dedicated feasibility slot early in the call, does that make it easier to jump in?"*
- **With the PM:** Align that new scope ideas go straight to a parking lot during critique and get resolved in a separate PM/Design check-in.

#### 4. Run a strict 30-minute agenda

| Time | Segment | How it works |
| :--- | :--- | :--- |
| **0:00–0:04** | **Framing (no interruptions)** | Presenter walks through the 4-line brief, locked decisions, and exact questions. |
| **0:04–0:07** | **Clarifying questions only** | Facts and constraints only—no opinions or redesigns yet. |
| **0:07–0:13** | **Feasibility check (Engineering first)** | Facilitator explicitly asks the Senior Engineer: *"What technical constraints, edge cases, or blockers do you see here?"* Catching blockers first prevents 15 minutes of debating an unbuildable UI. |
| **0:13–0:25** | **Structured critique** | Feedback must tie to a user goal, risk, or the presenter's questions. Enforce 3 rules below. |
| **0:25–0:30** | **Hard stop & closeout** | Facilitator cuts off new feedback at minute 25. Presenter summarizes decisions and next steps. |

#### 5. Enforce 3 lightweight ground rules in the room
- **Problems, not prescriptions:** If someone says *"add a repeat toggle,"* the facilitator redirects: *"What user problem are you trying to solve with that?"*
- **Use a visible parking lot:** If someone reopens settled scope, the facilitator steps in neutrally so the presenter doesn't get defensive: *"Good flag—scheduled exports are out of scope for v1, so I'm parking this for PM + Design to revisit after the call."*
- **Anchor taste comments:** If someone says *"love the blue pill,"* acknowledge it briefly and ask *"does anything about the hierarchy or action clarity trip you up?"*

#### 6. End with a 3-bullet recap (posted immediately after)
In the final 5 minutes, the presenter reads back—and then pastes into the Figma file or Slack:
1. **Changing:** Specific updates the presenter is committing to.
2. **Keeping (and why):** Feedback intentionally not taken.
3. **Parking lot / Open blockers:** Unresolved items with an owner and follow-up date.
