### What will go wrong in this meeting

The draft invites both reviewers to judge the wrong layer—with only 30 minutes on the clock:

- **Marketing hijacks the room on aesthetics.** Asking *"which layout looks cleanest and feels most modern"* plus *"make the header pop more or try a warmer look"* practically guarantees the VP of Marketing spends the meeting debating visual tone, warmth, and header treatment on unstyled greyboxes.
- **No fidelity contract.** Nothing signals that colors, typography, spacing, and copy polish are intentionally deferred placeholders. Reviewers will critique the wireframes as unfinished visual designs instead of structural flows.
- **Operations gets sidelined—and expensive gaps slip through.** The Head of Operations owns onboarding throughput, approvals, exceptions, and handoffs, not header styling. Without targeted prompts, you will miss structural bugs that are costly to fix later: wrong step order, missing approval/pending holds, unrecoverable validation errors, unclear partner ownership, and lost draft data on back/edit.
- **No decision criteria.** An open *"take a look and let me know"* with two stakeholders who optimize for different things (brand impression vs. operational readiness) produces scattered opinions and ends at minute 30 with no locked flow.
- **Risk of fake layout options.** Asking which layout *"looks cleanest"* implies visual comparison. If the attached options only tweak styling or widget placement rather than underlying structure, the team will argue over cosmetics instead of picking the right onboarding architecture.

---

### Rewritten Slack invite

```text
Hey both — sharing the low-fidelity greybox wireframes ahead of tomorrow's 30-min partner onboarding portal review.

Quick note on scope: typography, colors, header styling, and final brand tone are intentionally unstyled placeholders right now. We'll cover visual polish and voice in the next pass once the flow is locked.

For tomorrow, we're trying to lock the flow structure and catch missing cases before visual design starts. Before we meet, please focus on:

1. Step order & friction (Marketing + Ops): Are we asking partners for the right details in the right order—or asking for heavy info (e.g., compliance/tax docs) too early?
2. Triage & decision readiness (Ops): On the review/status screens, do you have the fields you need to approve, hold, or send back a partner without digging?
3. Exception & wait paths (Ops): Do our non-happy paths cover what actually happens when docs are incomplete, verification fails, an application sits in "Pending review," or a partner edits after submitting?
4. Expectations & layout fit (Marketing + Ops): [If sharing options A/B:] Between Option A (linear wizard) and Option B (checklist hub), which fits how partners actually onboard and where they tend to drop off? Does each step clearly set expectations for what happens next?

If you have notes on warmth, header emphasis, or copy polish, drop them in a quick thread and I'll park them for the visual design pass so we keep tomorrow focused on structure.

Goal by end of the 30 min: pick one flow direction, confirm missing edge cases, and greenlight moving to visual design.
```

*(Swap the bracketed line for the actual structural difference between your attached options—or delete it if you're only reviewing one flow.)*

---

### How to steer the 30-minute review

#### Timebox the agenda
- **0–3 min — Set the contract and exit goal.** Repeat out loud: *"Everything here is grayscale placeholders—we're locking step order, required info, and failure/wait states today. Brand tone and header polish are parked for next pass."*
- **3–18 min — Walk the flow end to end.** Trace **entry → decisions → async waits → completion → back/edit loops**. Explicitly pause on non-happy states (first-time/empty partner view, inline validation error, loading/disabled submit, pending Ops review, rejected/needs-revision, and whether drafts persist on `Back`/`Edit`).
- **18–26 min — Resolve structural trade-offs.** Compare options on workload (e.g., partner drop-off vs. Ops review speed), not visual preference. Flag backend/policy unknowns (e.g., upload limits, approval SLAs, role-gated views).
- **26–30 min — Lock decisions and next pass.** Read back: chosen structure, open edge cases + owner, and the exact date/pass when Marketing will weigh in on visual warmth and voice.

#### Redirect vague visual feedback into structural questions

| What they say | How to respond in the room |
| --- | --- |
| *"Make the header pop / try a warmer look."* | *"Good note—parking tone for the visual pass. Right now, which item at the top needs to grab a partner's attention first, or is the primary action getting lost?"* |
| *"Option B looks cleaner / more modern."* | *"What makes it easier to use—fewer steps up front, clearer status, or less info on screen? Let's make sure we pick the structure that cuts partner drop-off and Ops rework."* |
| *"This screen feels cluttered / busy."* | *"Which two details on this row aren't needed to decide whether to submit or approve a partner?"* |
| *"Just move that into Settings."* | *"What friction are we solving—is this step happening too rarely, or getting in the way of the main onboarding path?"* |
| *"This headline/copy feels stiff."* | *"Fair—we'll polish voice next. Is the label clear enough right now that a partner knows what to do and what happens after they click?"* |

#### Pre-send check on the wireframes themselves (2 minutes)
Before sending the Slack message, confirm the attachment doesn't sabotage the framing:
- **Strictly grayscale and system fonts**—no stray brand accent, gradient, or drop shadow that invites color feedback.
- **Realistic domain content and worst-case lengths**—real long partner names, document titles, and statuses (no lorem ipsum or `"Item 1"` / `"Partner A"` placeholders that hide wrapping and truncation).
- **Explicit transitions and non-happy states**—labeled arrows with conditions (e.g., `Submit (docs missing)` → `Inline error, inputs kept`) and visible empty, loading, validation, pending-approval, and back/edit states.
- **Genuinely distinct options (if showing more than one)**—each layout should reflect a different mental model or task sequence (e.g., sequential wizard vs. self-serve checklist dashboard) with a one-line structural trade-off underneath.
