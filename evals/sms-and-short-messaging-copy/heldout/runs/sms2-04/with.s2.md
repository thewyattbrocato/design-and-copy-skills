```text
[brand]: Autumn clearance - [offer], code [code]. Ends [end date]. Shop: [link] Reply STOP to opt out
```
`65/160 fixed septets | GSM-7 | 1 segment` (95 septets left for placeholders; literal draft with brackets is `111/160 septets`, since each `[` and `]` counts as 2 septets in GSM-7)

- **What I kept out and what to confirm:** I kept `Reply STOP to opt out` because promotional SMS blasts require an opt-out line (for statutory compliance specifics in your region, check with legal counsel), and I replaced the unapproved discount and code with `[offer]` and `[code]` rather than drafting unconfirmed terms. Confirm `[brand]`, the approved `[offer]` (and scope), `[code]` (or drop `, code [code]` to free 7 fixed septets), `[end date]`, and a branded `https://` `[link]` (avoid generic public shorteners) before sending, and make sure automated `STOP` and `HELP` replies are active on the sender.
- **Placeholder budget (keeps rendered texts in 1 GSM-7 segment):** `[brand]` max 18, `[offer]` max 22, `[code]` max 10, `[end date]` max 10, `[link]` max 28 — totaling 88 septets (`153/160` rendered, leaving 7 septets of headroom). Keep all final values in plain GSM-7 (no curly quotes, em-dashes, backticks, or emojis), as a single non-GSM-7 character switches the whole message to UCS-2 (70 code units for 1 segment, 67 per part if split).
