# Usability findings: Submit a Crew Receipt & Split Across Job Sites

**Sample:** 5 sessions of 20 minutes on a prototype. Counts below cover the **4 field crew leads** (P1, P2, P4, P5). P3, an office bookkeeper recruited by mistake, is noted separately.

**Bottom line:** Photo upload worked, but finding the split control and understanding "Reimburse to: Company Card" did not.

| # | Finding | Evidence | Severity | Proposed change (untested) |
|---|---|---|---|---|
| 1 | **"Split Job" is hard to find inside "..."** | 3 of 3 crew leads whose split attempt was observed didn't go to it directly. P1 found it after ~90s and P5 after ~45s. P2 never opened "..." and gave up ("I'd just text the office"). | **Blocks** | Put a visible split action directly under the Job Site field |
| 2 | **"Add Line Item" gets mistaken for splitting** | P1 tapped it twice; P5 tapped it and noticed the line stayed on the same job. | **Slows** | Make job assignment clear on each line, or point from there to the split action |
| 3 | **"Reimburse to: Company Card" confuses crew leads about who gets paid, or how they paid** | 4 of 4. P1 asked if the company owed him cash; P2 asked why it says "reimburse" for a company card purchase; P4 was unsure whether he'd be paid back personally; P5 worried he'd picked the wrong payment method. | **Slows**; possible wrong submissions | Separate "Paid with" from "Who gets reimbursed", and show no reimbursement for company card purchases |

**What worked:** photo upload, for 4 of 4 crew leads (and P3).

**Open risk, not yet a finding:** P4 may have submitted the whole receipt to Job A ("I think I just put it all on Job A"). The screen share froze for 2 minutes, so we don't know what he did or why. If accurate, a wrong allocation can get through to confirmation.

**Outside the crew lead counts:** P3 found "..." → "Split Job" in ~15s, had no trouble with "Reimburse to", and asked about bulk CSV export. Don't use P3's success as evidence that crew leads can find the control. Log CSV export as a separate office-user lead.

**Limits:** This is a small prototype test, so it shows problems to fix, not how often they'll happen. The notes also don't say whether P1 or P5 completed the 60/40 split correctly.

**For engineering to confirm:** What does "Reimburse to" actually store: payment method, payee, or both? The fix for finding 3 depends on the answer.

## Next check

Change the split placement and payment wording in the prototype, then **retest with 3–5 new field crew leads**.

- **Task:** "You bought $340 of lumber on the company card. 60% was for Job A and 40% for Job B. Turn in the receipt." This avoids saying "split".
- **After submitting, ask:** "What went to each job?" and "Who, if anyone, gets money back?"
- **Record:** whether they find the split without help, whether the submitted amounts are $204 and $136, and whether both answers are right.
- **Before building:** any wrong allocation they don't notice, or repeated confusion about who gets paid, means another design pass.

Someone on your team will need to recruit and run these, ideally a facilitator who didn't design the screens.
