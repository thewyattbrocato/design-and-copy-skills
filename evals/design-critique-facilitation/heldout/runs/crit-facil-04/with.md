### Main facilitation and participation breakdowns

1. **Unframed kickoff ("tell me what you think")**
   - Opening the file with no stated user/business goal, fidelity stage, locked constraints, or scope boundaries left the room with no shared anchor. Without a frame, participants default to personal taste, surface polish, and reopened scope debates.
2. **Unanchored gut reaction ("Love the blue pill button!")**
   - Empty praise is a *reaction*, not *critique*. Like vague dislike, it does not explain *how* the element supports a user task or product goal, so the presenter cannot tell whether to keep it if the layout changes—and if visual styling was out of scope, it pulls focus off bigger structural issues.
3. **Scope drift combined with prescriptive direction ("...add a repeat toggle under the filename")**
   - Two breakdowns happened at once: reopening a settled roadmap/scope decision inside a critique (mixing critique with roadmap planning), and prescribing a specific UI control (*direction*) instead of naming an underlying user problem.
4. **Defensive presenting and missing facilitator buffer ("...I don't know why we're revisiting it now")**
   - Because locked constraints were not stated up front and no facilitator stepped in to park the scope item, the presenter reacted defensively. Arguing back raises tension and signals to the room that pushback isn't safe.
5. **Silent in the room, blocking in async (Senior Engineer's 6 post-call Figma comments)**
   - Without a pre-read, silent note-taking time, or an explicit facilitator prompt for the engineering lens, critical technical constraints stayed unspoken during the live call and surfaced only as late rework afterward.
6. **No timeboxing, wrap-up, or ownership handoff (ended mid-sentence)**
   - Letting discussion run to the last second left no time to summarize what was heard, confirm what is parked, or state when the presenter will decide and report back.

---

### Concrete plan for next week's 30-minute critique

#### 1. Before the session (12–24 hours ahead): Send a 4-part framing brief
Have the presenter drop a short pre-read in Slack/calendar invite so constraints (including past decisions) are visible before anyone joins:
- **Goal:** User problem and product outcome this flow supports.
- **Locked constraints & fidelity:** Current stage (e.g., mid-fi flow) plus settled decisions (e.g., *"Scheduled exports are out of scope for v1 per last month's decision"*).
- **In-scope questions (2–3):** Specific decisions still open.
- **Out of scope:** What to skip for now (e.g., button color/polish, future roadmap features).
- **Pre-read ask:** Invite Engineering (and other lenses) to leave early feasibility flags in `[Figma link]` ahead of time if they prefer writing before speaking.

#### 2. Assign three lightweight roles
Do not let the presenter facilitate their own critique:
- **Presenter:** Frames context, answers factual constraint questions, listens without defending, and owns the final design decisions afterward.
- **Facilitator (a peer designer):** Protects the clock, enforces scope boundaries, redirects reactions/prescriptions, calls on quieter lenses, and manages a visible parking lot.
- **Note-taker (rotates, or facilitator if the group is very small):** Captures themes, open questions, and parked items so the presenter can focus on listening.

#### 3. Use a strict 30-minute timed agenda
- **0:00–0:04 — Framing & ground rules:** Presenter recaps the 4-part brief (no click-by-click diary walkthrough). Facilitator states 3 quick ground rules: tie feedback to goals, diagnose problems instead of prescribing UI, and park out-of-scope/roadmap items.
- **0:04–0:08 — Silent review & note capture:** Everyone reviews the screens quietly and drops comments/stickies in Figma or chat before anyone speaks. This prevents louder voices from anchoring the room and gives quieter participants a low-friction way to put technical blockers on the board.
- **0:08–0:26 — Facilitated critique:** Open verbal discussion with the **engineering/feasibility lens first** so blocking constraints surface while there is time to unpack them, then work through the presenter's in-scope questions.
- **0:26–0:30 — Hard stop for wrap-up & ownership:** Note-taker or presenter recaps top themes, parked items, and when the presenter will share next steps.

#### 4. Facilitator redirects for yesterday's exact moments
- **When someone gives a gut reaction ("Love the blue pill button!"):**
  > "What about that button helps the user complete the export flow? If it's visual polish, let's park it for the hi-fi pass and stay on the flow questions first."
- **When someone reopens scope or prescribes a UI control ("Add a repeat toggle..."):**
  > "Two things there—let's park scheduled exports for the PM/lead roadmap sync since v1 scope is locked today. Before we move on, is there a risk in the *current* one-time export flow that prompted that thought?"
- **When the presenter starts defending a decision:**
  > "Let's pause and let that observation land—you don't need to defend or agree right now. You own the final call after the meeting; let's log the constraint and keep moving so we hear every lens."
- **To bring the Senior Engineer in live (right after silent notes):**
  > "Before we jump into general discussion, let's check the engineering lens—`[Engineer Name]`, are there any technical constraints or edge cases in your notes we should surface first?"

#### 5. After the session (within 24 hours): Close the loop
Presenter posts a short 3-bullet follow-up in the original thread or Figma file:
- **What changed and why** (tied to user/product goals or technical constraints).
- **What stayed the same and why** (factual, non-defensive—acknowledging the input and stating the constraint).
- **What is parked / next step** (e.g., scheduled exports logged for `[PM/roadmap sync]`, next check-in on `[Day]`).
