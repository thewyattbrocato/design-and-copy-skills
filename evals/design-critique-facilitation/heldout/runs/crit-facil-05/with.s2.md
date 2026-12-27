### 1. Split the three modes (stop running them in one meeting)

A single Friday meeting fails because ideation, critique, and sign-off require different mindsets and timing. Separate them explicitly:

| Mode | Purpose | When it happens | Output |
| --- | --- | --- | --- |
| **Collaborative ideation** | Explore rough directions together before one concept hardens. | Early (start of a project or sprint). | 2–3 rough concepts to narrow. |
| **Design critique** | Analyze concrete work against shared user and product goals while changes are still cheap. | Mid-stream (Tue/Wed)—never right before handoff. | Prioritized insights and open questions; the designer owns final calls. |
| **Design review (sign-off)** | Confirm build readiness and grant go/no-go approval. | Late-stage (Thu), only after critique issues are resolved. | Go/no-go decision for Monday handoff. |

---

### 2. Recommended weekly cadence (PT / ET / CET)

Your realistic synchronous overlap across Pacific, Eastern, and Central European time is roughly **8:30–10:00 AM PT / 11:30 AM–1:00 PM ET / 5:30–7:00 PM CET**. Protect that window for high-leverage discussion and shift critique to mid-week so designers have time to iterate before Monday.

* **Monday–Tuesday (Async pre-work & routine checks)**
  * Designers post work slated for critique **12–24 hours ahead** with a 2–4 minute walkthrough recording and a short framing block (template below).
  * CET, ET, and PT teammates leave initial comments in Figma during their own workday so live time isn't spent on basic context.
  * Small, single-decision checks between the two designers happen via quick async threads or 10–15 minute pair huddles.
* **Tuesday or Wednesday — Live Cross-Functional Critique (45 min, all 5 people)**
  * **Slot:** e.g., **8:30–9:15 AM PT / 11:30 AM–12:15 PM ET / 5:30–6:15 PM CET**.
  * **Scope:** 1–2 mid-stream pieces with real UX, product, or engineering trade-offs.
  * **Roles (for a 5-person team):**
    * **Presenter:** Designer showing the work (listens, clarifies constraints, owns final decisions afterward).
    * **Facilitator:** The *other* designer (protects timeboxes, enforces scope boundaries, parks live redesigns and roadmap debates).
    * **Note-taker:** Rotating engineer or PM (logs themes, open questions, and parking-lot items so the presenter can listen).
  * **Timed agenda (45 min):**
    1. **Kickoff & ground rules (3 min):** Confirm this is critique (not sign-off or live redesign) and name the note-taker.
    2. **Framing recap (5 min):** Presenter restates goal, locked constraints, fidelity, in-scope questions, and out-of-scope boundaries—without re-narrating the async walkthrough.
    3. **Silent review & note capture (5 min):** Everyone drops goal-anchored notes before anyone speaks, preventing the PM or loudest voice from anchoring the room.
    4. **Facilitated critique (27 min):** Work through the highest-risk themes and unresolved async trade-offs. Invite engineering constraints and quieter voices explicitly; park roadmap debates and visual polish on early work.
    5. **Wrap-up & ownership (5 min):** Presenter recaps what they heard and states when they will close the loop.
* **Thursday — Async Final Sign-Off (replaces Friday Design Review)**
  * By **Thursday morning PT / afternoon CET**, the designer posts the updated design with a brief **close-the-loop note** covering: (1) what changed and why, (2) what stayed the same and why, and (3) any parked items.
  * PM and engineers confirm go/no-go async within a set window (e.g., by **Thursday EOD ET / Friday morning CET**).
  * **No-surprise rule:** Thursday sign-off only checks that agreed critique issues are resolved and nothing blocks engineering. Net-new structural feedback or scope changes are parked for a future iteration rather than ambushing Monday handoff.
  * Hold a **15-minute live sign-off huddle on Thursday** (in the overlap window) *only* if a genuine blocker remains unresolved async.
* **Friday — No critique, no surprise sign-offs**
  * Designers finalize specs/annotations for Monday handoff; engineers and PM avoid dropping last-minute structural feedback.
  * Use Friday overlap (optional, as needed) strictly for **early collaborative ideation** on *next* week's problems, keeping it separate from work about to ship.

---

### 3. Async vs. Live split across PT / ET / CET

| Use **Async** (default) | Use **Live** (scarce PT/ET/CET overlap) |
| --- | --- |
| Context setting and 2–4 min walkthrough videos (posted 12–24h before live critique). | Mid-week cross-functional critique (45 min) on complex flows or competing constraints. |
| Narrow single-screen checks, copy tweaks, visual polish, and straightforward feasibility questions. | Early collaborative ideation/sketching when problem framing is still ambiguous (invite only the subset needed). |
| Routine Thursday sign-off when critique feedback has already been addressed. | Fast 10–15 min escalation huddles when an async comment thread loops past 2–3 back-and-forths. |
| Post-critique "close the loop" updates showing what changed and why. | Resolving a genuine go/no-go blocker flagged during Thursday sign-off. |

---

### 4. Paste-ready async framing template

Require this four-part header on every async critique post and live pre-read so reviewers focus on the right fidelity and never default to "thoughts?":

> **Critique needed by [Day, Time + TZ]** — `[Fidelity: Rough flow / Mid-fi / Pre-handoff]` (`[Figma link]`)
> * **Goal:** `[User problem and product outcome this supports]`
> * **Constraints:** `[Locked technical, scope, or timeline bounds]`
> * **In scope (please focus on):** (1) `[Specific decision/question]`; (2) `[Specific decision/question]`
> * **Out of scope (skip for now):** `[e.g., final copy, icon polish, settled roadmap scope]`
> * **Reviewers & next step:** `[Roles/names]`—drop comments on `[Frames X–Y]`. I'll synthesize by `[Day/Time]` and share updates `[in Wed critique / in this thread]`.

*(Adjust the exact overlap clock times once DST shifts between North America and Europe—there are ~2–3 weeks per year when the PT/ET-to-CET offset narrows by an hour.)*
