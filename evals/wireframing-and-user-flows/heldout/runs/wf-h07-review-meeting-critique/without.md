That Slack message is setting the room up to spend 30 minutes debating paint colors on a blueprint.

---

### 1. What’s going to go wrong

1. **You invited aesthetics critique on a structural artifact.**
   *"Cleanest," "most modern," "pop more,"* and *"warmer look"* actively tell stakeholders to evaluate visual polish on greyboxes that have no color, typography, imagery, or real copy. You’ll leave with subjective, non-actionable opinions instead of catching missing steps, wrong field order, or broken handoffs.
2. **You turned the designer into a preference-taker.**
   Asking *"which layout looks..."* and *"open to thoughts"* without a recommendation invites design-by-committee (*"combine the top of A with the bottom of B"*). Stakeholders stop diagnosing problems and start art-directing pixels.
3. **Marketing and Ops will talk past each other.**
   A **VP of Marketing** naturally optimizes for first impression, tone, and low friction; a **Head of Operations** optimizes for complete data, approvals, edge cases, and fewer support tickets. With no shared goal or assigned review lenses, those two priorities will collide and burn the whole 30-minute slot.
4. **No scope, context, or decision is stated.**
   *"Hey team!"* treats two senior decision-makers like an FYI list and leaves out the scenario, fidelity stage, and what actually needs to be approved tomorrow. Expect the first 10 minutes to vanish into *"Wait, why is it all grey?"*, *"Is this final copy?"*, and *"Wait—when does this happen in the partner lifecycle?"*
5. **You risk approving a shaky foundation.**
   Busy VPs will either skim the attachment at minute zero or drop an aesthetic hot take in Slack beforehand, anchoring the whole meeting on the wrong layer. If structural gaps survive past tomorrow, they surface *after* visual design is done—when changes cost 5× more.

---

### 2. Rewrite the Slack invite

Keep it short and scannable, name both stakeholders, state the fidelity boundary, put a recommendation on the table, and give Marketing a clear future slot for visual feedback (so they don't feel brushed off).

> Hi [VP Marketing Name] and [Head of Ops Name] — ahead of tomorrow’s 30-min review, here are the **greybox wireframes** for the partner onboarding portal: [link]
>
> **Stage & goal:** Structure only — we’re locking **flow, required steps/fields, and handoffs** before visual design starts. Color, typography, header styling, and final copy are intentionally out of scope for this pass (visual direction review is on [date]).
>
> **Our recommendation:** **Option A ([e.g., guided step-by-step flow])** over **Option B ([e.g., single-page checklist])** because [1-line rationale, e.g., it lowers day-1 overwhelm while still capturing Ops’ required verification docs before activation].
>
> **What we need each lens to check:**
> - **Ops ([Head of Ops Name]):** Any missing fields, approval gates, or exception states (e.g., incomplete docs, multiple partner contacts)?
> - **Partner experience ([VP Marketing Name]):** Does this sequence set clear expectations and keep momentum low-friction for a brand-new partner?
>
> **Before tomorrow (~5 min):** Skim screens [1–4] and drop any *structural blockers* or open questions in this thread so we can spend the live 30 minutes resolving tradeoffs instead of reading screens aloud.

*(Fill in `[brackets]` with real details; if there’s only one layout, cut the Option B comparison and name the 1–2 riskiest assumptions you want pressure-tested.)*

---

### 3. How to steer the 30-minute review

Stamp a subtle banner directly onto the frames (`WIREFRAME · STRUCTURE ONLY · PLACEHOLDER COPY & STYLE`)—people respond to what’s on screen, not what you said in Slack yesterday. Then run a tight clock:

| Time | Segment | What the designer does |
| --- | --- | --- |
| **0:00–0:03** | **Reset the contract** | Re-state the one decision needed today, what’s out of scope, and the exact date for the visual/brand review (gives Marketing confidence their input isn't being lost). |
| **0:03–0:08** | **Walk the scenario, not the boxes** | Narrate one concrete partner journey end to end (*invite clicked → setup → submitted/pending*). State your recommended structure and the single tradeoff vs. any alternative. |
| **0:08–0:18** | **Lens-by-lens critique** | Go **Ops first (5 min)**, then **Marketing (5 min)**. Putting hard operational requirements on the table first prevents debating tone on a flow that won’t actually work. Replace *"what do you think?"* with specific prompts (below). |
| **0:18–0:25** | **Resolve 1–2 real tradeoffs** | Turn tension into explicit choices (*"Adding X upfront saves Ops manual chasing but adds ~2 min to step 2 — which do we prefer for launch?"*). Park unresolved deadlocks with a single owner and deadline. |
| **0:25–0:30** | **Lock & confirm** | Read back: (1) approved flow, (2) required structural changes + owner of missing inputs, (3) items parked for visual design, (4) next review date. Post that summary in Slack right after. |

#### Prompts to use instead of *"Which looks cleanest?"*
- **To Head of Ops:** *"Walking this journey, where does it break? What happens when a partner submits incomplete docs or invites a teammate?"*
- **To VP of Marketing:** *"Given those required steps, where would a brand-new partner hesitate, bounce, or not understand what happens next?"*
- **To both at minute 25:** *"Aside from parked visual polish, is anything blocking us from taking this structure into visual design?"*

#### Redirect scripts for likely derailments
- **Aesthetics / "make the header pop" / "warmer look":**
  *"Good note for brand tone — I’m parking warmth and header treatment for the [date] visual review, where we can judge it with real colors and copy. Looking at just this box today, is the right information or action missing from the top?"*
- **"Combine Option A’s top with Option B’s bottom":**
  *"Before I mash them together, what problem is A’s top solving for you, and what risk does B’s bottom reduce? Let’s fix the underlying constraint cleanly."*
- **Marketing vs. Ops tug-of-war (friction vs. completeness):**
  *"Both are real. Option 1 collects all Ops fields upfront; Option 2 uses progressive disclosure—minimum to start, then gates [activation/payout] on the rest. Which tradeoff fits launch better?"* *(If still stuck after ~3 min, assign one tie-breaker and a dated call—don’t burn the meeting.)*
- **Copy nitpicks on placeholder text:**
  *"Flagging that line as placeholder copy—I’ve logged it for the copy pass. Structurally, does that *type* of info belong at this step?"*
- **If aesthetic replies still arrive in Slack beforehand:**
  *"Thanks — captured the warmth/header feedback for the [date] visual pass. Tomorrow we’ll keep the 30 minutes on flow and missing steps so nothing blocks moving into design."*
