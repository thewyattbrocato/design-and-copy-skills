Here is a 45-minute structure designed specifically to fix your three past failure modes: it puts the researcher **first**, separates **problems from solutioning**, and assigns a dedicated **facilitator with a parking lot** to stop roadmap debates immediately.

---

### 1. Timed Agenda (45 Minutes)

| Time | Duration | Block | What Happens |
| :--- | :--- | :--- | :--- |
| **0:00–0:03** | 3 min | **Kickoff & Scope Reset** | Facilitator restates the goal, prototype fidelity (*early flow, not visual polish*), and the ground rules. |
| **0:03–0:08** | 5 min | **Context & Walkthrough** | Presenting Designer gives 2 min of context (nurse scenario, 2–3 specific questions, what’s out of scope), then clicks through the prototype for 3 min **without interruption**. Everyone drops notes in a shared doc/board. |
| **0:08–0:15** | 7 min | **Researcher First: Nurse Reality Check** | User Researcher goes first so their voice is guaranteed and anchors the rest of the critique in real nurse workflows (e.g., charge-nurse approval, unit/credential matching, overnight shifts, break-room usage). |
| **0:15–0:25** | 10 min | **Timeboxed Round-Robin** | Strict per-lens turns—problems and risks only, no redesigning:<br>• **Peer Designer (3 min):** Core flow, mental model, hierarchy.<br>• **FE Engineers (4 min total):** Data, state, and calendar edge cases.<br>• **PM (3 min):** Workflow gaps, hospital policy/requirement risks. |
| **0:25–0:37** | 12 min | **Deep Dive on Top 2–3 Risks** | Presenting Designer picks the 2–3 highest-leverage issues from the round-robin to unpack together. Everything else stays in the doc. |
| **0:37–0:42** | 5 min | **Parking Lot & Next Steps** | Facilitator assigns owners/venues for Parking Lot items (e.g., PM takes Q2 scope to roadmap sync; FE + Designer take widget details async). Presenter names the top 2–3 changes for the next iteration. |
| **0:42–0:45** | 3 min | **Hard-Stop Buffer** | Cushion to absorb minor overruns so you still end on time. |

---

### 2. Clear Roles (6 Attendees)

Assigning both a **meeting job** and a **critique lens** keeps everyone in their lane:

* **Product Designer 1 — Presenter:** Frames the nurse scenario and 2–3 feedback questions, walks through the prototype, listens without defending, chooses the top 2–3 topics to discuss, and owns final design decisions.
* **Product Designer 2 — Facilitator & Peer Reviewer:** Watches the clock, calls turns in order, and enforces the Parking Lot (cuts off Q2 debates or live-redesigning within 30 seconds). Gives peer UX feedback on flow and clarity. *(Having the non-presenting designer facilitate keeps the presenter free to listen and prevents the PM from being pulled into roadmap debates.)*
* **User Researcher — First Voice & Domain Anchor:** Speaks first after the walkthrough. Flags mismatches with real nurse behavior, hospital handoff constraints, and open questions to test with nurses.
* **Frontend Engineer 1 — Technical & Edge-Case Lens:** Flags data-model, state, performance, or calendar edge cases (e.g., overnight/split shifts, conflicting swap requests, timezone/DST). Saves component/UI polish for a later fidelity pass.
* **Frontend Engineer 2 — Technical Lens & Scribe:** Same technical lens, plus logs notes and Parking Lot items in the shared doc/chat so nothing gets lost when the facilitator redirects a tangent.
* **PM — Requirements & Risk Lens:** Checks whether the flow solves the core problem and flags compliance/stakeholder risks. Owns taking any Q2 timeline or scope questions to the roadmap meeting—not debating them here.

> **Facilitator redirect scripts (keep handy):**
> * *Roadmap drift:* “Good Q2 scope question—let’s put it in the Parking Lot for [PM]’s roadmap sync so we stay on the prototype.”
> * *Live-redesigning:* “Let’s capture the usability or state risk with that dropdown, and leave the UI fix to [Designer 1] after the call.”

---

### 3. Copy-Paste Calendar Invite Ground Rules

```text
Design Critique: Nurse Shift-Swap Calendar (Early Interactive Prototype)

Goal: Pressure-test the core shift-swap workflow and edge cases before we invest in visual polish or build.
Prototype link: [Insert link] | Notes & Parking Lot doc: [Insert link]

Ground Rules (we’ll enforce these strictly so we finish on time):
1. Critique the flow, not the roadmap. Q2 shipping dates, scope, and prioritization go straight to the Parking Lot for our roadmap sync.
2. Name the problem, don’t redesign the UI. Flag user confusion, nurse workflow gaps, or technical/state edge cases—skip live-redesigning components or dropdowns.
3. Hold interruptions during the 5-min walkthrough. Drop thoughts in the notes doc as you watch; we’ll go in structured turns starting with Research.
4. Stay in your lens & respect the timer. The facilitator will actively timebox and park tangents so every discipline is heard in 45 minutes.
```
