### Main Facilitation & Participation Breakdowns

1. **Unframed kickoff ("tell me what you think")**
   Opening Figma without stating the user/business goal, locked constraints, fidelity stage, or in-scope/out-of-scope boundaries gave the room no shared anchor. Without a frame, reviewers default to personal taste, surface polish, and scope debates.
2. **Unanchored gut reaction (Designer A)**
   "Love the blue pill button!" is a *reaction*, not critique. Even positive reactions lack a mechanism—they don't tell the presenter *why* the button helps the user complete the export, and if the work isn't at visual polish stage, they pull focus to styling.
3. **Scope creep mixed with prescriptive direction (PM)**
   Jumping in with "schedule weekly exports" mixed a roadmap/scope debate into a design critique, while "add a repeat toggle under the filename" delivered *direction* (prescribing a UI control) instead of naming an underlying user or business problem. (This was also invited by not restating settled scope constraints up front.)
4. **Defensive presenting and missing facilitation (Presenter)**
   Pushing back with "I don't know why we're revisiting it now" turned a scope misalignment into an adversarial debate. Without a separate facilitator to park the roadmap question calmly, the presenter ended up defending decisions in real time—which discourages candid feedback later.
5. **Silent-in-room, loud-in-async (Senior Engineer)**
   With no pre-read, no silent note-capture step, and airtime consumed by the PM/presenter back-and-forth, technical constraints were never explicitly invited. Six blocking comments landing two hours later meant the highest-risk feedback arrived when the team could no longer discuss trade-offs live.
6. **No timeboxing, wrap-up, or ownership**
   Running out of time mid-sentence left no shared record of what was heard, what was parked, who owns the final call, or when the presenter will follow up.

---

### Concrete Plan for Next Week's 30-Minute Critique

#### 1. 12–24 Hours Before: Send a 4-Part Framing Brief
Drop the Figma link in Slack/invite ahead of time so engineering and other reviewers can spot constraints early:
- **Goal:** User task and product outcome the export modal supports.
- **Locked constraints & fidelity:** Current stage (e.g., mid-fi flow) plus settled boundaries (explicitly note *"scheduled/recurring exports are out of scope for v1"*).
- **In-scope questions:** 2–3 specific decisions still open right now.
- **Out of scope:** Areas to skip (e.g., final button styling, copy polish, roadmap features).
- **Lenses needed:** Explicitly tag Engineering (technical feasibility/constraints) and PM/Design so each knows what to look for.

#### 2. Assign Three Lightweight Roles at the Start
- **Facilitator** (a peer designer or PM—*not* the presenter): protects timeboxes, enforces scope, redirects reactions/prescriptions, and invites quieter lenses.
- **Note-taker:** captures themes, open questions, and a visible parking lot so the presenter can listen instead of typing or arguing.
- **Presenter:** frames the work, answers factual constraint questions without defending, and owns final design decisions afterward.

#### 3. Follow a Timed 30-Minute Agenda
- **0:00–0:04 — Framing & ground rules (4 min):** Presenter recaps the 4-part brief (no click-by-click diary walkthrough). Facilitator states three quick rules: tie comments to goals, diagnose problems instead of prescribing UI, and park roadmap/polish items.
- **0:04–0:09 — Silent review & note capture (5 min):** Everyone inspects the Figma frames silently and drops comments or stickies tied to the in-scope questions. This prevents interruptions, stops early voices from anchoring the room, and gives the Senior Engineer a low-friction way to log technical blockers before open talk begins.
- **0:09–0:26 — Facilitated critique by lens (17 min):**
  - **Open with specialist lenses first:** Ask Engineering to walk through their feasibility notes before general discussion so blocking constraints shape the conversation immediately.
  - **Use in-the-moment redirects (no shaming):**
    - *For gut reactions ("Love the blue pill button"):* "What about that button helps the user complete the export? If it's visual polish, let's park it until we finish the flow questions."
    - *For prescriptive direction / scope creep ("Add a repeat toggle"):* "Before we design a control here, is there a new user risk with one-off exports, or is scheduled export a roadmap call we should park for the PM/design sync right after?"
    - *For presenter defensiveness:* "Let's pause and log the concern first—you don't need to defend or agree in the room, and you own the final call afterward."
- **0:26–0:30 — Hard-stop wrap-up & ownership (4 min):** Facilitator cuts off new topics at minute 26. Note-taker or presenter recaps: (1) top themes and technical constraints heard, (2) parked items and who owns follow-up outside the room, and (3) when the presenter will share next steps.

#### 4. Within 24 Hours After: Close the Loop
Presenter posts a short follow-up in the original Figma/Slack thread covering:
- **What changed and why** (tied to user goals and engineering constraints).
- **What stayed the same and why** (factual reference to constraints, never defensive).
- **What is still open/parked** and the next checkpoint.
