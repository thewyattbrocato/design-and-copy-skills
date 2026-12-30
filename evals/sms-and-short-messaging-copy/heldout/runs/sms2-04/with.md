```text
[brand]: Autumn clearance! Get [offer] with code [code]. Ends [end date]. Shop: [link]
Reply STOP to opt out
```
`72/160 fixed septets | GSM-7 | 1 segment` *(excludes placeholders; 88 septets remain for variables)*

- **Opt-out and placeholders:** Promotional SMS blasts should keep a concise GSM-7 opt-out line (`Reply STOP to opt out`), with automated single-segment `STOP` (plus standard synonyms) and `HELP` replies configured; legal rules vary by jurisdiction, so confirm specifics with counsel if needed. I replaced the unapproved discount and promo code with `[offer]` and `[code]` until merchandising signs off (drop `with code [code]` to free 11 fixed septets if the discount applies automatically). Before sending, fill `[brand]`, `[end date]` (prefer a calendar date over relative words like "tomorrow"), and `[link]` (use a branded domain with `https://`, never a generic public shortener).
- **Variable budgets and encoding:** Keep rendered values within `[brand]` <= 18, `[offer]` <= 18, `[code]` <= 10, `[end date]` <= 10, and `[link]` <= 26 septets (**154/160** worst case, leaving 6 septets of headroom before spilling to 161+ septets and splitting into 2 GSM-7 segments capped at 153 septets each, or 306 total). Sanitize dynamic fields to plain ASCII (any curly quote, em-dash, or emoji flips the whole SMS to UCS-2 at 70/67 code units). *(As shown with literal brackets, the unmerged draft is 118/160 GSM-7 septets because each `[` and `]` consumes 2 septets.)*
