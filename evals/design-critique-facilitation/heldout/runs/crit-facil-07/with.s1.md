Before she replies to anything, have her take two quick grounding steps: **separate herself from the wireframe** (blunt comments are rough signal about the artifact, not her competence) and **wait an hour before replying** so curiosity replaces defensiveness. She owns the final design decision, not the loudest commenter.

### 1. Classify each comment and choose the next move

| Comment | Type | Action | How to respond |
| --- | --- | --- | --- |
| **1. "This whole sidebar feels messy."** | **Reaction** — gut impression with no specific element or user impact named. | **Follow up** to uncover the mechanism. | *"Thanks for flagging—which specific section or grouping felt hardest to scan, and was there a task you were trying to find?"* |
| **2. "Why did you even group Billing under Team? Just copy Stripe's left nav."** | **Direction** — prescribes a fix while hiding the underlying concern. | **Follow up** without arguing Stripe or complying blindly; probe the problem behind it. | *"Good question on Billing—what user workflow or risk do you see with it under Team that a Stripe-style top-level split solves better?"* |
| **3. "New admins might not realize Integrations lives under Settings—our support tickets show people look for webhooks on the top level."** | **Critique** — ties a concrete IA choice to a user group, task, and real evidence. | **Act on it** directly in the next iteration (verify constraints or pull ticket examples if needed). | *"Super helpful context—I'll weigh the webhooks ticket pattern directly in the next IA pass."* |
| **4. "Not a fan of the gray background."** | **Reaction** — pure visual taste, out of scope for an early wireframe. | **Set aside (park)** until visual polish. | *"Noted—the gray is just a placeholder wireframe fill for now, so I'm parking color and styling until we lock the navigation structure."* |

### 2. How to close the loop after revising

Unanswered comments make reviewers push harder next time. Once she gets answers on #1 and #2, makes her calls, and updates the wireframe, she should post a short summary in the same Figma thread covering three things:

1. **What changed and why** — tie each update to the user goal or evidence it serves.
2. **What stayed the same and why** — for prominent suggestions she did not adopt (for example, keeping Billing under Team instead of copying Stripe), acknowledge the input and state the objective or constraint calmly, without defending.
3. **What is still open or parked** — note parked items (like visual styling) and when they will be reviewed next.

**Paste-ready closing template:**
> **Update on the nav wireframe (`[Link to updated frame]`):**
> - **Changed:** `[e.g., Moved Integrations / webhooks to the top level]` to address `[support ticket finding / user goal]`, and `[adjusted sidebar grouping]` to make `[key task]` easier to scan.
> - **Kept as-is:** Kept `[e.g., Billing under Team]` rather than mirroring Stripe's top-level split because `[user goal or constraint]`.
> - **Parked for next stage:** Visual styling (including background color) is still placeholder and will be open for feedback in `[next checkpoint / high-fi review]`.

*Tip for her next Figma post:* Adding a 4-line header—**goal**, **fidelity/constraints**, **2–3 in-scope questions**, and **explicit out-of-scope items** (like colors/styling)—usually prevents drive-by reactions like #1 and #4 before they start.
