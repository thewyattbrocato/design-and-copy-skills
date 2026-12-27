### 1. Ground the conversation first (before she replies)

Before touching the Figma thread, walk her through three quick habits so she stays steady:
- **Separate herself from the wireframe.** Blunt comments are about an early artifact, not her competence.
- **Pause before replying.** Waiting an hour—or drafting replies in a scratchpad first—turns defensive explanations into calm curiosity.
- **She owns the decision.** Reviewers provide input; she decides what actually changes based on user and product goals.

---

### 2. Classify and triage each comment

| Comment | Type | Follow up or set aside? | Why & what to do |
| --- | --- | --- | --- |
| **1. "This whole sidebar feels messy."** | **Reaction** | **Follow up** | Gut impression with no specific element or user impact. Ask what triggered it so she knows whether there's a real hierarchy issue underneath. |
| **2. "Why did you even group Billing under Team? Just copy Stripe's left nav."** | **Direction** | **Follow up** | Prescriptive fix that hides the underlying concern. Don't comply blindly or debate Stripe—probe for the user risk behind the suggestion. |
| **3. "New admins might not realize Integrations lives under Settings—our support tickets show people look for webhooks on the top level."** | **Critique** | **Act on directly** | Genuine goal- and evidence-backed critique (names the element, target user, and support-ticket signal). Acknowledge, verify against constraints, and weigh directly in the next iteration. |
| **4. "Not a fan of the gray background."** | **Reaction** | **Set aside (park)** | Pure visual taste that doesn't match an early wireframe's fidelity. Acknowledge briefly and defer until visual design. |

#### Calm, non-defensive replies she can use

- **To #1 (Reaction → pinpoint the element and task):**
  > "Thanks for flagging—which specific section or grouping feels hardest to scan right now, and is there a task where it gets in the way?"
- **To #2 (Direction → uncover the underlying problem):**
  > "Good question—I want to make sure I catch the risk you're seeing with Billing under Team. What user confusion or workflow gap would a Stripe-style top-level split solve for our users?"
- **To #3 (Critique → affirm and capture):**
  > "Really helpful context, especially tying it to the support tickets. I'll look at ways to make Integrations/webhooks easier for new admins to find in the next pass."
- **To #4 (Out-of-scope reaction → park cleanly):**
  > "Noted! I'm keeping styling placeholder for this wireframe pass so we can lock down the navigation structure first—I'll revisit background colors once we move to visual design."

---

### 3. Close the loop after she decides what to revise

Once she has followed up, weighed the evidence, and updated the wireframe, have her post a short recap in the same Figma thread (or team channel). Unanswered feedback is what makes stakeholders push harder next time. Cover three things factually, without defending:

1. **What changed and why** — Tie each update to the user goal or evidence it serves better.
2. **What stayed the same and why** — For prominent suggestions she did not adopt, acknowledge the input and state the goal or constraint behind keeping her direction.
3. **What's parked / next** — Name deferred items (like visual styling) and the next checkpoint.

#### Paste-ready close-the-loop template

> **Updated navigation wireframe (`[Figma link]`) — summary of changes**
> - **Changed:** `[e.g., Surfaced Integrations at the top level / adjusted section grouping]` to address `[support-ticket evidence / specific scan issue from thread]`.
> - **Kept as-is:** Kept `[e.g., Billing under Team]` for now because `[objective, user workflow, or constraint]`; happy to revisit if `[specific trigger or testing signal]`.
> - **Parked for later:** Visual styling (including background color) will be addressed in the `[next fidelity stage / visual polish pass]` on `[date/milestone]`.

*(Tip for her next post: framing future Figma links with the goal, fidelity stage, 2–3 in-scope questions, and explicit "out of scope: colors/visual polish" cuts down on #4-style comments up front.)*
