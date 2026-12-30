Here are the three messages. I can't create files in this session, so save this as something like `en.json`:

```json
{
  "loans.dueReminder": {
    "message": "{loanCount, plural, one {{dayCount, plural, one {You have {loanCount, number} loan due in # day} other {You have {loanCount, number} loan due in # days}}} other {{dayCount, plural, one {You have {loanCount, number} loans due in # day} other {You have {loanCount, number} loans due in # days}}}}",
    "description": "Reminder to a co-op member about repayments coming due. loanCount = number of their loans due (e.g. 2). dayCount = days until they are due (e.g. 5). Inside the inner branches, # means DAYS; the loan number is written {loanCount, number}. Each branch is a full sentence. Add or change plural categories as your language needs."
  },
  "transfer.received": {
    "message": "{senderGender, select, f {{senderName} sent you {amount}. She says: {message}} m {{senderName} sent you {amount}. He says: {message}} other {{senderName} sent you {amount}. Their message: {message}}}",
    "description": "Tells a member that someone sent them money. senderName = a person's name (e.g. Wanjiku). amount = money already formatted with its currency (e.g. KES 1,500). message = the sender's own words, shown as typed and not translated. f/m/other = the SENDER's gender; 'other' means unknown, so keep it neutral. Use the branches for any words that agree with the sender, including the verb 'sent'. The reader's gender is not known."
  },
  "request.statusUpdate": {
    "message": "{type, select, loan {{status, select, approved {Your loan was approved} declined {Your loan was declined} other {There is an update on your loan}}} withdrawal {{status, select, approved {Your withdrawal was approved} declined {Your withdrawal was declined} other {There is an update on your withdrawal}}} other {There is an update on your request}}",
    "description": "Tells a member the result of something they asked the co-op for. 'loan' means their loan application; 'withdrawal' means taking money out of their savings. Each sentence is separate so that words can agree with the noun. Translate the sentences only, not the words loan, withdrawal, approved, declined or other where they appear before a brace."
  }
}
```

**Code changes needed**
- **Arguments:** pass numbers for `loanCount` and `dayCount`, not strings.
- **Amount:** format it first, for example `new Intl.NumberFormat(locale, {style: "currency", currency: "KES"}).format(amt)`. The symbol and position will follow the locale, so it may show as "Ksh" rather than "KES" after the number.
- **Gender:** your current code says "He" for anything that isn't `"f"`. The new message says "He" only for `"m"`, so check what the app actually stores.
- **File shape:** if your library expects plain `"key": "message"` pairs, move the descriptions into a separate file.

**Check before sending to translators**
- **Number 3's values:** `loan`, `withdrawal`, `approved` and `declined` are guesses from what you told me. They must match the code exactly, or members will get the vague "There is an update" text. If there are other statuses, such as pending or cancelled, send me the list and I'll add sentences for them.
- **Due today:** if `dayCount` can be 0, this says "due in 0 days". A separate "due today" branch would read better. Overdue loans need their own message.
- **Form of address:** I'd ask for *vous* in French and the polite እርስዎ in Amharic. The latter also avoids having to know the reader's gender. Please have your Amharic translator confirm it suits the app's tone.
