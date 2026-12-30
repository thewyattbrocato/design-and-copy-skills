## Bottom line

**6 of the 8 cancellations trace to three recurring problems: payroll export gating (3), staff login (2) and weak wifi (1, plus three tickets).** The other 2 look like one-off exits. The sample is small, so treat this as a direction, not a rate.

| Driver | Cancels | Tickets | Records |
|---|---|---|---|
| Payroll export is Plus-only, found out late | 3 | 1 | 2, 6, 10, 14 |
| Staff can't get logged in | 2 | 1 | 8, 13, 3 |
| Wifi dead zones lose punches or block clock-ins | 1 | 3 | 1, 5, 9, 12 |
| One-off exits (retirement, preference for Excel) | 2 | 0 | 4, 11 |
| Accidental cancellation | 0 | 1 | 7 |

**Check #7 first** if you haven't: confirm the account is active and the April schedule is intact.

## For marketing: expectation gaps to fix

**1. Payroll export (fix this first)**
- "Pricing page just said **'Payroll-ready timecards'** under the $49 box"
- "thinking we could **export straight to Gusto like the homepage implied**"
- "**Your sales page didn't say I needed Plus** for that."
- "**Feels like bait and switch.**"

Changes:
- Remove "Payroll-ready timecards" from Standard, or qualify it right there: *"Gusto and ADP export require Plus ($89/mo)."*
- Show an export row in the plan comparison, and check the homepage for the same implication.
- At signup, ask "Which payroll provider do you use?" and state the required plan **before** staff are entered. One customer found out "after entering 14 staff".
- Replace the unexplained grayed-out button with "Export is included in Plus" and an upgrade link.

**2. Offline behavior**
- "**Does ShiftPeg work offline at all? Couldn't find anything about this on your site.**"

Publish a plain answer once engineering confirms what happens to a punch when the signal drops.

**3. Staff login**

Say at signup what each employee needs to clock in (email, smartphone, verification), if that's how it works today.

## Copy vs. product

**Copy can fix:** the surprise about export, and the missing information on offline use and login requirements.

**Copy can't fix:**
- **Wifi:** queue punches on the device with the original timestamp and sync later, without logging people out.
- **Login:** consider a PIN or shared kiosk mode, a longer reset link life than 10 minutes, and a fix for the Monday verification loop. PINs make buddy punching easier, so design for that.
- **Cancel flow:** separate it clearly from "update card", add a confirmation step and keep data recoverable.

**Pricing decision:** whether basic export belongs in Standard. Clearer copy should reduce angry cancellations, but it won't win over someone who says "Not paying $89/mo just for a CSV." Some will simply not sign up.

## What this log can't tell us

- **Scale:** total customers, total cancellations, and whether these 14 are all of them or a selection.
- **Accounts:** whether the tickets come from separate customers, whether any later cancelled, and whether they were resolved.
- **Value:** plan, tenure, staff count and revenue for each.
- **Page wording:** what the pages actually said when these customers signed up. The quotes are their recollections.
- **Cause of dropouts:** whether it's all wifi, or also session timeouts or particular devices (#5's logouts especially).
- **Upside:** how many Standard customers hit the export wall and upgraded instead of leaving.
- **Dates:** "last quarter" from today would be July–September, but the mentions of closing "at the end of March" and an "April schedule" suggest Q1. Confirm the period before presenting this as current.

The quickest next step is to match these 14 to account records, which would answer most of the account and value questions.
