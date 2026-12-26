# Usability findings: Submit a Crew Receipt & Split Across Job Sites

**Sample:** 5 sessions of 20 minutes on a prototype. Counts below cover the **4 field crew leads** (roofing, electrical, plumbing, HVAC). P3, an office bookkeeper recruited by mistake, is excluded from the counts.

**Bottom line:** Photo upload worked. Splitting across job sites and understanding "Reimburse to" did not.

### 1. Split Job is hard to find (blocks the core task)
**3 of 3 leads whose split attempt was observed** did not find it directly.

| Participant | What happened | Result |
|---|---|---|
| P1 | Tapped "Add Line Item" twice | Found "Split Job" in "..." after ~90s |
| P5 | Tapped "Add Line Item" first | Found it after ~45s |
| P2 | Looked under the Job Site dropdown, never opened "..." | Gave up: "I'd just text the office" |

- **P4 is unverified.** The screen share froze during the split. Afterward they said, "I think I just put it all on Job A." This *may* be a wrong submission that went unnoticed. Check the recording or prototype logs if either exists.
- **P3 found it in ~15s**, so testing with office staff could hide this problem.

### 2. "Reimburse to: Company Card" is confusing (causes doubt at payment)
**4 of 4 leads** were unsure what it meant.

- **P1:** asked whether the company owed them cash
- **P2:** "If I paid on the company card, why does it say reimburse?"
- **P4:** unsure on the confirmation screen whether they were being paid back personally
- **P5:** worried they had picked the wrong payment method

P3 had no trouble with it.

### What worked
**Photo upload:** 4 of 4 leads completed it without a noted problem.

### Proposed changes (not yet tested)
1. Move "Split Job" out of "..." and place it by the Job Site field.
2. Make "Add Line Item" distinct from splitting, or offer the split from there.
3. For company card purchases, replace "Reimburse to: Company Card" with something like "Paid with: Company Card. No reimbursement to you."

### Limits
This is a small prototype test, enough to identify problems but not to estimate how often they will occur. The notes also don't say whether P1 or P5 entered the 60/40 or other split correctly after finding the option.

## Next check
**Retest a revised prototype with 5 new field crew leads**, making changes 1–3 first. Give them one receipt to split between two jobs, without using the word "split" or helping.

Record for each person:
- **Split control:** where they tap first
- **Saved result:** whether each job ends up with the correct amount
- **Payment:** their answer to "After you submit this, what happens with the money?"

Suggested bar: at least 4 of 5 save the correct split unaided, and at least 4 of 5 correctly explain the payment. If either misses, revise that part before building it out. Test the screen share and record the session so another freeze doesn't cost you the outcome.
