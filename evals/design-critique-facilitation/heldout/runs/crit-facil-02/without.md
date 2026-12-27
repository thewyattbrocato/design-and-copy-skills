Here is a 45-minute remote critique plan specifically structured to stop roadmap debates, prevent live UI redesigning, and guarantee the user researcher shapes the discussion.

---

### 1. Timed Agenda (45 Minutes)

| Time | Duration | Segment | Owner | What Happens |
| :--- | :--- | :--- | :--- | :--- |
| **0:00–0:04** | 4 min | **Kickoff & Boundaries** | Facilitator (Designer B) | State the fidelity ("early workflow prototype"), the 2–3 feedback questions, and what is out of scope (Q2 timing, visual polish, component redesigns). |
| **0:04–0:10** | 6 min | **Uninterrupted Walkthrough** | Presenter (Designer A) | Demo the core shift-swap flow end-to-end. Everyone else stays muted and takes private notes—no mid-demo questions or critiques. |
| **0:10–0:15** | 5 min | **Silent Solo Review** | Everyone | Everyone clicks through the prototype link on their own and adds comments/stickies to a shared board under three columns: *Workflow/UX Issues*, *Tech/Edge-Case Risks*, and *Parking Lot*. |
| **0:15–0:22** | 7 min | **Researcher-First Readout** | User Researcher | **Protected slot.** Researcher shares top mismatches with real nurse workflows, mental models, and handoff/approval realities. Presenter asks clarifying questions only. |
| **0:22–0:34** | 12 min | **Clustered Critique** | Facilitator + Group | Facilitator picks the top 2–3 themes from the board (e.g., swap approval states, overnight/consecutive-shift rules). Engineers flag state/feasibility risks; PM flags policy constraints. **Rule: name the problem, not the UI fix.** |
| **0:34–0:40** | 6 min | **Presenter Check & Blind Spots** | Presenter | Presenter checks whether their 2–3 core questions were answered and asks for any remaining nurse-safety or technical red flags. |
| **0:40–0:45** | 5 min | **Wrap-Up & Parking Lot** | Presenter + PM | Presenter names the top 2–3 things they will iterate on next. PM reads back the Parking Lot (including any Q2/scoping topics) and confirms where each will be handled async. |

---

### 2. Clear Roles (6 Attendees)

* **Product Designer A — Presenter:** Owns the prototype and frames 2–3 specific questions at the start. Listens and clarifies rather than defending. Does not live-edit the prototype during the call.
* **Product Designer B — Facilitator & Timekeeper:** Runs the clock, calls on people in order, and enforces the two guardrails (*"Let's park Q2 timing"* and *"Let's capture the dropdown problem and move on—no live redesigning"*). Keeps their own design critique to the silent board so they can stay neutral.
* **User Researcher — Evidence Anchor (Speaks First):** Anchors the room in nurse behavior, unit constraints, and past research before anyone jumps into opinions or edge-case engineering.
* **Frontend Engineers (2) — Feasibility & Edge-Case Spotters:** Focus on data/state complexity (e.g., overnight shifts crossing midnight, simultaneous swap requests, mobile/tablet ergonomics) and flag high-cost interactions early—without prescribing or redesigning specific UI controls on the call.
* **Product Manager — Constraints & Parking Lot Owner:** Flags hospital/business policy constraints during the critique and actively captures out-of-scope items (roadmap, Q2 ship dates, release slicing) in the Parking Lot with a post-meeting follow-up path.

---

### 3. Kickoff Ground Rules (Paste into Calendar Invite)

> **Shift-Swap Calendar — Early Prototype Critique (45 min)**
>
> **Goal:** Pressure-test the core nurse shift-swap workflow, mental model, and edge cases while it's still cheap to change.
>
> **What we ARE critiquing:**
> * Does this flow match how nurses actually find, request, and confirm swaps?
> * Where could a nurse make a mistake or hit a confusing state (e.g., overnight shifts, pending approvals, conflicts)?
> * Are there hidden technical or policy constraints that break this direction?
>
> **What is OUT OF SCOPE today (goes straight to the Parking Lot):**
> * Q2 ship dates, roadmap priority, or release slicing (PM will capture and follow up separately).
> * Visual polish, copy tweaking, or live-redesigning specific components (e.g., dropdown mechanics).
>
> **How we'll run it:**
> 1. **Mute during the 6-min walkthrough** — jot thoughts down, hold questions.
> 2. **5-min silent review** — click through the prototype and drop notes on the shared board.
> 3. **Researcher speaks first** — we'll ground the room in nurse evidence before open discussion.
> 4. **Diagnose, don't redesign** — describe the user or technical problem in under 2 minutes; let the designer solve it after the meeting.
>
> **Links:** [Prototype Link] | [Shared Notes & Parking Lot Board]
