Your current setup has two structural bugs: **mixing critique stages** (divergent brainstorms and convergent sign-offs require completely different mindsets) and **anchoring on Friday** (zero buffer before Monday handoff, so any substantive feedback feels like an ambush).

For a 5-person team across PT / ET / CET, your realistic live overlap is narrow—roughly **8:30–10:00 AM PT / 11:30 AM–1:00 PM ET / 5:30–7:00 PM CET** (aim for the **8:30–9:30 AM PT / 5:30–6:30 PM CET** slot so Europe isn't working past dinner). Treat that hour as scarce and move everything else async.

---

### 1. Split Feedback by Stage (Stop Mixing Modes)
Require every review—live or async—to be tagged with one of three stages so everyone knows what kind of feedback is in bounds:

| Stage | What’s shown | Feedback allowed | Feedback *not* allowed |
| :--- | :--- | :--- | :--- |
| **30% Explore** | Flows, sketches, rough wireframes, 2–3 options | Problem framing, scope, technical feasibility, missing constraints | Visual polish, copy, pixel details |
| **60% Refine** | Core screens, key interactions, trade-offs | Usability, edge cases, engineering complexity, component reuse | Re-litigating the core problem |
| **90% Ready** | Final UI, states, copy, handoff specs | Missing states, blockers, QA/implementation gaps | Directional pivots |

---

### 2. Recommended Weekly Cadence (Move Off Friday)

Replace the single Friday 60-minute review with **one live working critique**, **one async sign-off window**, and **optional designer pairing**:

* **Monday (Async Prep)** — Designers post a 2–4 min Loom + Figma link + stage tag (`30%` or `60%`) by **Monday EOD CET / midday PT**. Everyone watches/comments async before Tuesday.
* **Tuesday, 45 min (Live — All 5)** — **Working Critique (30% & 60% only)**
  * *Slot:* 8:30–9:15 AM PT / 11:30 AM–12:15 PM ET / 5:30–6:15 PM CET.
  * *Format:* No live walkthroughs (already watched async). Spend 15–20 min per topic (max 2–3 topics) debating trade-offs, technical constraints, and scope.
  * *Why Tuesday:* Engineers and PM shape direction early; designers get Wed–Thu to actually iterate.
* **Thursday (Async Sign-Off — 90% Ready)**
  * Designers post final work for Monday's sprint by **Wednesday EOD PT / Thursday morning CET** with a **24-hour review window** (cutoff: Thursday EOD PT / Friday morning CET).
  * *Rule:* Thumbs-up or silence by the cutoff = approved for Monday handoff.
* **Friday (Protected Deep Work + Optional 15-min Blocker Huddle)**
  * No standing review. Only if a true *blocker* surfaces in Thursday’s async sign-off do the specific people involved grab 15 minutes during the overlap window.
* **Optional: Designer Craft Pair (1–2x/week, 20–30 min)**
  * Just the 2 designers (live if their time zones overlap well, async Looms otherwise) to handle UI craft/system consistency without pulling engineers and PM into pixel debates.

---

### 3. Async vs. Live Split Across Time Zones

| Keep Async (24-hour SLA) | Reserve Live Overlap For |
| :--- | :--- |
| Walkthroughs & context-setting (Loom + Figma) | Ambiguous **30% Explore** framing & trade-offs |
| **90% Ready** sign-offs, copy tweaks, visual polish | Cross-functional tension (UX vs. eng cost vs. PM scope) |
| Status updates / "FYI" shares | Any Figma comment thread that exceeds **3 back-and-forths** (escalate to a 15-min huddle) |

**Time-zone guardrails:**
* **24-hour review windows** for all async sign-offs so CET isn't reviewing at 8 PM and PT isn't waking up to expired deadlines.
* **Watch the DST gap:** For ~2–3 weeks in March and October/November, US and European daylight saving switches are out of sync—explicitly confirm whether the Tuesday slot anchors on PT/ET or CET.

---

### 4. Three Rules to Eliminate "Ambushes"
1. **3-Line Critique Brief** at the top of every Slack post / Figma frame:
   * **Stage:** `30%` / `60%` / `90%`
   * **Goal & Constraints:** What we're solving and what's fixed
   * **Feedback wanted / out of scope:** Explicit questions to answer
2. **No Directional Pivots at 90%:** If PM or engineering raises a fundamental direction change on Thursday, the PM explicitly chooses between (a) slipping Monday’s handoff or (b) shipping as-is and logging a v2—never forcing a Friday scramble.
3. **Engineers enter at 30%, not 90%:** Having your 2 engineers in Tuesday's live critique is the single biggest lever—most "ambushes" are just late-discovered technical constraints.
