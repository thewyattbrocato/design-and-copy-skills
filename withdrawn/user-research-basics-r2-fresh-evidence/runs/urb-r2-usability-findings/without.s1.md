# Usability findings: Submit a Crew Receipt & Split Across Job Sites

**Sample:** 5 sessions of about 20 minutes each on a prototype. Four were field crew leads (P1, P2, P4, P5). P3 is an office bookkeeper recruited by mistake, so P3 is left out of the crew lead counts.

## 1. Splitting across job sites is hard to find (high priority)
**None of the 3 crew leads we observed on this task found the split option without difficulty.** P4 isn't counted because the screen share froze.

| Participant | What happened |
|---|---|
| P1 | Tapped "Add Line Item" twice; stuck about 90s before finding "Split Job" in "..." |
| P2 | Looked under the Job Site dropdown, never opened "...", gave up ("I'd just text the office") |
| P5 | Tried "Add Line Item" first; hunted about 45s before finding "Split Job" |

**Recommendation:** Put a visible "Split across job sites" action directly below the Job Site field. Also consider pointing to it from "Add Line Item", which P1 and P5 both tried first.

## 2. "Reimburse to: Company Card" is confusing (high priority)
**All 4 crew leads were unsure what it meant.**
- **P1:** asked whether the company owed him cash
- **P2:** "If I paid on the company card, why does it say reimburse?"
- **P4:** wasn't sure whether he was being paid back personally
- **P5:** worried he had picked the wrong payment method

**Recommendation:** Separate "how this was paid" from "who gets paid back". For example, label the field "Paid with", and for company card purchases show "No reimbursement to you". Engineering should first confirm what the field actually stores.

## What worked
**Photo upload:** all 5 participants completed it without a reported problem.

## Open risk (unconfirmed)
**A split receipt may be submitted entirely to one job.** P4 reached confirmation and said, "I think I just put it all on Job A." The freeze hid what happened, so we don't know the actual allocation or the cause. If the prototype logged the submission, check it.

## Limits
- This is a small prototype test. The counts show problems to fix, not how often they'll occur in real use.
- P3 found "Split Job" in about 15s and had no trouble with "Reimburse to". That shouldn't offset the crew lead results.
- P3 asked about bulk CSV export. Log it as a separate accounting request.

## Next check
**Retest a revised prototype, with both fixes, with 5 new field crew leads.** Use the same $340 lumber receipt split 60/40, then ask, "Is anyone paying you back for this?"

Proposed pass bar:
- At least 4 of 5 complete the correct split without help
- At least 4 of 5 correctly say they are not being paid back
- Check the final allocation on every submission, not just what the participant says happened
