I can't write files in this session, so save this as something like `messages.en.json`. Key names are mine, so rename them to suit your code.

```json
{
  "loans.dueReminder": {
    "message": "{days, plural, =0 {{loanCount, plural, one {You have # loan due today} other {You have # loans due today}}} one {{loanCount, plural, one {You have # loan due in {days, number} day} other {You have # loans due in {days, number} day}}} other {{loanCount, plural, one {You have # loan due in {days, number} days} other {You have # loans due in {days, number} days}}}}",
    "description": "Repayment reminder in a savings and loans co-op app. {loanCount} = number of loans due, e.g. 2; shown by # in the text. {days} = days until they are due, e.g. 5; 0 means today. 'Due' means repayment is due. Keep each branch a whole sentence. Use the plural categories your language needs; in some, 'one' also covers 0, so keep the number in it. Address the member politely (French: vous; Amharic: እርስዎ)."
  },
  "transfer.received": {
    "message": "{senderGender, select, f {{senderName} sent you {amount}. She says: {message}} m {{senderName} sent you {amount}. He says: {message}} other {{senderName} sent you {amount}. They say: {message}}}",
    "description": "Shown when a member receives money. {senderName} = sender's name, e.g. Achieng Otieno. {amount} = money already formatted with its currency, e.g. KES 1,500. {message} = the sender's own words, not translated. {senderGender} selects the grammar: f, m, or other (unknown). Adjust the verb for 'sent' as well as 'says' where your language requires it. For 'other', use wording that does not assume a gender. Do not translate the words f, m, other or the placeholder names. Address the recipient politely (French: vous; Amharic: እርስዎ)."
  },
  "request.statusUpdate": {
    "message": "{status, select, approved {{type, select, loan {Your loan was approved} withdrawal {Your withdrawal was approved} other {Your request was approved}}} declined {{type, select, loan {Your loan was declined} withdrawal {Your withdrawal was declined} other {Your request was declined}}} other {There is an update on your request}}",
    "description": "Tells a member the co-op's decision on something they asked for. 'loan' = their loan application; 'withdrawal' = their request to take money out of savings. 'declined' means the co-op refused it, not the member. The last sentence is used when the status is unknown, so it must not suggest approval or refusal. Each sentence is separate so that agreement can differ. Do not translate the selector words (approved, declined, loan, withdrawal, other). Address the member politely (French: vous; Amharic: እርስዎ)."
  }
}
```

**Changes in behaviour**
- **"Due today":** I added this for `days = 0`, which previously read "due in 0 day".
- **Gender:** your code called anyone not marked `"f"` "He". Now only `"m"` gets "He", and anything else gets "They". If male is stored as something other than `m`, change that key.
- **Why gender wraps the whole message:** Amharic marks the sender's gender on "sent" too, not just on the pronoun.

**Code changes**
- Pass `days` and `loanCount` as numbers.
- Format the amount before passing it in: `new Intl.NumberFormat(locale, { style: "currency", currency: "KES" }).format(amt)`. It may display "Ksh" rather than "KES", depending on locale.

**Check before sending**
- **Values in number 3:** `loan`, `withdrawal`, `approved` and `declined` are taken from your guess. Search the code or database for the real ones, including case. Any value I missed, such as `pending`, gets the generic wording until you add a branch for it.
- **File shape:** if your i18n library expects plain `"key": "message"` pairs, keep the `message` strings in that file and send the descriptions alongside.
- **Politeness:** the notes ask for polite address. This is my recommendation, so change it if the co-op already has a house style.

I checked the branches by reading them, not with an ICU parser. Run them through your library with `days` and `loanCount` set to 0, 1, 2 and 5 before release.
