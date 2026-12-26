**Proration on mid-cycle tier changes is the strongest theme: 3 of 9 messages, with money and member trust at stake.** Each message is from a different studio.

| Priority | Theme | Studios | What was reported | Impact |
|---|---|---|---|---|
| 1 | Mid-cycle tier changes bill wrongly or unexpectedly | **3 of 9** (#1, 3, 7) | Full new price charged on upgrade (#1, #3); unused days not credited (#7) | $65 manual refund, a repeat within a month (#3), a member suspecting double billing |
| 2 | Failed renewals cut door access without warning | **2 of 9** (#5, 8) | Studios got no warning; #8 says the member wasn't emailed either | Members find out at the door. #5 had three failed cards |
| 3 | No sales tax export for accounting | **2 of 9** (#2, 6) | Need a quarterly CSV (#2) or monthly QuickBooks summary (#6) instead of PDFs | Manual work, accountant deadline |
| Lead | One-time fees without a membership | 1 of 9 (#9) | Kiln firing fees handled with dummy plans | Workaround may distort plan or revenue data |
| Lead | Dark mode | 1 of 9 (#4) | Eye strain doing books at night | Comfort |

The order reflects my judgment of severity as well as the counts. With numbers this small, 3 versus 2 is not a meaningful gap.

## What these notes don't tell us
- **How widespread each problem is.** We only see studios that wrote in, and I don't know your total studio count or whether these 9 are all of last month's messages.
- **Whether proration is a bug, a setting or an unclear policy.** #7 doesn't say whether it was an upgrade or downgrade. For hour-based tiers, "unused" could mean days or hours.
- **Why there were no alerts.** They may not exist, be switched off, or have failed to deliver.
- **Whether immediate door cutoff is intended.**
- **What tax detail accountants need**, such as jurisdiction, taxable versus exempt sales, or refunds.

## What to check next
**Jan 1 is a week away**, bringing monthly renewals and the close of Q4, so I'd do these before the roadmap meeting:

1. **Proration:** pull recent mid-cycle tier changes from Stripe and count wrong charges and manual refunds. Reproduce an upgrade and a downgrade in test mode. Check the proration and billing-anchor settings, and whether a tier change creates a second subscription (my hypotheses, not findings).
2. **Failed renewals:** check that Stripe's failed-payment events reach KilnBook and whether any email goes out. Count recent failures that led to lockouts.
3. **Open cases:** confirm #3 and #7 have been refunded or answered. Get #2 their tax data if still outstanding, since their "Friday" may be today or already past.
4. **Follow-up calls:** talk to the studios behind the top three themes. Ask "Walk me through the last time this happened" and "What did you do next?"

**For the meeting:** I'd propose treating proration as an immediate investigation, adding a failed-renewal check before Jan 1, and scoping tax export next. Hold one-time fees until you know how many studios use dummy plans, which you can check in your plan data.
