Save this as something like `en.json`:

```json
{
  "loans.dueReminder": {
    "message": "{loanCount, plural, one {{dayCount, plural, one {You have {loanCount, number} loan due in {dayCount, number} day} other {You have {loanCount, number} loan due in {dayCount, number} days}}} other {{dayCount, plural, one {You have {loanCount, number} loans due in {dayCount, number} day} other {You have {loanCount, number} loans due in {dayCount, number} days}}}}",
    "description": "Repayment reminder. loanCount = number of loans the member must repay (e.g. 2). dayCount = days left until they are due (e.g. 5). Translate each full sentence; add or remove plural forms as your language needs."
  },
  "transfers.received": {
    "message": "{senderGender, select, f {{senderName} sent you {amount, number} KES. She says: {message}} m {{senderName} sent you {amount, number} KES. He says: {message}} other {{senderName} sent you {amount, number} KES. They say: {message}}}",
    "description": "Shown to a member who has received money. senderName = a person's name (e.g. Wanjiku). amount = Kenya shillings (e.g. 1,500). message = the sender's own words, not translated. The gender is the SENDER's; verbs may need to agree with it. The reader's gender is unknown, so use a form of 'you' that works for anyone (important in Amharic)."
  },
  "requests.statusUpdate": {
    "message": "{type, select, loan {{status, select, approved {Your loan was approved} declined {Your loan was declined} other {There is an update on your loan}}} withdrawal {{status, select, approved {Your withdrawal was approved} declined {Your withdrawal was declined} other {There is an update on your withdrawal}}} other {There is an update on your account}}",
    "description": "Result of a member's request. 'loan' = money borrowed from the co-op; 'withdrawal' = taking out savings. Translate each sentence separately so the grammar matches the noun. Do not translate the words before the braces (loan, withdrawal, approved, declined, other)."
  }
}
```

**Code changes**
- Pass these names: `loanCount`, `dayCount`, `senderName`, `senderGender`, `amount`, `message`, `type`, `status`.
- Pass counts and `amount` as numbers, not preformatted strings.

**Check before shipping**
- **Number 3's values are guesses from your description.** Search the code or database for every `type` and `status`. Anything unlisted, including `Loan` with a capital L, silently shows the generic "update" sentence. A value like `pending` needs its own branch.
- **Gender:** your code showed "He" for anything other than `"f"`. Now `"m"` shows "He", and missing or other values show "They". If male is stored as something other than `"m"`, change that branch key.
- **Due today:** if `dayCount` can be 0, English will read "due in 0 days". I can add "due today" wording for that case. Overdue loans would need a separate message.

**For whoever manages translation**
- The `message`/`description` layout is an assumption, so adjust it to what your i18n library or translation tool expects.
- In French text, use the typographic apostrophe `’`. A straight `'` has a special meaning in ICU and can break a placeholder.
- Have a native speaker review the Swahili, Amharic and French, since these messages are about people's money.
