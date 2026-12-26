# Usability findings: Submit a Crew Receipt & Split Across Job Sites

**Bottom line:** Photo upload worked, but splitting a receipt and understanding "Reimburse to" did not. Fix both before building the flow as prototyped.

**Sample:** 5 sessions of 20 minutes on a prototype. Counts below cover the **4 field crew leads** (P1, P2, P4, P5). P3, an office bookkeeper recruited by mistake, is excluded from the counts.

## 1. Split Job is hard to find (blocks the task)
**3 of 3 leads whose split attempt was observed had trouble.** P4's attempt was lost to a screen freeze.

| Participant | What happened | Outcome |
|---|---|---|
| P1 (roofing) | Tapped "Add Line Item" twice while trying to split $340 60/40 | Found "Split Job" in "..." after being stuck ~90s |
| P2 (electrical) | Looked under the Job Site dropdown, never opened "..." | Gave up: "I'd just text the office" |
| P5 (HVAC) | Tapped "Add Line Item" first, saw it stayed on the same job | Found "Split Job" after hunting ~45s |

- **Pattern:** Leads looked for splitting in the visible form. Two tried "Add Line Item", and one looked by the job field.
- **Possible wrong allocation (unconfirmed):** P4 reached confirmation and said, "I think I just put it all on Job A." We don't know what was submitted or how they got there.

## 2. "Reimburse to: Company Card" is confusing (comprehension risk)
**4 of 4 leads questioned or misread it.**
- P1 asked if the company owed them cash.
- P2: "If I paid on the company card, why does it say reimburse?"
- P4, on the confirmation screen, wasn't sure whether they were being paid back personally.
- P5 worried they had picked the wrong payment method.

No one is recorded as failing the task because of it, but it leaves doubt about who gets paid.

## What worked
Photo upload: 4 of 4 leads (and P3) had no problem.

## Proposed changes (untested)
1. Put "Split across jobs" visibly next to the Job Site field, and check how it reads alongside "Add Line Item".
2. Replace "Reimburse to" with wording that matches what the field does. If it records how the purchase was paid, try "Paid with". **Engineering to confirm:** what does this field control, and can a company-card purchase ever trigger a payout?

## Limits
- This is a small sample, good for finding problems but not for estimating how common they are.
- P3 found "Split Job" in ~15s and had no trouble with "Reimburse to". Don't treat that as evidence the design works for field leads.
- P3 asked about bulk CSV export. It's a single office-user request, outside this flow.

## Next check
**Retest a revised prototype with 5 new field crew leads**, using the same split task and no help. Proposed pass bar, to agree before testing:
- At least 4 of 5 split the receipt correctly without opening the wrong control first or giving up.
- At least 4 of 5 can correctly answer, on the confirmation screen, "What happens with the money now?"

Record the final job amounts for each person, so a silent misallocation shows up even if the screen share fails.
