Your current setup has two compounding failure modes: **mixing incompatible feedback altitudes** (brainstorms, structural critique, and sign-off) in one room, and **putting the only review on Friday** right before Monday handoff—guaranteeing late surprises and zero buffer.

With a 5-person pod across PT, ET, and CET, your real live overlap is narrow (**~8:30–10:00 AM PT / 11:30 AM–1:00 PM ET / 5:30–7:00 PM CET**). Spend that overlap on high-ambiguity alignment early in the week, and move craft polish and sign-offs async with a 24-hour turnaround.

---

### 1. The Weekly Cadence (Live vs. Async)

Drop the Friday 60-minute review. Shift live alignment to **Tuesday** and lock handoffs **Thursday**, leaving Friday calm for spec cleanup.

| Day | Format | Mode & Time | Who | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **Mon** | **Weekly Intent Post** | Async (Slack/Linear) | All 5 | Designers post what’s in flight, each item's stage (`30%` / `60%` / `90%`), and what needs live time Tuesday. Eng starts work already signed off the prior Thursday. |
| **Tue** | **Alignment & Critique** | **Live (45 min)**<br>8:30 AM PT / 11:30 AM ET / 5:30 PM CET | All 5 | Early brainstorms (`30%`) and mid-stage structural critiques (`60%`). Eng flags technical constraints early; PM validates problem/scope fit with 3+ days left to iterate. |
| **Wed** | **Design Craft Pair** | Async (Loom + Figma)<br>*or* optional 30m live | 2 Designers | Deep UX/UI craft, edge cases, and component consistency without eating PM/Eng overlap hours. |
| **Thu** | **Pre-Handoff Sign-Off** | **Async (24h window)**<br>Post Wed PM PT / Thu AM CET; lock Thu EOD PT | All 5 | Final sign-off (`90%`) via 3–5 min Loom + Figma + checklist. Only blockers or missed states allowed. |
| **Fri** | **Handoff Prep & Show-and-Tell** | Async (No-meeting) | Designers (prep), All 5 (optional demo) | Designers finalize specs/tickets for Monday. Optional async 2-min Loom thread for wins or wild ideas. |

*(Total live meeting time drops from 60 min/week to **45 min/week**, with an optional 15–30 min Thursday buffer only if an async `90%` review surfaces a genuine blocker.)*

---

### 2. Separate Feedback Altitudes: The 30 / 60 / 90 Contract

Require every live agenda item and async post to declare one stage. This is what stops stakeholders from re-litigating strategy right before handoff or nitpicking pixels during a brainstorm.

| Stage | What’s Shown | Allowed Feedback | Out of Bounds |
| :--- | :--- | :--- | :--- |
| **30% — Explore** | Flows, rough wires, 2–3 competing directions | Problem framing, user value, direction choice, major eng feasibility red flags | Visual polish, microcopy, minor edge cases |
| **60% — Critique** | Chosen direction, core screens, main states | Usability, hierarchy, scope tradeoffs, edge cases, design-system fit | Re-opening the core problem (unless new data emerged) |
| **90% — Sign-Off** | Final UI, empty/error states, eng specs | Ship blockers, missing states, spec clarity | New ideas, directional pivots, subjective styling |

**The Anti-Ambush Rule:** If PM or Engineering misses the `30%` and `60%` windows, they forfeit the right to request a directional pivot at `90%`. If a true P0 business or technical blocker appears on Thursday, the **PM explicitly moves the Monday handoff date** rather than forcing a weekend designer crunch.

---

### 3. How to Structure Each Format

#### Live Tuesday Session (45 minutes)
* **Pre-read (posted by Monday EOD CET / afternoon PT):** Link to Figma, stage tag (`30%` or `60%`), 2-sentence goal, and 2–3 specific questions.
* **Per item (max 2 items, ~20 min each):**
  1. **2 min — Context:** Presenter states the stage and specific questions (no screen-by-screen tour).
  2. **3 min — Silent Figma commenting:** Everyone drops sticky notes/comments quietly. This prevents the loudest voice from anchoring the room and helps across time-zone energy differences (morning PT vs. late-afternoon CET).
  3. **12 min — Facilitated discussion:** Address only comments matching the declared stage.
  4. **3 min — Decisions & next steps:** Presenter recaps what’s changing and confirms who owns open questions.

#### Async Thursday Sign-Off (`90%`)
Use a fixed Slack/Linear template so reviewers can respond in under 10 minutes:
* **Stage:** `90% Sign-Off` (Target Monday handoff)
* **Walkthrough:** 3–5 min Loom covering the happy path, key edge cases, and what changed since Tuesday.
* **Figma link:** Pointing directly to the "Ready for Dev" frame.
* **Explicit asks by role:**
  * `@PM`: Confirm scope/acceptance criteria match ticket.
  * `@Eng`: Confirm feasibility and flag any missing states/specs.
* **Cutoff:** React with ✅ (or comment blockers) by **Thursday 4:00 PM PT / Friday 1:00 AM CET** (which gives CET all day Thursday and PT all workday Thursday).

---

### 4. Time-Zone Guardrails (PT / ET / CET)

* **Protect the 90-minute Golden Window:** Keep all recurring live sessions inside **8:30–10:00 AM PT / 11:30 AM–1:00 PM ET / 5:30–7:00 PM CET** (adjusting briefly during the 2–3 weeks per year when US and EU daylight saving switches don't align).
* **Enforce a 24-hour Async SLA:** Because CET wraps up just as PT starts, posting a review at 2 PM PT means CET won't see it until the next morning. Always start async sign-offs a full business day before the lock deadline.
* **Default to "Approve by Exception" only at `90%`:** If someone doesn't flag a blocker within the 24-hour window on work they already saw at `30%`/`60%`, design proceeds to handoff. (Keep `30%`/`60%` active-input, not passive.)

---

### 5. Rolling This Out Next Week
1. **Run a 15-minute reset** on Monday/Tuesday to agree on the `30/60/90` contract and the Anti-Ambush Rule as a team—frame it around *protecting engineering velocity* as much as designer sanity.
2. **Cancel the Friday meeting immediately** and move the calendar invite to Tuesday at 8:30 AM PT / 5:30 PM CET.
3. **Run it for 3 weeks, then retro** for 10 minutes on whether Tuesday needs 60 minutes instead of 45, or if the two designers want a standing 30-minute Wednesday craft sync.
