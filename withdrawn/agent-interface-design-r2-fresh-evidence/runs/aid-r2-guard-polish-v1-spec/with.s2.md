## Tightened spec

**V1 Auto-Match: TallyPocket**

**Schedule:** Nightly at 2:00 AM local time.

**Inputs:**
- New bank card transactions from the past 7 days
- Unread PDF receipts in the user's connected receipts@ inbox folder

**Matching:** A receipt matches a transaction when it has the exact dollar amount and falls within 2 calendar days of the charge date. TallyPocket automatically attaches the matching PDF to the expense and labels it "Auto-matched."

**Exceptions:** A transaction is skipped and stays in "Needs Review" if it:
- has multiple possible receipt matches, or
- is over $500.

**Weekly digest:** One email on Mondays at 9:00 AM, showing how many items matched and listing skipped items.

**User controls:**
- Undo an attachment in one click.
- Pause Auto-Match at any time from the Expenses header.

## Ambiguities

The suggested answers are mine and aren't in the spec above.

**Resolve before building**

| # | Question | Suggested answer |
|---|---|---|
| 1 | After an undo, can the next nightly run reattach the same receipt? The 7-day lookback allows it. | No, never auto-reattach an undone pair. |
| 2 | What if one receipt matches several transactions (e.g., two $12.50 charges)? Only the reverse case is covered. | Skip all of them. |
| 3 | Which date must fall within 2 days: the date printed on the PDF or the email's arrival? Is "charge date" the authorization or posting date? | Printed receipt date and authorization date. |
| 4 | Is the 2-day window before and after the charge, or only after? | ±2 days. |
| 5 | "Unread" means a receipt the user opens is never matched. Is that intended? Does attaching it mark it read? | Needs a product call. |
| 6 | Does "new" mean not yet evaluated, or any unmatched transaction from the past 7 days? A receipt may arrive after the first run. | Re-evaluate all unmatched transactions in the window. |

**Also clarify**

- **Amount:** Does "exact dollar amount" include cents? Which figure on the PDF counts (e.g., total including tip)? How are foreign currencies, refunds and unreadable PDFs handled? *Suggested: match to the cent against the final total in the same currency, and leave the rest in "Needs Review."*
- **"Local time":** Is it the user's or the company's time zone, for both the run and the digest? Daylight saving changes can also make 2:00 AM nonexistent or repeated in some regions. *Suggested: the user's time zone, exactly one run per date.*
- **"Skipped":** Does the digest list include transactions with no matching receipt, or only the multiple-match and over-$500 cases? *Suggested: only those two cases.*
- **Digest period:** Which items are counted, do undone matches count, and is an email sent if there's nothing to report or Auto-Match is paused?
- **Existing attachments:** Are expenses with a manually attached receipt excluded? *Suggested: yes.*
- **Pause and resume:** How does a user resume, what happens to a run already in progress, and is anything older than 7 days left unmatched after a long pause?
- **Undo:** Does the expense return to "Needs Review," and can that receipt still match a different transaction?

As written, exactly $500.00 is eligible for auto-match, since only amounts *over* $500 are skipped.
