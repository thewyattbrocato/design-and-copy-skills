## V1 Auto-Match Spec: TallyPocket

**Nightly run (2:00 AM local time)**
- Scan all new bank card transactions from the past 7 days.
- Compare them against unread PDF receipts in the user's connected receipts@ inbox folder.

**Matching**
- A receipt matches when it has the transaction's exact dollar amount and falls within 2 calendar days of the charge date.
- On a match, attach the PDF to the expense and label it "Auto-matched."
- Skip any transaction that is over $500 or has multiple possible receipt matches. It stays in "Needs Review."

**Weekly digest (Mondays, 9:00 AM)**
- Send one email showing the number of matched items and listing skipped items.

**User controls**
- Undo an attachment in one click.
- Pause Auto-Match at any time from the Expenses header.

---

## Ambiguities to resolve

None of these requires a new feature or mode. The suggested answers are my proposals and are not part of the spec above.

**Likely to cause wrong behavior**

| # | Question | Suggested answer |
|---|---|---|
| 1 | After an undo, can the next nightly run re-attach the same PDF? | No, never re-attach that pair. |
| 2 | Can one receipt match several transactions (e.g. two identical $12.00 charges)? The skip rule only covers several receipts for one transaction. | Skip all of them. |
| 3 | Does "new" mean never scanned, or every unmatched transaction from the past 7 days? Under the first reading, a receipt arriving a day late never matches. | Every unmatched transaction in the window. |
| 4 | Which receipt date counts: the date printed on the PDF or the email's arrival date? And is "within 2 days" before and after the charge? | Printed date, ±2 days. |
| 5 | Which PDF figure is the amount (total, subtotal, total with tip)? What if it can't be read or is in another currency? | Final total in the same currency; otherwise no match. |
| 6 | "Unread" means a receipt the user opens before 2 AM is never matched. Is that intended, and does TallyPocket mark matched emails as read? | Confirm intent. The spec says unread, so I kept it. |

**Needs a definition before build**

7. **Charge date:** is it the authorization date or the posting date? This also determines the 7-day window. Are pending transactions included?
8. **Time zone:** whose "local time" applies (user, company or device), and does it also govern Monday 9:00 AM?
9. **Skipped items:** do transactions with no matching receipt count as "skipped" and appear in "Needs Review" and the digest?
10. **Digest period:** what do the count and list cover? For example, the runs since the last digest, or everything still unresolved. Is an email sent when there's nothing to report, or while paused?
11. **Existing attachments:** are expenses that already have a manually attached receipt excluded? I'd assume yes.

If you only have time for a few, settle 1–4 first.
