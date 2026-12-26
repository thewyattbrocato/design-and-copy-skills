# Submit a Crew Receipt & Split Across Job Sites: Usability Findings

**Sample:** 5 sessions of 20 minutes on a prototype. Counts below cover the **4 field crew leads** (P1, P2, P4, P5). P3 is an office bookkeeper recruited by mistake and is noted separately. P4's split attempt wasn't observed because the screen share froze. Treat results as directional.

## 1. Split Job is hard to find (high priority)
**None of the 3 field leads observed on this task went straight to "Split Job" in the "..." menu.**
- **P1:** tapped "Add Line Item" twice and was stuck ~90s before finding it.
- **P5:** tried "Add Line Item" first, then hunted ~45s.
- **P2:** looked under the Job Site dropdown, never opened "..." and gave up: *"I'd just text the office."*

**Recommendation:** Put a visible "Split across jobs" action directly under the Job Site field. Also consider pointing to it from "Add Line Item", which two people took to be the way to split.

## 2. "Reimburse to: Company Card" is confusing (high priority)
**All 4 field leads questioned or misread it.**
- **P1:** asked if the company owed him cash.
- **P2:** *"If I paid on the company card, why does it say reimburse?"*
- **P4:** on the confirmation screen, wasn't sure whether he was being paid back personally.
- **P5:** worried he'd picked the wrong payment method.

**Recommendation:** Label the payment method "Paid with: Company card", and mention reimbursement only when someone is actually owed money. **Engineering to confirm:** does this field store the payment method, the reimbursement destination, or both?

## 3. Possible wrong job allocation (unconfirmed, investigate)
P4 reached confirmation and said, *"I think I just put it all on Job A."* We don't know what he did or what was submitted. It does suggest he couldn't tell the allocation with confidence.

**Recommendation:** Show each job and its dollar amount on the confirmation screen, if it doesn't already.

## What worked
Photo upload succeeded for all 4 field leads (and P3).

## Parked
P3 found Split Job in ~15s, had no trouble with "Reimburse to", and asked about bulk CSV export. That may matter for office users, but it isn't evidence about field leads.

## Next check
**Retest a revised prototype (visible split action, new payment wording, per-job confirmation) with 4–5 field crew leads who haven't seen it.**

Give them two receipts to split, one paid by company card and one paid out of pocket. After each, ask: *"Which jobs got charged, how much, and does anyone owe you money?"*

Suggested bar to agree on beforehand:
- Each person completes the split unaided.
- Each person answers all parts of the question correctly.
