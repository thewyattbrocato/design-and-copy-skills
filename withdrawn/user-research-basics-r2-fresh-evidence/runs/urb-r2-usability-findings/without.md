# Usability findings: Submit a Crew Receipt & Split Across Job Sites

**Sample:** 5 sessions of 20 minutes on a prototype. Four were field crew leads (P1, P2, P4, P5). P3 is an office bookkeeper recruited by mistake, so P3 is excluded from the counts below. P4's split attempt wasn't observed because the screen share froze.

## Bottom line
Photo upload worked, but **splitting across jobs is hard to find** and **"Reimburse to: Company Card" is confusing**. Fix both before release.

## 1. "Split Job" is hidden in the "..." menu (high priority)
**All 3 field leads whose split attempt we observed had trouble.**

| Participant | What happened | Outcome |
|---|---|---|
| P1 (roofing) | Tapped "Add Line Item" twice while trying to split $340 60/40 | Found "Split Job" after ~90s |
| P2 (electrical) | Looked under the Job Site dropdown, never opened "..." | **Gave up:** "I'd just text the office" |
| P5 (HVAC) | Tried "Add Line Item" first, saw it stayed on the same job | Found "Split Job" after ~45s |

- **P4 (possible wrong allocation, unconfirmed):** after the freeze, said "I think I just put it all on Job A."
- **Contrast:** P3, the bookkeeper, found it in ~15s, so including P3 would make the feature look easier than it was for field leads.

**Proposed change:** put a visible "Split across jobs" action directly under the Job Site dropdown. P1 and P5 also suggest "Add Line Item" is being read as the way to split.

## 2. "Reimburse to: Company Card" reads as contradictory (high priority)
**All 4 field leads questioned or hesitated over it.**
- P1 asked whether the company owed him cash.
- P2: "If I paid on the company card, why does it say reimburse?"
- P4 wasn't sure whether he was getting paid back personally.
- P5 worried he had picked the wrong payment method.

**Proposed change:** label this "Paid with: Company card", and show "Reimburse to" only when someone is owed money. **Engineering question:** does this field store the payment method, the reimbursement destination, or both?

## What worked
Receipt photo upload succeeded in all 5 sessions.

## Also noted
P3 asked about bulk CSV export for accounting. This is one request from a non-target user and outside this flow.

## Next check
**Retest both changes with 5 field crew leads**, using the same 60/40 task and no hints. Show the per-job dollar amounts on the confirmation screen, then ask each person, "Where did this cost go, and is anyone paying you back?"

That tests whether people can find the split, whether it lands correctly (the gap P4 left), and whether the payment wording is clear. A reasonable bar is at least 4 of 5 getting all of it right unaided.

*These are small-sample, prototype results. They're good evidence of where people struggle, not of how often it will happen in production. The proposed changes haven't been tested.*
