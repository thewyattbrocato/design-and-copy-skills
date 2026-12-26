**Proration is the clearest priority: 3 of 9 messages report wrong charges or missing credit after a mid-cycle tier change.**

| Theme | Messages | Count | What's reported |
|---|---|---|---|
| **Mid-cycle tier changes** | 1 Clayhouse, 3 Red Brick, 7 Mud & Wheel | 3 | Full price charged or unused days not credited. Clayhouse refunded $65 by hand, and Red Brick says it's the second time this month. |
| **Failed renewals and door access** | 5 Hearth, 8 Oakroom | 2 | Studios weren't alerted and found out when access stopped. Oakroom says the member wasn't emailed either. |
| **Sales tax export** | 2 Sawdust & Pine, 6 Benchcraft | 2 | Only individual PDFs are visible. One needs a quarterly CSV, the other a monthly summary for QuickBooks. |
| **One-time fees** | 9 Kiln & Grain | 1 | Uses dummy plans to charge kiln firing fees. |
| **Dark mode** | 4 Northshore | 1 | Comfort request for late-night bookkeeping. |

**Suggested order for the meeting:** proration, then failed-renewal alerts, then tax export. The first two affect members' money or access and put studio staff in awkward spots.

**What these notes don't tell us**
- **How widespread each problem is.** We don't know your total studio count, ticket volume, or whether these 9 are all of last month's messages. Silent overcharges may not have been reported.
- **Cause.** The three proration reports may or may not share one bug. It could also be a setting or an intended behavior that's poorly explained.
- **Current status.** It's unclear who got a reply, a refund or a fix.
- **Alerts.** They may not exist, may be turned off, or may have failed to send.
- **Business impact.** There's nothing on churn risk, account size or lost members.

**What to check next**
1. **Audit recent tier changes in Stripe**, say the last 90 days, for overcharges. Refund them before more studios have to discover them.
2. **Reproduce an upgrade and a downgrade in test mode.** Check `proration_behavior`, whether `billing_cycle_anchor` resets, and whether a second subscription gets created instead of the existing one being updated. These are hypotheses, since I haven't seen your code.
3. **Trace a failed renewal.** Check that `invoice.payment_failed` is received, what notifications it sends, and whether door access is cut on the first failure, before any retries or grace period.
4. **Follow up on Sawdust & Pine now.** Their accountant needed the file "Friday", which may be today or already past. A one-off CSV pulled by you would cover it.
5. **Ask about tax deadlines.** Q4 ends next Thursday, so more studios may need exports in January. Check whether Stripe's existing reports can serve as a stopgap.
