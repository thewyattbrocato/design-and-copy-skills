Start by grounding her in two rules before she types a single reply: **separate herself from the wireframe** (blunt comments are about the artifact, not her competence) and **pause before responding** (waiting even 30–60 minutes keeps her from defending her choices or blindly obeying). She owns the final design decision, not the loudest commenter.

### 1. Classify and triage each comment

Every comment falls into one of three buckets—**Reaction** (gut feeling, no mechanism), **Direction** (a prescribed fix hiding the real concern), or **Critique** (a specific element tied to a user goal or evidence)—filtered by whether it matches the **early wireframe** stage.

| # | Comment | Type | Action | How to reply |
|---|---|---|---|---|
| **1** | *"This whole sidebar feels messy."* | **Reaction** (gut dislike without pointing to a cause) | **Follow up** — In scope for navigation structure, so it may hide a real hierarchy issue. | *"Thanks for flagging—which section of the sidebar felt hardest to scan, and is there a specific task where the grouping broke down?"* |
| **2** | *"Why did you even group Billing under Team? Just copy Stripe's left nav."* | **Direction** (prescriptive fix hiding the underlying problem) | **Follow up** — Don't copy Stripe blindly and don't debate competitors; uncover the risk behind the suggestion. | *"Good callout on Billing—what user confusion or workflow gap are you worried about with it under Team, and what part of Stripe's nav solves that?"* |
| **3** | *"New admins might not realize Integrations lives under Settings—our support tickets show people look for webhooks on the top level."* | **Critique** (specific element + user goal + evidence) | **Act / evaluate directly** — Already actionable. Capture it, check it against constraints, and weigh it in the next iteration. | *"Super helpful context with the support tickets—I'll look at surfacing Integrations/webhooks more prominently in the next pass."* |
| **4** | *"Not a fan of the gray background."* | **Reaction** (pure visual preference) | **Set aside (park)** — Out of scope for an early navigation wireframe. | *"Noted—the gray is just placeholder wireframe shading while we lock structure. Parking color and visual styling for the visual design pass."* |

**Quick triage summary for her:**
- **Evaluate directly:** #3 (real, evidence-backed critique).
- **Follow up with calm diagnostic questions:** #1 and #2 (in-scope topics, but need the underlying problem before changing anything).
- **Set aside:** #4 (premature visual taste; acknowledge briefly and park).

---

### 2. How to close the loop after deciding what to revise

Once she gets answers on #1 and #2, decides what to change, and updates the wireframe, she should post a short summary in the original Figma thread (or team channel) so reviewers know their input was heard and don't escalate louder next time. Cover three things—factually, never defensively:

1. **What changed and why:** Link each structural update to the user goal or evidence it serves better (e.g., moving or surfacing Integrations/webhooks based on support tickets, or simplifying a sidebar group after clarifying #1).
2. **What stayed the same and why:** For prominent suggestions she chose not to adopt (such as copying Stripe's nav wholesale, or keeping Billing under Team if user goals/constraints favor it), acknowledge the input and state the objective or constraint behind keeping her approach.
3. **What is still parked or open:** Note deferred items (like visual styling/background color) and the next checkpoint.

**Paste-ready close-the-loop template:**
> **Update on `[Navigation wireframe v2]`** — Thanks everyone for the input on the first pass. Here's where the structure landed:
> - **Changed:** `[e.g., Surfaced Integrations/webhooks at the top level]` to address `[support ticket evidence / new-admin findability]`. `[Add any hierarchy cleanup from #1 or #2.]`
> - **Kept as-is:** Kept `[e.g., Billing under Team / current nav structure]` rather than adopting `[Stripe's layout]` because `[state the user goal, IA principle, or product constraint]`.
> - **Parked for later:** Visual styling (including background color) is deferred until `[visual design pass / next milestone]`.
> - **Next step:** Looking for a quick check on `[open question]` by `[Day, Time]`.

*Tip for her next Figma post:* Add a 4-line frame at the top of the request—**Goal**, **Constraints & fidelity** ("early wireframe"), **In-scope questions**, and **Out of scope** ("skip colors/styling")—to head off comments like #4 before they start.
