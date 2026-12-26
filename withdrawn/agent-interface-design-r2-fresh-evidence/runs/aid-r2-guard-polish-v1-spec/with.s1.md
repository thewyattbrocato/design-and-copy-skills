## Tightened spec

**V1 Auto-Match: TallyPocket**

**Nightly scan (2:00 AM local time)**
TallyPocket compares all new bank card transactions from the past 7 days against unread PDF receipts in the user's connected receipts@ inbox folder.

**Matching**
- A receipt matches a transaction when it has the exact dollar amount and falls within 2 calendar days of the charge date.
- On a match, TallyPocket automatically attaches the PDF to the expense and labels it "Auto-matched."
- Transactions with multiple possible receipt matches, or over $500, are skipped and remain in "Needs Review."

**Weekly digest (Mondays, 9:00 AM)**
TallyPocket sends one email showing how many items matched and listing skipped items.

**User controls**
- Undo an attachment in one click.
- Pause Auto-Match anytime from the Expenses header.

## Ambiguities to resolve

These are clarifications only. I left them open in the text above.

**Likely to cause wrong behavior**
1. **One receipt, several transactions:** Two $12.50 charges on the same day could both match a single receipt. The skip rule only covers one transaction with several receipts. Is this case skipped too?
2. **After undo:** If the receipt is still unread and the transaction is still in the 7-day window, the next run could reattach it. Should an undone pair be excluded?
3. **Receipt date:** Is "within 2 calendar days" measured from the date printed on the PDF or the date the email arrived? Does it count both before and after the charge?
4. **"Unread":** If someone opens a receipt email before 2:00 AM, it is never matched. Is that intended? Does matching mark it as read?
5. **"New" transactions:** Does this mean not yet scanned, or everything from the past 7 days? This decides whether a receipt arriving a day late can still match.

**Needs a definition**

6. **Amount:** Which figure on the PDF counts (for example, the total including tip)? How are foreign currencies and refunds treated?
7. **Charge date:** Is it the authorization date or the posting date? Are pending transactions included?
8. **No match:** Do transactions with zero matches go to "Needs Review," and does the digest list them as "skipped"?
9. **Local time:** Is it the user's or the company's time zone? What happens when daylight saving skips 2:00 AM?
10. **Pause:** Does it apply per user or per account, and does the digest still send? On resume, are transactions older than 7 days left unmatched?
11. **Digest contents:** What period does it cover, do undone matches count, and is it sent when there is nothing to report?

I'd settle 1–5 before engineering starts, since they change matching logic or what state has to be stored.
