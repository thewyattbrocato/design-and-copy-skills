**Billing changes on mid-cycle plan switches are the clearest problem.** It has the most messages and it involves members' money.

| Theme | Messages | What they report |
|---|---|---|
| **Mid-cycle plan changes bill wrong** | 3 (#1, #3, #7) | Full price charged with no proration, or no credit for unused days. #1 needed a $65 manual refund, and #3 says it's the second time this month. |
| **Failed renewals are silent** | 2 (#5, #8) | The studio wasn't warned, and door access was cut. #8 says the member wasn't emailed first either. #5 involved three members. |
| **No sales tax export** | 2 (#2, #6) | They need a quarterly CSV (#2) or a monthly summary for QuickBooks (#6), and are stuck with individual PDFs. |
| **One-time fees** | 1 (#9) | Kiln firing charges are being faked with dummy plans. |
| **Dark mode** | 1 (#4) | Comfort request for late-night bookkeeping. |

For the roadmap, I'd take them in the order listed, with dark mode last.

**What these notes don't tell us**
- **Cause:** whether the three billing reports share one bug, or whether some are intended settings or confusing invoice display.
- **Scale:** how many plan changes or failed renewals happen in total, and how many go wrong without anyone writing in.
- **Weight:** how large these studios are, what they pay you, and whether any are at risk of leaving.
- **Status:** when each message arrived, whether anyone replied, and whether members have been refunded.
- **Access rules:** whether cutoff on the first failed charge is deliberate, or a studio setting.
- **Representativeness:** whether these nine are all of last month's messages or a selection.

**What to check next**
1. **#2's deadline.** They need the CSV "Friday", and today is Friday, December 25. If it hasn't been handled, send them a manual export.
2. **Other overcharges.** Pull every mid-cycle plan change from the last 60–90 days and compare the charges in Stripe with what proration should have produced. Refund or credit anyone affected.
3. **The plan-change code.** Check whether it updates the existing subscription or creates a new one, and how it sets `proration_behavior` and `billing_cycle_anchor`. These are my hypotheses, since I haven't seen your code. Test both upgrades and downgrades.
4. **The failed-payment path.** Check whether `invoice.payment_failed` webhooks are arriving, what notifications they trigger, and what exactly revokes door access.
5. **Older tickets.** Search for "prorate", "charged twice", "declined", "door" and "export" to see whether this month is typical.

**A line for Friday's meeting:** "Three of nine messages report wrong charges or missing credits on plan changes. We should confirm the cause and who was affected before committing to new features."
