## Tightened spec

**V1 Auto-Match: TallyPocket**

**Nightly run (2:00 AM local time)**
- Scan new bank card transactions from the past 7 days.
- Compare them against unread PDF receipts in the user's connected receipts@ inbox folder.

**Matching**
- A receipt matches a transaction when it has the exact dollar amount and falls within 2 calendar days of the charge date.
- On a match, automatically attach the PDF to the expense and label it "Auto-matched."
- Skip any transaction that has multiple possible receipt matches or is over $500. It stays in "Needs Review."

**Weekly digest (Mondays, 9:00 AM)**
- Send one email showing how many items matched and listing skipped items.

**User controls**
- Undo an attachment in one click.
- Pause Auto-Match at any time from the Expenses header.

## Ambiguities to resolve before build

The suggestions are proposals only and aren't in the spec above.

**Likely to cause wrong behavior**

1. **Undo followed by the next run:** With a 7-day lookback, an undone match could be reattached that night. *Suggest: never auto-attach an undone receipt–transaction pair again.*
2. **One receipt, several transactions:** Two $12.50 charges could both match one receipt. The skip rule only covers several receipts for one transaction. *Suggest: skip all of the competing transactions.*
3. **Receipt date:** "Falls within 2 calendar days" could mean the date printed on the PDF or the date the email arrived. Also confirm it means 2 days either side, and whether "charge date" is the authorization or posting date. *Suggest: printed date, either side, authorization date.*
4. **"Unread":** If someone opens a receipt email before 2:00 AM, it is never matched. Is that intended, and does matching mark the email as read? If "unread" really means "not yet attached," the wording should say so.
5. **"New" transactions:** Does this mean not yet scanned, or not yet matched? If each transaction is scanned only once, a receipt arriving the next day is missed. *Suggest: every unmatched transaction from the past 7 days.*

**Needs a definition**

6. **Amount:** Which figure on the PDF counts (for example, total with tip or subtotal)? How are foreign currencies handled?
7. **Local time:** Is it the user's or the company's time zone? Where daylight saving applies, 2:00 AM may be skipped or occur twice. *Suggest: run exactly once per calendar date.*
8. **No-match transactions:** Do they stay in "Needs Review," and do they count as "skipped" in the digest?
9. **Digest contents:** What period does it cover, do undone matches count, and is it sent when there's nothing to report or Auto-Match is paused?
10. **Pause and resume:** After a long pause, transactions older than 7 days will never be auto-matched. Confirm that's acceptable.

Items 1–5 are the ones I'd settle before anyone starts on the matching logic.
