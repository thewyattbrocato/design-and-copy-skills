Start by resetting the frame with her before diving into the comments: **blunt Figma comments are usually low-effort shorthand, not personal attacks.** Most reviewers aren't trained to give structured critique, so part of her job isn't to obey every comment—it's to *translate* raw reactions into signal, noise, and out-of-scope items.

Anchor the whole review on the **stage of the work**: this is an *early navigation wireframe*. Information architecture (grouping, labels, hierarchy, findability) is in scope; visual polish is not.

---

### 1. Classify Each Comment: Follow Up vs. Set Aside

| # | Comment | Classification | Decision | Why |
|---|---|---|---|---|
| **1** | *"This whole sidebar feels messy."* | **Vague symptom / gut reaction** | **Follow up** | Unactionable as written, but could point to a real IA or density problem. Don't guess what "messy" means. |
| **2** | *"Why did you even group Billing under Team? Just copy Stripe's left nav."* | **Prescribed solution + valid IA question** | **Follow up on the question; set aside the prescription** | Separate the *concern* (does Billing belong under Team?) from the *command* ("copy Stripe"). Another product's IA rarely matches your permissions or user model, but the reviewer may have a real point about Billing's visibility. |
| **3** | *"New admins might not realize Integrations lives under Settings—our support tickets show people look for webhooks on the top level."* | **Evidence-backed IA feedback** | **Act on it** (light follow-up optional) | Gold-standard critique: directly in scope, tied to a specific user group, and grounded in real behavior. |
| **4** | *"Not a fan of the gray background."* | **Subjective preference / out of scope** | **Set aside** | Debating color on a wireframe derails the review into polish before the structure is settled. |

---

### 2. How to Reply Without Spiraling or Starting a Fight

A good rule of thumb: **stay curious, not defensive.** Short, neutral replies lower the temperature and put the burden of clarity back on the reviewer.

- **Comment 1 (Diagnose the vague reaction):**
  > *"Thanks for flagging—when you scan it, is it the number of top-level items, how they're grouped, or the label density that feels cluttered?"*
- **Comment 2 (Address the rationale, decline the copy-paste):**
  > *"Good question—I tucked Billing under Team because both are org-admin-only, whereas Stripe treats Billing as a core product surface. Are you seeing users expect Billing at the top level, or is 'Team' the wrong bucket name for admin settings?"*
- **Comment 3 (Validate and pull the thread):**
  > *"Super helpful context—I didn't know webhooks were coming up in support tickets. I'll explore surfacing Integrations/Webhooks higher up. Do you have 1–2 recent tickets I can skim?"*
- **Comment 4 (Acknowledge and park cleanly):**
  > *"Totally fair—this is just placeholder wireframe styling while we lock down the nav structure. I'll revisit surface colors once we move into visual design."*

---

### 3. How to Close the Loop After Revising

Once she decides what to change, closing the loop cleanly prevents two common failure modes: stakeholders feeling ignored, and comments getting re-litigated in v2.

1. **Reply before resolving.** Never silently click "Resolve" on a Figma comment—even a rejected or parked one. A one-sentence reply explaining the outcome reads as decisive; silent resolution reads as dismissive.
2. **Post a single summary update when sharing v2** (in Slack or a pinned Figma note) using three buckets:
   - **What changed (and why):** Credit the feedback that drove it (e.g., *"Promoted Integrations based on support ticket data on webhooks; separated Billing from Team after reviewing admin workflows"*).
   - **What stayed the same (and why):** State the trade-off calmly without over-explaining (e.g., *"Kept top-level nav to 6 items to avoid crowding; we'll test findability with a few new admins"*).
   - **What's parked for later:** Name out-of-scope items explicitly (*"Background/colors are still wireframe placeholders—visual pass comes after IA is locked"*).
3. **Set the critique guardrail for the next round.** End the v2 note by telling reviewers exactly what she needs from them (e.g., *"For v2, please focus on whether top-level labels make sense for new admins—ignoring colors and icons for now"*). That prevents another round of Comment #4.
