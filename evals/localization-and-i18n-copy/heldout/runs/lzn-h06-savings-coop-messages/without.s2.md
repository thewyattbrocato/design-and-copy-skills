I can't write files in this session, so save this as `messages.json`:

```json
{
  "loans_due": {
    "message": "{loanCount, plural, one {{dayCount, plural, one {You have # loan due in # day} other {You have # loan due in # days}}} other {{dayCount, plural, one {You have # loans due in # day} other {You have # loans due in # days}}}}",
    "description": "Reminder about upcoming loan repayments. loanCount = number of loans due; dayCount = days until they are due. Each # shows the number from its own plural (loanCount before 'loan', dayCount before 'day'). Translate each full sentence, using the plural forms your language needs. Keep # in the 'one' forms, because in French and Amharic 'one' also covers 0."
  },
  "money_received": {
    "message": "{gender, select, f {{name} sent you {amt, number} KES. She says: {msg}} other {{name} sent you {amt, number} KES. He says: {msg}}}",
    "description": "Notification that another person sent the user money. name = sender's name; amt = amount in Kenyan shillings; msg = text the sender typed, shown as written and not translated. gender is the sender's: 'f' is female, 'other' is currently used for everyone else and reads as male. Adjust any words that depend on the sender's gender."
  },
  "transaction_status": {
    "message": "{type, select, loan {{status, select, approved {Your loan was approved} declined {Your loan was declined} other {Your loan was updated}}} withdrawal {{status, select, approved {Your withdrawal was approved} declined {Your withdrawal was declined} other {Your withdrawal was updated}}} other {{status, select, approved {Your request was approved} declined {Your request was declined} other {Your request was updated}}}}",
    "description": "Tells the user the outcome of a loan or withdrawal request. 'loan' means money borrowed from the co-op; 'withdrawal' means taking money out of savings. The 'other' forms are fallbacks for any other type or status. Translate every sentence separately so that agreement (French gender, Swahili noun class, Amharic verb form) is correct. Do not translate the keywords loan, withdrawal, approved, declined or other."
  }
}
```

**Check before shipping**

- **Values in number 3:** `loan`, `withdrawal`, `approved` and `declined` are from your guess. Search the code for everything that sets `type` and `status`, including capitalisation, since `Approved` won't match `approved`. Anything like `pending` or `deposit` currently gets the vague fallback and needs its own branch.
- **Gender:** I kept your behaviour, so anyone who isn't `"f"` is called "He", including people with no gender recorded. If male is stored as `"m"`, I'd add an `m` branch and make `other` say "{name} says".
- **Amount:** pass `amt` as a number, not an already formatted string. `loanCount` and `dayCount` must be numbers too.
- **Due today:** if `dayCount` can be 0, "due in 0 days" reads badly. An `=0` branch saying "due today" would fix it.
