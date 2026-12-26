**The biggest issue is mid-cycle plan changes billing incorrectly.** It has the most reports and directly affects members' money.

## Themes

| Theme | Messages | Count | What's being reported |
|---|---|---|---|
| Mid-cycle tier changes aren't prorated | 1, 3, 7 | 3 | Full price charged immediately or unused days not credited. One manual $65 refund, one upset member. |
| Failed renewals are silent | 5, 8 | 2 | No alert to the studio, and door access cut off. #8 also wanted the member emailed first. |
| No sales tax export | 2, 6 | 2 | Studios want a CSV or summary (quarterly, monthly/QuickBooks) instead of individual PDFs. |
| One-time fees | 9 | 1 | Kiln firing fees are being faked with dummy plans. |
| Dark mode | 4 | 1 | Comfort request. |

Each message is from a different studio. Red Brick says "second time this month," so there are at least four proration incidents across the three messages.

**Suggested roadmap order:** proration, then failed-renewal alerts, then tax export. Treat proration as a bug to investigate now rather than a feature to schedule. Tax export may be urgent too, since Q4 ends December 31.

## What these notes don't tell us

- **How widespread this is.** We don't know your total studio count, and studios that didn't write in could be affected.
- **Cause of the proration problem.** It could be a bug, a Stripe setting, intended behavior that's poorly explained, or more than one of these.
- **Whether members were actually overcharged in every case.** #7 says the member *thinks* it was a double bill.
- **Alert behavior.** Alerts may not exist, may be switched off, or may have failed to send.
- **Door lockout rules.** We don't know if there is meant to be a grace period, or who controls it.
- **Business impact.** There's nothing on churn risk, revenue, or studio size.
- **Demand for one-time fees and dark mode.** One message each is too little to judge.

## What to check next

1. **Stripe invoices for the Clayhouse, Red Brick and Mud & Wheel changes.** Compare what was charged with what prorating would have charged, and check how your tier-change code sets proration and the billing date.
2. **All other mid-cycle tier changes in the last 60 days.** If others were overcharged, refund them before they have to ask.
3. **Failed-payment logs for Hearth Clay and Oakroom.** Did KilnBook receive the event, try to send anything, and when did it revoke access?
4. **Sawdust & Pine's reply.** Their "Friday" deadline may already have passed, so confirm they got their data. A manual export for them and Benchcraft would cover the immediate need.
5. **Dummy plans in your database.** This would show how many studios besides Kiln & Grain are working around missing one-time fees.

If you can share the billing code or an export of the Stripe events, I can help with checks 1–3.
