I can't save files in this session, so copy this into a `.json` file (e.g. `messages.en.json`):

```json
{
  "loans_due": {
    "message": "{loanCount, plural, one {{dayCount, plural, =0 {You have {loanCount, number} loan due today} one {You have {loanCount, number} loan due in # day} other {You have {loanCount, number} loan due in # days}}} other {{dayCount, plural, =0 {You have {loanCount, number} loans due today} one {You have {loanCount, number} loans due in # day} other {You have {loanCount, number} loans due in # days}}}}",
    "description": "Reminder that the member has loans to repay. loanCount = number of loans; dayCount = days until they are due (0 = today). Keep every branch a full sentence, and use the plural categories your language needs. Keep the number variables: in some languages, including French and Amharic, the 'one' form also covers 0. Amharic: 'you' is gendered; use the polite form (እርስዎ) unless the team provides the member's gender."
  },
  "money_received": {
    "message": "{senderGender, select, f {{senderName} sent you {amount, number} KES. She says: {note}} m {{senderName} sent you {amount, number} KES. He says: {note}} other {{senderName} sent you {amount, number} KES. They say: {note}}}",
    "description": "Notification that another person sent the member money. senderName = sender's name; amount = sum in Kenyan shillings; note = the sender's own words, not translated. senderGender refers to the SENDER (f, m, other), not the reader. For 'other', use natural gender-neutral wording; rephrasing to avoid a pronoun is fine. If your language does not mark gender here, the branches may be identical. Amharic: the verbs may need to agree with the sender, and 'you' refers to the reader (polite form suggested)."
  },
  "request_status": {
    "message": "{requestType, select, loan {{status, select, approved {Your loan was approved} declined {Your loan was declined} other {The status of your loan has changed}}} withdrawal {{status, select, approved {Your withdrawal was approved} declined {Your withdrawal was declined} other {The status of your withdrawal has changed}}} other {{status, select, approved {Your request was approved} declined {Your request was declined} other {The status of your request has changed}}}}",
    "description": "Result of something the member asked the co-op for: a loan or a withdrawal of savings. Each combination is a separate sentence so that noun class, gender and verb agreement can differ. Translate each one in full. The 'other' branches are fallbacks for types or statuses not listed. Amharic: use the polite form of 'your'."
  }
}
```

**Check these against your code**
- **Values in #3:** `loan`, `withdrawal`, `approved` and `declined` come from your "something like". They must match exactly, including case. A mismatch such as `rejected` won't raise an error; the user just gets the vaguer fallback. Search for where that string gets built, or paste me the code.
- **Gender in #2:** your code only tests for `"f"`, so I guessed `m` for male. If male is stored as something else, those senders will show as "They".
- **Amount:** pass `amount` as a number, not an already formatted string.
- **Variable names:** I renamed `n`, `d`, `amt`, `msg` and so on to be clearer for translators, so update the calling code to match.

**Changes to the English**
- Zero days now reads "due today" instead of "due in 0 day".
- A sender who is neither `f` nor `m` now gets "They say" instead of "He says".
- Unknown values in #3 now get a fallback sentence.
