Start by giving her a quick mental reset before she replies to anything: **separate tone from signal, and filter by stage.** On an early navigation wireframe, the only decisions on the table are information architecture, grouping, labels, and findability—not visual polish. Doing a 5-minute triage *before* replying keeps her out of defense mode.

---

### 1. How to classify each comment (and what to do with it)

| Comment | Classification | Action | Why |
| :--- | :--- | :--- | :--- |
| **1. "This whole sidebar feels messy."** | **Vague symptom** (unpacked reaction) | **Follow up** | Blunt, not yet actionable—but "messy" often hides a real IA or hierarchy issue (too many top-level items, unclear grouping, dense labels). Needs a clarifying question to find the actual problem. |
| **2. "Why did you even group Billing under Team? Just copy Stripe's left nav."** | **Prescribed solution** hiding a valid IA question | **Split: follow up on the question, set aside the mandate** | "Copy Stripe" is a solution, not a requirement (their product model and user roles differ). The real question underneath—*do users expect Billing under Team?*—is worth checking. |
| **3. "New admins might not realize Integrations lives under Settings—our support tickets show people look for webhooks on the top level."** | **Evidence-backed IA feedback** (high signal, right stage) | **Prioritize & follow up** | This is gold for an early wireframe: specific persona, specific task, backed by support data. Worth pulling a few ticket examples and likely revising. |
| **4. "Not a fan of the gray background."** | **Subjective taste / wrong stage** | **Set aside (park it)** | Placeholder styling isn't up for debate in a wireframe. Don't defend the gray—just acknowledge and defer to the visual pass. |

---

### 2. Sample replies that keep it calm and productive

The goal in every reply is **curious, brief, and non-defensive**:

- **#1 (Unpack the vague reaction):**
  > "Want to make sure I catch what's creating that friction—is it the number of top-level items, how things are grouped, or the visual density? Pointing to 1–2 spots that felt cluttered would help a lot."
- **#2 (Separate the question from the prescription):**
  > "Good flag on Billing placement—I grouped it under Team because [short rationale, e.g., billing permissions map to workspace admins], though I want to check if users expect it higher up. I'll look at Stripe as a reference too, while keeping the structure aligned to our roles."
- **#3 (Validate and pull the evidence):**
  > "Super helpful—this is exactly what I wanted to catch at the wireframe stage. Could you share 2–3 of those tickets or the exact terms people search? I want to see whether surfacing Integrations or Webhooks at the top level solves it."
- **#4 (Park cleanly without debating taste):**
  > "Totally fair—the gray is just wireframe placeholder styling. I'm locking down the nav structure first and will bring in color and visual styling in the next pass."

---

### 3. How to close the loop after revising

Once she's decided what to change, she should close the loop in a way that shows she listened *and* keeps ownership of the design:

1. **Post one short summary** (in Slack or a top-level Figma comment tagging reviewers) grouped into three buckets:
   - **What changed (and why):** Credit the input—e.g., *"Moved Integrations/Webhooks up based on support ticket patterns; tightened top-level grouping to reduce clutter."*
   - **What stayed the same (and why):** Give neutral, user- or system-based rationale—e.g., *"Kept Billing under Team instead of mirroring Stripe 1:1 because our billing permissions are tied to team admins, and we're keeping top-level items under 7."*
   - **What's parked for later:** e.g., *"Colors, contrast, and background styling will be addressed in the hi-fi pass."*
2. **Close individual Figma threads** with a one-liner pointing to the updated frame (e.g., *"Updated in v2—moved Integrations to top level"*) before clicking Resolve so nobody feels silently dismissed.
3. **Frame the next round of feedback upfront** when sharing v2: state the stage and ask 2–3 specific questions (e.g., *"Looking for feedback on label clarity and whether new admins can spot Webhooks right away—visual polish comes next week"*). Setting that boundary early is the best way to prevent future comments like #4.
