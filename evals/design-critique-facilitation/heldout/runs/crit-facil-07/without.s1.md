Start by helping her separate **tone** from **signal**, and anchor everything to the **stage of the work**: this is an early navigation wireframe, so only feedback about information architecture (grouping, labels, findability) belongs in scope right now.

### 1. Classify and Triage Each Comment

| Comment | Type | Action | Why |
| :--- | :--- | :--- | :--- |
| **1. "This whole sidebar feels messy."** | **Vague gut reaction** (symptom without a cause) | **Follow up to clarify** | Don't redesign blindly or dismiss it. "Messy" could mean too many top-level items, unclear grouping, or just low-fi visual clutter. |
| **2. "Why did you even group Billing under Team? Just copy Stripe's left nav."** | **Prescriptive solution** hiding a valid IA question | **Unpack the question; set aside the prescription** | Borrowing Stripe's nav wholesale ignores your product's roles and scope—but questioning where Billing lives *is* right on target for this stage. |
| **3. "New admins might not realize Integrations lives under Settings—our support tickets show people look for webhooks on the top level."** | **Evidence-backed user insight** (high-signal, right stage) | **Act on it** | Names a specific persona, a findability risk, and real behavioral data. This is the exact feedback an early wireframe is meant to surface. |
| **4. "Not a fan of the gray background."** | **Subjective preference / wrong stage** | **Set aside (park)** | Personal taste on visual polish is out of scope for a low-fi nav wireframe. Debating it now derails the review. |

---

### 2. How to Reply Without Starting a Fight

Keep replies short, neutral, and anchored to user goals rather than personal defense:

* **Comment 1 (Clarify):** *"Can you point to which section feels cluttered or hard to scan? I'm focused on the grouping and hierarchy right now and want to make sure I'm fixing the right thing."*
* **Comment 2 (Redirect from prescription to problem):** *"Good flag to pressure-test Billing's placement. I put it under Team because [brief rationale, e.g., only team owners manage seats/invoices]. Are you seeing users expect it at the top level, or is there a specific part of Stripe's structure you think fits our workflows?"*
* **Comment 3 (Validate & pull the thread):** *"Super helpful—especially the support ticket context. I'll explore bringing Integrations/Webhooks up to the top level. If you have 2–3 recent ticket links handy, I'd love to skim them."*
* **Comment 4 (Politely park):** *"Fair—this is just placeholder wireframe styling while we lock down the nav structure. I'll share color and visual direction in the next pass."*

---

### 3. How to Close the Loop After Revising

Once she decides what to change and posts v2, she should close the loop in a way that shows she listened while keeping ownership of the design:

1. **Post a short 3-bucket summary** (in Slack or a top-level Figma note) when sharing the updated wireframe:
   * **Changed (and why):** *"Moved Integrations to the top level based on support tickets showing new admins look for webhooks immediately."*
   * **Kept as-is (and why):** *"Kept Billing under Team for now because [user/permission reason]; we can flag it to test if we see confusion."* (Explaining trade-offs with user logic—not *"I liked it better"*—prevents a power struggle.)
   * **Parked for later:** *"Visual styling (including sidebar colors) is still placeholder; we'll review visual polish once IA is approved."*
2. **Resolve each Figma thread with a one-liner** (*"Updated in v2—moved to top level"*, *"Parked for the visual pass"*). People rarely escalate when they can see their comment was registered and intentionally dispositioned.
3. **Set guardrails on the next share:** Add a two-line header to future early mocks: *"Stage: Early IA wireframe. Looking for feedback on: grouping, labels, findability. Not looking for feedback on: colors, spacing, final UI."* That gives her an easy, non-confrontational reference point whenever off-stage comments come in.
