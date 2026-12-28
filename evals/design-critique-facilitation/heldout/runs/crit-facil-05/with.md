### 1. Separate the Three Jobs (Replace the Friday Catch-All)

Stop running ideation, critique, and sign-off in one meeting. Each has a different goal, timing, and output:

| Forum | Purpose | Timing | Format | Output |
| --- | --- | --- | --- | --- |
| **Collaborative ideation** | Explore raw directions together before a concept hardens | Early (start of a problem/sprint) | **On-demand live (30–45 min)** or async FigJam/sketching | 2–3 rough directions to narrow |
| **Design critique** | Evaluate concrete work against shared user & business goals | Mid-stream (**Tue/Wed**—cheap to change) | **Async pre-read + 1 weekly live slot (45 min)** | Prioritized risks & questions; presenter owns final call |
| **Design review (sign-off)** | Confirm build readiness, edge cases, and handoff scope | Late (**Thu/Fri**—after critique is resolved) | **Async checklist & approval** (15-min live fallback only if blocked) | Go / no-go for Monday engineering handoff |

**Anti-ambush rule:** By Thursday/Friday sign-off, major structural and directional questions are closed. New strategic ideas or taste debates are logged for a future iteration unless they expose a critical technical or user blocker.

---

### 2. Async vs. Live Split Across PT / ET / CET

With a 9-hour gap between PT and CET, your shared synchronous window is roughly **8:00–9:30 AM PT / 11:00 AM–12:30 PM ET / 5:00–6:30 PM CET**. Treat that window as scarce and move everything that doesn't require real-time debate to async.

**Default to async (24-hour comment window so both CET and PT get a full workday):**
- **Context & walkthroughs:** 2–4 minute recorded walkthrough + written brief posted 18–24 hours before any live session. Never burn live time on a click-by-click tour.
- **Narrow checks & polish:** Copy tweaks, visual states, component swaps, and single-screen sanity checks (Slack/Figma thread).
- **Handoff sign-off:** Final specs, edge-case QA, and engineering feasibility sign-off.
- **Closing the loop:** After iterating, the designer posts a 3–5 bullet recap of what changed, what stayed the same, and why (tied to goals).

**Reserve live overlap strictly for:**
- **Mid-week cross-functional critique:** Complex trade-offs where async comments revealed conflicting constraints (UX vs. engineering scope vs. PM goals). If async threads already converged, shorten or cancel the call.
- **On-demand ideation:** Scheduled only when kicking off a new flow—invite only the subset needed (e.g., 1 designer + PM + 1 engineer), not always all 5 people.
- **Fast 10–15 min pair huddles:** Triggered whenever an async comment thread loops past 2–3 back-and-forths without resolution.

---

### 3. Recommended Weekly Cadence

| Day | Activity | Mode | Window / Timing |
| --- | --- | --- | --- |
| **Monday** | Engineering handoff starts on already-approved work; ad-hoc pair checks or on-demand ideation for next cycle's work | Async / On-demand live | Overlap window only if live |
| **Tuesday (by EOD CET / midday PT)** | Designers post **Critique Brief + Figma link + 2–4 min walkthrough** for mid-stream work | Async | 18–24 hr pre-read before Wed call |
| **Tuesday–Wednesday (pre-call)** | PM & engineers drop goal-anchored pre-comments in Figma/Slack | Async | Each person's own workday |
| **Wednesday** | **Weekly Design Critique (45 min)**—1–2 pieces max, focusing only on high-risk questions and unresolved async threads | **Live (all 5)** | **8:30–9:15 AM PT / 11:30 AM–12:15 PM ET / 5:30–6:15 PM CET** |
| **Thursday** | Designers iterate on Wednesday feedback and post a short **Decision Recap** + handoff-ready spec for sign-off | Async | 24-hr sign-off window |
| **Friday** | **Async Sign-Off / Handoff Lock** (PM + engineers confirm readiness in thread; optional 15-min overlap huddle *only* if a blocker remains) | Async (live fallback) | Sign-off complete before CET EOD Friday |

---

### 4. Format Structure for the Wednesday Live Critique (45 min)

**Mandatory async brief (required 18–24h ahead; no surprise reveals live):**
1. **User & business goal** (what success looks like).
2. **Fidelity stage & locked constraints** (what is fixed vs. still fluid).
3. **In-scope questions** (2–3 specific things you want tested).
4. **Out-of-scope boundaries** (e.g., "ignore visual polish and final copy—focus on flow and state transitions").
5. **Who needs to weigh in and by when.**

**Timed agenda (1–2 pieces; split steps 2–4 per piece if showing two):**
1. **Kickoff & scope check (3 min):** Facilitator confirms the session is for *analysis* (not brainstorming or sign-off), names the note-taker, and points to the parking lot.
2. **Framing recap (3–5 min):** Presenter briefly recaps goal, constraints, and the 2–3 open questions—skipping the full walkthrough since everyone had the async recording.
3. **Silent review / pre-comment scan (5 min):** Group reads existing async comments and adds final notes quietly so louder or more senior voices (e.g., PM/lead) do not anchor the room.
4. **Facilitated critique (25–27 min):** Start with domain lenses first (engineering constraints, edge cases) before leadership/PM weigh in. Focus strictly on the stated questions:
   - Convert gut reactions (*"feels clunky"*) and prescriptions (*"make it a modal"*) into goal-anchored critique (*"What user or technical risk are you seeing with the current pattern?"*).
   - Park live redesigns and roadmap debates immediately.
5. **Wrap-up & ownership (5 min):** Note-taker recaps key themes and parked items; presenter confirms what they heard and states when they will post the Thursday decision recap.

**Roles for a 5-person team (rotate weekly):**
- **Presenter:** Frames the work, clarifies factual constraints, listens without defending, and owns the final design decision afterward.
- **Facilitator (never the presenter—typically the other designer or PM):** Protects timeboxes, enforces scope boundaries, pulls in quieter/remote lenses, and parks live redesigns.
- **Note-taker (rotating engineer or PM):** Captures themes, open questions, and parking-lot items so the presenter can listen instead of typing.

---

### 5. Ground Rules to Paste into the Wednesday Invite

- Critique the design against stated user and business goals, never the designer.
- Anchor every comment to a specific element and explain *why* it helps or hurts; back up "I like / don't like" with a mechanism.
- Diagnose problems instead of live-redesigning in the call; park alternative UI ideas for the presenter to weigh afterward.
- Respect stated fidelity and out-of-scope boundaries; roadmap and sign-off calls happen in their own forums.
- The presenter listens first and owns the final call afterward.

*Note: During the 2–3 weeks each spring/fall when US and European DST transitions don't align, the PT–CET gap temporarily narrows to 8 hours, giving you an extra hour of overlap if needed.*
