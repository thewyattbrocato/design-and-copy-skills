```text
[brand]: Autumn clearance - [offer] with code [code]. Ends [end date]. Shop: [link] Reply STOP to opt out
```
`69/160 fixed septets (115/160 literal with brackets) | GSM-7 | 1 segment (91 septets left for values)`

- **What I kept out:** Promotional blasts need a concise opt-out line (`Reply STOP to opt out`), so I left it in—there is still plenty of room for urgency in one segment (use an exact date in `[end date]` once confirmed). Because merchandising has not approved the discount or promo code, I replaced `40% off everything` and `FALL40` with `[offer]` and `[code]` rather than locking in unconfirmed terms.
- **Placeholder budgets & checks:** To stay under 160 septets with 5 septets of headroom (155/160 max), cap `[brand]` at 18, `[offer]` at 20, `[code]` at 10, `[end date]` at 10, and `[link]` at 28 (use your branded domain with `https://` rather than a generic public shortener). Keep supplied values in plain GSM-7 punctuation—curly quotes, em-dashes, or emojis flip the entire text to UCS-2 (70 code units for 1 segment, 67 per part concatenated), and `^ { } \ [ ~ ] | €` count as 2 septets each. Ensure `STOP`/synonyms and `HELP` auto-replies fit 1 GSM-7 segment; for jurisdiction-specific messaging-law questions, consult legal counsel.
