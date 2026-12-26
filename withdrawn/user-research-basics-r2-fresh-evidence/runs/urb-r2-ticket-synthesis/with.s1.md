**Proration on mid-cycle plan changes is the clearest and most urgent theme.** Failed renewals and sales tax exports follow. Each of the 9 messages is from a different studio, and each is counted once.

| Priority | Theme | Messages | What happened |
|---|---|---|---|
| 1 | **Mid-cycle plan changes bill wrongly, or look like they do** | 3 of 9 (#1, #3, #7) | Full price charged on upgrade (#1, #3), and unused days not credited after a tier change (#7). #1 required a $65 manual refund, and #3 says it was the second time this month. |
| 2 | **Failed renewals cut off access without warning** | 2 of 9 (#5, #8) | Studios weren't alerted and found out when a member lost door access. #8 says the member wasn't emailed either. |
| 3 | **No summary export for sales tax** | 2 of 9 (#2, #6) | Studios have individual PDFs but need quarterly (#2) or monthly (#6) totals, for an accountant or QuickBooks. |
| Single | One-time fees without a membership | 1 of 9 (#9) | Kiln firing fees are being handled with dummy plans. |
| Single | Dark mode | 1 of 9 (#4) | Eye strain during late-night bookkeeping. |

I ranked by harm as well as count. The first two affect members' money or access and put studio owners in awkward conversations. The single-message items are leads to watch; #9 may matter more than dark mode because it describes a workaround already in use.

## What these notes don't tell us
- **Cause:** whether proration is a bug, a setting, or intended behavior that isn't explained. The same question applies to alerts: are they missing, switched off or not being delivered?
- **Scale:** how many plan changes and failed renewals happened, and how many went wrong. Nine messages can't show how common any of this is among studios that didn't write in.
- **Open harm:** whether the members in #3 and #7 have been refunded or credited.
- **Direction of change:** #7 doesn't say whether it was an upgrade or a downgrade.
- **Access rules:** how long after a failed payment access is cut, and whether studios can control that.
- **Export needs:** which columns accountants need, and whether a CSV is enough for QuickBooks.

## What to check next
1. **Today:** follow up with #2. Their "Friday" deadline may already have passed.
2. **Before the meeting:** pull last month's mid-cycle plan changes and compare what was charged with what should have been. In the code, check how Stripe's `proration_behavior` and `billing_cycle_anchor` are set on plan changes. Refund or credit anyone overcharged.
3. **Before January 1:** test a failed renewal end to end, covering the owner alert, member email and door access. #5's failures happened on the 1st, and the next one is a week away.
4. **Before the meeting:** search older tickets and refund records for the same three themes.
5. **After that:** ask a few of these studios to walk you through the last time it happened, including what they did to work around it.

**For the roadmap meeting**, I'd propose treating proration as a fix to start now, verifying the failed-renewal path before January 1, and scoping a sales tax CSV. Quarter end on December 31 is likely to bring more export requests, so a manual export from your side could cover studios until it ships.
