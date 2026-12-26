**Billing on tier changes is the biggest theme and the one I'd check first.** Each of the 9 messages comes from a different studio and fits one theme.

| Theme | Messages | What happened | Why it matters |
|---|---|---|---|
| **Mid-cycle tier changes bill wrong or unexpectedly** | 3 of 9 (#1, 3, 7) | Full price charged on upgrade (#1, 3); unused days not credited (#7) | Money and member trust. #1 needed a $65 manual refund, and #3 says it's the second time this month. |
| **Failed renewals cut off access without warning** | 2 of 9 (#5, 8) | Studios weren't alerted; #8 says the member wasn't emailed either | Members find out at the door. #5 involved three members. |
| **No summary export for sales tax** | 2 of 9 (#2, 6) | #2 wants a quarterly CSV, #6 a monthly summary for QuickBooks | Manual work; #6 mentions 90 PDFs. |
| **One-time fees** (single lead) | 1 of 9 (#9) | Uses dummy plans to charge kiln firing fees | There's a workaround, but it may muddy plan and revenue data (my inference). |
| **Dark mode** (single lead) | 1 of 9 (#4) | Eye strain doing books at night | Comfort request; no task reported as blocked. |

**Do now**
- **Sawdust & Pine (#2):** they needed the CSV by "Friday", and today is Friday. If that meant today and nobody has replied, pull the data for them by hand.
- **Before January 1:** if many studios renew on the 1st, check the billing and failed-payment paths before then.

**What these notes don't tell us**
- Whether the tier-change behavior is a bug, a setting, or intended but poorly explained.
- Whether #7 was actually double-charged. The member *thinks* so, and the message doesn't say whether it was an upgrade or downgrade.
- How common any of this is. I don't know your number of studios or tier changes, and studios that didn't write in aren't counted.
- Whether these 9 are all of last month's support messages or a selection.
- Whether failed-payment alerts don't exist, are switched off, or didn't arrive.

**What to check next, in order**
1. **Trace the charges for #1, #3 and #7 in Stripe.** Compare what was charged with what should have been. If you use Stripe subscriptions, look at `proration_behavior` and `billing_cycle_anchor` on the update call. A reset anchor without proration is my first guess for #3.
2. **Find everyone else affected.** Pull all mid-cycle tier changes from the last 60 days and count the wrong charges. This also shows who may be owed a refund.
3. **Follow one failed renewal from start to finish** in test mode: what the studio gets, what the member gets, and when door access stops.
4. **Ask #2 and #6 which columns their accountant or QuickBooks import needs.** One export may serve both.
5. **Ask #9 about the last few firing fees they charged:** who paid, when, and how they recorded it.

**Suggested roadmap position:** treat tier-change billing as an immediate investigation rather than a feature to prioritize. Put failed-renewal warnings next and tax export third. Hold one-time fees and dark mode until you have more evidence.
