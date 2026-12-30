I can't write files in this session, so save this as something like `messages.en.json`:

```json
{
  "loans.dueReminder": {
    "message": "{loanCount, plural, one {{dayCount, plural, one {You have {loanCount, number} loan due in # day} other {You have {loanCount, number} loan due in # days}}} other {{dayCount, plural, one {You have {loanCount, number} loans due in # day} other {You have {loanCount, number} loans due in # days}}}}",
    "description": "Repayment reminder. loanCount = number of loans the member must repay; dayCount = days until they are due. Inside the dayCount branches, # is the number of days. Use the plural categories your language needs. In French and Amharic, 'one' also covers 0, so keep the number placeholders and don't write a literal 1."
  },
  "transfer.received": {
    "message": "{senderGender, select, f {{senderName} sent you {amount, number} KES. She says: {message}} m {{senderName} sent you {amount, number} KES. He says: {message}} other {{senderName} sent you {amount, number} KES. They say: {message}}}",
    "description": "Shown when a member receives money. senderName = sender's name; amount = sum in Kenyan shillings; message = the sender's own words, not translated. f/m/other is the SENDER's gender; 'other' means unknown or unspecified. Verbs may agree with the sender in any part of the sentence, including 'sent'. If your language has no neutral form for 'other', rephrase, e.g. with 'Message:'. For 'you', use a polite form that doesn't assume the reader's gender."
  },
  "transaction.statusUpdate": {
    "message": "{type, select, loan {{status, select, approved {Your loan was approved} declined {Your loan was declined} other {There is an update on your loan}}} withdrawal {{status, select, approved {Your withdrawal was approved} declined {Your withdrawal was declined} other {There is an update on your withdrawal}}} other {{status, select, approved {Your request was approved} declined {Your request was declined} other {There is an update on your request}}}}",
    "description": "Result of a member's request. 'loan' means a loan application; 'withdrawal' means a request to take money out of savings. Each sentence is written out in full so words can agree with the noun. Translate the text only, not the keywords (loan, withdrawal, approved, declined, other)."
  }
}
```

**Check these against the code**

- **Type and status values (number 3):** I used your guess of `loan`/`withdrawal` and `approved`/`declined`, and haven't verified it. The match is exact, so `Approved` or `rejected` would fall through to "There is an update on your…". That fallback is deliberately neutral so an unknown status never tells someone their money was approved or declined. Search for where `status` and `type` are set, and add a branch for each other value, such as `pending`.
- **Gender (number 2):** your code shows "He" for anything other than `"f"`. The new message expects `"m"` for men, and anything else gets "They say". If the app stores a different value for men, rename that branch.
- **Variable names:** pass `loanCount`, `dayCount`, `senderGender`, `senderName`, `amount`, `message`, `type` and `status`. The counts and `amount` should be numbers, not preformatted strings.

**Changes in what users see:** zero loans now reads "0 loans" instead of "0 loan", and amounts get locale formatting, such as "1,500" instead of "1500". If a reminder can fire on the due date, you may also want separate "due today" wording rather than "due in 0 days".
