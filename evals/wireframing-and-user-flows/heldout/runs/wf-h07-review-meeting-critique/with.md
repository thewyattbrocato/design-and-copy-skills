### What will go wrong in this meeting

The draft invite practically guarantees you leave a 30-minute review with cosmetic opinions and no locked flow:

- **"which layout looks cleanest and feels most modern!"** hands reviewers an open aesthetic prompt. With no other rubric, a VP of Marketing will evaluate visual polish on unfinished grey boxes, and stakeholders will debate personal taste instead of task structure.
- **"make the header pop more or try a warmer look"** directly invites color, tone, and styling feedback at the wrong layer—contradicting what a greybox wireframe is for.
- **No fidelity contract.** If you don't state upfront that fonts, colors, spacing, and header weight are unstyled placeholders, reviewers will burn the meeting reacting to rough borders and missing brand feel.
- **Marketing and Ops will pull in opposite directions without a shared decision.** In 30 minutes with no agenda or concrete questions, Marketing leans toward first-impression polish while Operations worries about intake rules and rework—so time runs out before either agrees on the core workflow.
- **The expensive portal flaws stay invisible.** Nothing prompts them to check step order, missing states, or handoffs—so you risk shipping happy-path-only screens that break on paused/saved drafts, rejected or missing documents, `Pending Ops review` holds, duplicate partner accounts, or teammate role/permission limits.

---

### Rewritten Slack message

*(Replace the two bracketed notes with the actual structural difference between your layouts before sending—if the layouts only differ in button placement or spacing, drop to one layout instead.)*

> Hey team — ahead of tomorrow's 30-min review, here are the **low-fidelity wireframes** for the partner onboarding portal.
>
> **Quick framing:** These are intentionally unstyled grayscale placeholders—colors, fonts, spacing, and header styling aren't designed yet. I'll park visual tone and brand feel for the next pass once we lock the flow. For tomorrow, I'm looking to pick one structural direction and catch missing steps or edge cases while changes are still cheap.
>
> **Two options to compare:**
> - **Option A (`[e.g., step-by-step wizard]`):** guides partners one stage at a time; easier to focus, harder to jump ahead or see everything required upfront.
> - **Option B (`[e.g., open checklist hub]`):** shows all onboarding tasks on one screen; better when partners pause to gather docs across teammates, busier at first glance.
>
> **3 questions to decide in the meeting:**
> 1. **Structure:** Given how partners actually onboard with us, does Option A or B better fit how they work—especially when they have to pause mid-way and come back?
> 2. **Step order & gating:** Are we asking for anything too early (risking partner drop-off) or too late (creating Ops rework)—like tax/banking details or contract sign-off?
> 3. **Holds & recovery:** If a document fails review, a partner invites a teammate, or an application sits pending Ops approval, is it clear who acts next and how the partner fixes it without restarting?
>
> If you have brand/visual notes as you skim, drop them in a thread labeled "Visual pass" so we don't lose them—we'll tackle those right after structure is locked.

**Quick pre-send check on the wireframes themselves:**
- Keep them strictly grayscale (no accidental brand tint, drop shadows, or polished cards that invite visual debates anyway).
- Make sure labels and sample rows use real partner-onboarding terms—including a long company/document name and a missing or rejected item—not `Lorem ipsum` or `Document 1`.
- Ensure backward/edit paths and at least the key non-happy states (empty, validation error, upload failure, pending review) are visible to walk through.

---

### How to steer the 30-minute review

#### Time-boxed run of show

| Time | Goal | Move |
| :--- | :--- | :--- |
| **0–3 min** | Set the rules | Re-state the fidelity contract aloud. Name the exit criteria: *one chosen layout + list of missing steps/states*. Show where you're capturing visual/brand notes so Marketing feels heard, not dismissed. |
| **3–12 min** | Walk the flow | Drive the screen yourself end-to-end: invite/entry → key submission → **one non-happy path** (e.g., rejected doc or `Pending Ops review`). Don't open with *"What do you think?"* |
| **12–23 min** | Answer the 3 questions | Go question by question from the Slack note. Compare options on **partner workload and Ops triage visibility**, not appearance. |
| **23–27 min** | Stress-test edge cases | Check realistic failures: partner closes tab mid-flow, non-admin teammate opens the link, long legal entity name wraps, zero completed items on first login. |
| **27–30 min** | Lock & hand off | Read back: winning option, structural edits before next review, parked visual items, and **when** header/tone/brand styling gets reviewed next. |

#### Live pivots when feedback drifts to aesthetics

- ***"Make the header pop more" / "Try a warmer look"***
  > "Noted in the visual-pass parking lot—we'll explore tone next round. Right now, which single item at the top needs to grab a partner's attention first, or is the primary action getting lost?"
- ***"Option A feels cleaner" / "More modern"***
  > "What specifically makes it easier to scan—fewer items per step, clearer status, or seeing less text at once? And does that still work when a partner leaves halfway and comes back next week?"
- ***"This feels cluttered / busy"***
  > "Which two details on this screen aren't needed for the partner to finish this step—or for Ops to approve it?"
- ***"Can we just tuck that into Settings / a later tab?"***
  > "What problem are we solving—is this step happening too often and getting in the way for most partners, or does it only apply to certain partner tiers?"
- ***"We need to make sure this feels on-brand"*** *(VP of Marketing)*
  > "Agreed—let's keep that at the top of the visual-pass list right after today. For this round, do the step titles and status labels match how we actually talk to partners?"

Write the parked visual items in a visible doc during the meeting so you never have to argue with them—just capture, pivot to structure, and confirm when they return.
