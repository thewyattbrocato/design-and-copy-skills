The overarching issue is that **nobody was facilitating**. Without a facilitator separate from the presenter—and without a pre-session brief—the room defaulted to unstructured reactions, scope debates, and silence from the people with the most critical constraints.

---

### 1. Main Facilitation & Participation Breakdowns

* **No framing or feedback target (Presenter):** Opening with *"tell me what you think"* invites taste-based comments and scope creep. The room didn't know the user goal, the design stage, what was already decided, or what specific feedback was needed.
* **Unanchored aesthetic feedback (Designer A):** *"Love the blue pill button!"* is a symptom of missing framing. Without criteria, designers default to surface-level visual praise that burns time without validating usability or flow.
* **Interruption, scope creep, and solutioneering (PM):** Three breakdowns in one sentence—jumping in without a structured turn, reopening a settled product decision inside a design critique, and prescribing UI (*"just add a repeat toggle"*) instead of raising a user or business problem.
* **Defensive escalation (Presenter + missing Facilitator):** Pushing back with *"I don't know why we're revisiting it now"* creates friction and puts the room on edge. Because no facilitator stepped in to park the topic neutrally, the presenter was forced to play defense.
* **Silent disengagement followed by async ambush (Senior Engineer):** Six blocking technical comments two hours later means the most important constraints were missing during the live discussion. This usually happens when engineers have no pre-read to inspect feasibility beforehand, aren't explicitly invited to weigh in, or stay quiet once a meeting turns tense.
* **No timeboxing or decision capture (Facilitation):** Ending mid-sentence with no wrap-up means nobody knows what's changing, what's parked, or what's still blocked—guaranteeing repeat debates next week.

---

### 2. Concrete Plan for Next Week

#### Step 1: Assign a Facilitator (Not the Presenter)
Rotate the facilitator role each week (can be a peer designer or design lead). The presenter's only job is to share context and listen; the facilitator's job is to watch the clock, enforce norms, park tangents, call on quiet voices, and capture decisions.

#### Step 2: Require a 2-Minute Async Pre-Read (Sent 2–24 Hours Before)
Post the Figma link in Slack/invite with a 4-line template so Engineering and PM can spot blockers before the call:
* **Problem & Goal:** What user problem this solves and what success looks like.
* **Stage & Locked Decisions:** e.g., *"Mid-fidelity flow. Scheduled/recurring exports are explicitly out of scope for v1 (decided [date/link])."*
* **Specific Questions:** 2–3 focused prompts (e.g., *"Is the file-format selection clear? Any API limits on large exports?"*).
* **Async Pre-Check:** *"Engineering & PM: please drop any hard blockers or scope questions in Figma before the call if you spot them."*

#### Step 3: Run a Timeboxed 30-Minute Agenda

| Time | Phase | What Happens |
| :--- | :--- | :--- |
| **0:00–0:04** | **Context & Framing** | Presenter walks through the 4-line brief, states what is **out of scope**, and names the exact feedback they need. No interruptions. |
| **0:04–0:08** | **Clarifying Questions Only** | Quick factual questions to understand the flow (*"What happens if the export fails?"*). No solutions or opinions yet. |
| **0:08–0:22** | **Structured Critique** | Facilitator runs focused rounds (see targeted fixes below): **Engineering feasibility first**, then **PM/User-goal alignment**, then **Design/UX**. |
| **0:22–0:26** | **Parking Lot Review** | Facilitator reads back any parked items (like recurring exports) and assigns an owner to follow up *outside* critique. |
| **0:26–0:30** | **Presenter Synthesis** | Presenter states out loud: (1) what they're changing, (2) what they're investigating further, and (3) what stays as-is. Facilitator posts this 3-bullet summary in Figma/Slack. |

#### Step 4: Targeted Fixes & Scripts for Each Breakdown

* **Fix vague praise ("Love the blue button"):**
  * **Rule:** Tie feedback to a user goal, heuristic, or the presenter's questions—not personal taste.
  * **Facilitator prompt:** *"Thanks—what about it is working for the user goal here, or anything on the flow/hierarchy question the presenter asked?"*
* **Fix PM scope creep & solutioneering ("Just add a repeat toggle"):**
  * **Rule:** Critique problems, not prescribed UI; out-of-scope product requests go straight to the Parking Lot.
  * **Facilitator script:** *"Let's pause there—scheduled exports are marked out of scope for v1. I'm putting 'revisit weekly exports' in the parking lot for you and [Presenter] to align on after this call so we don't lose time on the v1 flow. For v1 specifically, do you see any user-goal gaps?"*
* **Fix presenter defensiveness:**
  * **Rule:** Presenters don't have to defend decisions live—they just clarify constraints or let the facilitator park it.
  * **Presenter script:** *"Good flag—we scoped that out for v1 last month. Let's park it for a quick sync after this so we can focus on getting v1 right."*
* **Fix Senior Engineer silence / late blockers:**
  * **Rule:** Give Engineering the first dedicated 3–4 minutes of critique *after* clarifying questions, so technical constraints shape the rest of the conversation.
  * **Facilitator prompt:** *"[Engineer], before we dig into UX details, do you see any data, API, or edge-case blockers here? If you need time to check the backend, just tell us what looks risky and we'll flag it."*
  * **Pre-call 1:1 check-in:** Before next week's meeting, ask the Senior Engineer directly: *"Your 6 Figma comments were super valuable—what would make it easier to surface those live (e.g., getting the link a day early or having a dedicated 5-minute tech check)?"*
* **Fix abrupt endings:**
  * **Rule:** Hard stop on new critique at **minute 25** (set a visible timer). The final 5 minutes belong strictly to synthesis and next steps.

---

### 3. Quick-Start Checklist for Next Week
1. **Pick next week's facilitator** now and share the 30-minute timebox with the group.
2. **Have a 2-minute chat with the Senior Engineer** to confirm what pre-read lead time works for them.
3. **Send the 4-line brief + Figma link** at least 2 hours before the meeting (explicitly listing v1 scope boundaries).
4. **Open the call with a 30-second reset:** *"We're trying a lighter structure today—4 minutes of context, tech blockers first, parking lot for scope changes, and a 5-minute wrap-up so we leave with clear next steps."*
5. **Post the 3-bullet summary** in the channel immediately after the call so the decisions stick.
