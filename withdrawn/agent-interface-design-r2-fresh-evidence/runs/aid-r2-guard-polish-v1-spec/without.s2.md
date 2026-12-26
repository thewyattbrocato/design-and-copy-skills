## V1 Auto-Match Spec: TallyPocket

**Nightly scan (2:00 AM local time)**
- Scan all new bank card transactions from the past 7 days.
- Compare them against unread PDF receipts in the user's connected receipts@ inbox folder.

**Matching**
- A receipt matches a transaction when it has the exact dollar amount and falls within 2 calendar days of the charge date.
- On a match, attach the PDF to the expense and label it "Auto-matched."
- Skip any transaction that has multiple possible receipt matches or is over $500. It stays in "Needs Review."

**Weekly digest (Mondays, 9:00 AM)**
- Send one email showing the number of matched items and listing skipped items.

**User controls (Expenses header)**
- Users can undo an attachment in one click.
- Users can pause Auto-Match at any time.

One wording note: your last sentence can mean that both undo and pause are in the Expenses header, or only pause. I read it as both above; if only pause lives there, move the location onto that bullet.

## Ambiguities to resolve before build

The suggested answers are my proposals and are not in the spec above.

**Likely to cause wrong behavior**

1. **One receipt, several transactions.** Two $12.50 charges and one $12.50 receipt give each transaction only one candidate, so the skip rule doesn't catch it. *Suggest: skip all of them.*
2. **Re-matching after undo.** If the receipt is still unread and in range, the next run could reattach it. *Suggest: never auto-match that pair again.*
3. **Which receipt date?** It could be the purchase date printed on the PDF or the date the email arrived. Also confirm that "within 2 days" means before or after the charge. *Suggest: printed date, ±2 days.*
4. **Which transaction date?** Authorization and posting dates can differ, which affects both the 7-day scan and the 2-day window. *Suggest: authorization date for both, and define "new" as not yet matched, so skipped items are re-evaluated while in range.*
5. **"Unread."** Anyone opening the email would remove its receipt from matching. It's also unstated whether TallyPocket marks it read. *Confirm this is intended, and specify the read state after attach and undo.*
6. **"Exact dollar amount."** Specify whether cents must match (*suggest: yes*), which figure to use on receipts with tips or several totals (*suggest: final amount paid*), and how to treat foreign currency (*suggest: skip*).

**Edge behavior to define**

7. **Local time.** Is it the user's or the company's time zone? On US daylight saving changes, 2:00 AM is skipped in spring, and the 1:00 hour repeats in fall. *Suggest: run once per date, at the first valid time at or after 2:00.*
8. **"Skipped items" in the digest.** Does this include transactions with no matching receipt, or only the multiple-match and over-$500 cases? What period does it cover, and is an email sent when there's nothing to report?
9. **Pause.** Does it also stop the digest? After resuming, transactions older than 7 days would never be scanned. *Confirm that's acceptable.*

Items 1 and 2 are the ones I'd settle first, since both can attach a receipt where it shouldn't be.
