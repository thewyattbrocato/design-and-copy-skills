## What's driving cancellations

Of the 14 items, 8 are cancellations and 6 are tickets. Six of the 8 cancellations trace to three recurring problems, and the other 2 are one-offs.

| Driver | Cancels | Tickets | Items |
|---|---|---|---|
| Payroll export requires Plus, discovered late | 3 | 1 | 2, 6, 10; 14 |
| Staff can't log in | 2 | 1 | 8, 13; 3 |
| Punches fail in weak wifi | 1 | 3 | 1; 5, 9, 12 |
| One-offs: retirement, preference for Excel | 2 | 0 | 4, 11 |
| Accidental cancel | 0 | 1 | 7 |

- **Payroll gating** is the largest cancellation driver here and the most clearly tied to your copy.
- **Wifi** produced only one cancellation but the most tickets besides payroll. I'd treat it as churn risk, since it breaks the core job of recording a punch.
- **#7 needs action now** if it's still open: confirm the subscription is active and the April schedule is intact.

## For marketing: expectation gaps to fix

**1. Payroll export (fix first)**
- "Pricing page just said **'Payroll-ready timecards'** under the $49 box"
- "thinking we could **export straight to Gusto like the homepage implied**"
- "**Didn't realize ADP export wasn't in the base plan until our first payroll run**"
- "**Your sales page didn't say I needed Plus for that**"
- "**Feels like bait and switch**"

Suggested changes, assuming Standard has no payroll or CSV export:
- **$49 box:** replace "Payroll-ready timecards" with "Timecards and hours tracking. Payroll export not included."
- **$89 box:** "Export hours to Gusto and ADP."
- **Signup:** ask "How do you run payroll?" *before* staff are entered, and show the required plan.
- **Grayed-out button:** label it "Payroll export is on Plus ($89/mo)."

**2. Connectivity**
"**Does ShiftPeg work offline at all? Couldn't find anything about this on your site.**" Once engineering confirms the behavior, say it plainly, for example: "Clocking in requires a live connection. Check signal in kennel runs, tub rooms and isolation areas."

**3. Staff login**
"**Is there just a 4-digit PIN?**" Describe on the signup page exactly how hourly staff sign in, including any email requirement.

## Copy vs. product

| Issue | What copy can do | What needs product or pricing work |
|---|---|---|
| Payroll export | Remove the surprise | Whether Standard should include CSV export is a packaging decision. "**Not paying $89/mo just for a CSV**" may hold even with clear copy. |
| Wifi | Set expectations | Offline punch capture with later sync, and no logouts on signal loss |
| Login | Set expectations | PIN or shared kiosk login, longer-lived reset links, fix the verification loop |
| Accidental cancel | Clearer button labels | Confirmation step and a data retention window |

## What this log can't tell us

- **Rates:** there's no count of total customers or cancellations, or whether these 14 are all of last quarter's or a selection.
- **Value at stake:** plan (mostly), tenure, location size and revenue per account are missing.
- **Overlap:** some items may come from the same account.
- **Ticket outcomes:** we don't know whether 3, 5, 7, 9, 12 or 14 were resolved or later cancelled.
- **What the site actually said:** the quotes are customers' recollections. Check the live and past versions of the homepage and pricing page.
- **Root cause:** "loses signal" could be wifi alone or also how the app handles reconnecting. The 10-minute reset expiry also needs verifying.
- **What would have saved them:** nothing shows whether clearer copy, a PIN or offline mode would have kept any of these accounts. It could also mean fewer Standard signups up front.

The quickest next step is to pull plan, tenure and current status for these accounts, and to ask the three payroll cancellations whether they'd return if CSV export were on Standard.
