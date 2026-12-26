## Tightened spec

**V1 Auto-Match: TallyPocket**

**Nightly run (2:00 AM local time)**
TallyPocket scans new bank card transactions from the past 7 days and compares them with unread PDF receipts in the user's connected receipts@ inbox folder.

**Matching**
A receipt matches a transaction when the dollar amount is exactly the same and the receipt falls within 2 calendar days of the charge date. On a match, TallyPocket automatically attaches the PDF to the expense and labels it "Auto-matched."

**Exclusions**
A transaction is skipped and stays in "Needs Review" if it has multiple possible receipt matches or is over $500.

**Weekly digest (Mondays, 9:00 AM)**
TallyPocket sends one email showing the number of matched items and listing skipped items.

**User controls**
Users can undo an attachment in one click and can pause Auto-Match at any time from the Expenses header.

## Ambiguities to resolve

The suggested answers are my proposals and are **not** in the spec above.

### Likely to cause wrong behavior

| # | Question | Suggested answer |
|---|---|---|
| 1 | **One receipt, several transactions:** what if a receipt matches two identical charges? The skip rule only covers several receipts for one transaction. | Skip both. |
| 2 | **After undo:** can the next run reattach the same receipt? | Never reattach that pair, and return the expense to "Needs Review." |
| 3 | **Receipt date:** is it the date printed on the PDF or the email's arrival date? Does "within 2 days" apply both before and after the charge? | Printed date, ±2 days. |
| 4 | **"New" transactions:** are unmatched or skipped ones retried on later nights? A receipt may arrive after the first run. | Retry while the charge is within the 7-day window. |
| 5 | **"Unread":** if someone opens a receipt email, is it excluded for good? Can an attached receipt that is still unread be used again? | Keep the unread rule, and never use an attached receipt twice. |

### Needed to build it

6. **Amount:** which figure on the PDF counts (total with tip and tax, or something else), and how are foreign currencies and refunds handled? *Suggest: final total, to the cent, same currency, charges only.*
7. **No match:** does a transaction with no matching receipt go to "Needs Review," and does the digest count it as skipped? *Suggest: yes to both.*
8. **Existing receipts:** are expenses with a manually attached receipt excluded? *Suggest: yes.*
9. **Digest contents:** does it cover the past week only or all open skipped items? Is it sent when there is nothing to report or Auto-Match is paused?
10. **Time zone:** whose "local time" is it (user or company), does it also apply to Monday 9:00 AM, and what happens to 2:00 AM on daylight saving changes? *Suggest: the user's time zone for both, running exactly once per date.*
11. **Pause and resume:** how does a user resume, and are charges that aged past 7 days during the pause left alone? *Suggest: the same header control resumes, with no backfill.*

If you can settle only a few before handoff, take 1–5. I can fold your answers into the spec text.
