### Main Breakdowns

1. **No framing or feedback contract (Presenter)**
   Opening with *"tell me what you think"* invites unstructured, surface-level reactions. Without stating the user problem, stage of fidelity, constraints, and specific questions, the room has no anchor for what kind of feedback is useful.

2. **Ungrounded, taste-based reactions (Designer A)**
   *"Love the blue pill button!"* is a direct symptom of the open-ended prompt. Pure aesthetic praise (or dislike) tied to neither user goals nor usability wastes time and doesn't help the presenter make decisions.

3. **Scope creep disguised as UI solutioning (PM)**
   Two issues at once: re-litigating out-of-scope product requirements mid-critique, and jumping straight to a UI prescription (*"add a repeat toggle under the filename"*) instead of framing a user or business problem.

4. **Presenter forced to self-facilitate (Presenter + Missing Facilitator)**
   Without a neutral facilitator to enforce scope boundaries, the presenter had to play defense (*"I don't know why we're revisiting it now"*). That turns a routine parking-lot item into interpersonal friction and shuts down psychological safety.

5. **Silent veto / uninvited technical input (Senior Engineer + Facilitator)**
   Staying quiet for 30 minutes and dropping 6 blocking comments two hours later usually means one of three things: engineering didn't have time to process technical constraints live, there was no clear opening amid the PM/design back-and-forth, or they didn't feel their input was being solicited. Either way, late blockers turn critique into rework.

6. **No timeboxing or decision closeout (Facilitator + Presenter)**
   Ending mid-sentence with zero recap means everyone leaves with a different understanding of what landed, what's changing, and what's still blocked.

---

### Concrete Plan for Next Week

#### 1. Two quick 1:1s before the meeting
- **Senior Engineer (5 min):** Thank them for the 6 Figma comments—they were valuable, just late. Ask: *"Would getting the link 24 hours early or having a dedicated 5-minute feasibility check during the call make it easier to surface blockers live?"*
- **PM (5 min):** Align on separating **scope decisions** from **design critique**. Agree that new feature ideas go into a Parking Lot during critique and get resolved offline.

#### 2. Require a 2-minute async brief (sent 24 hours ahead)
Have the presenter drop a short header in the Figma file and calendar invite before the meeting:
- **Goal & stage:** What user problem this solves and how baked it is (e.g., *mid-fi flow, not polishing visuals yet*).
- **Locked decisions / out of scope:** Explicitly list settled calls (e.g., *No scheduled exports in v1—decided in Nov*).
- **2–3 specific questions:** What the presenter actually needs answered today, including one explicitly aimed at Engineering (e.g., *Can the export API handle large payloads synchronously?*).

#### 3. Assign a dedicated Facilitator (never the Presenter)
Rotate a facilitator each week. Their only job is to:
- Watch the clock and enforce hard stops.
- Park out-of-scope discussions immediately (*"Good question—putting scheduled exports in the Parking Lot for PM/Design to confirm offline. Back to v1."*).
- Redirect prescriptions to problems (*"What user need is the toggle solving?"*) and taste comments to goals (*"What makes that button work for the hierarchy here?"*).
- Explicitly pull quiet voices into the conversation.

#### 4. Run a strict 30-minute structure
| Time | Block | What happens |
| :--- | :--- | :--- |
| **0:00–0:05** | **Context & Ask** | Presenter walks through the brief, locked constraints, and the 2–3 questions. **No interruptions.** |
| **0:05–0:10** | **Clarifying + Feasibility Check** | Clarifying questions only (no solutions). Facilitator explicitly asks the Senior Engineer: *"Before we dig into UX details, do you see any technical constraints or blockers here?"* |
| **0:10–0:25** | **Focused Critique** | Room responds to the presenter's specific questions. Facilitator parks scope drift and keeps feedback tied to user goals. |
| **0:25–0:30** | **Hard Stop & Recap** | Facilitator stops discussion at minute 25. Presenter summarizes: (1) What I'm changing, (2) What I'm keeping/testing, (3) Parked items + owner. |

#### 5. Close the loop in writing (2 minutes post-call)
Right after the meeting, the presenter posts the 3-bullet recap (changes, open questions, parked items) in the Figma file or team Slack channel so decisions are documented and not re-litigated next month.
