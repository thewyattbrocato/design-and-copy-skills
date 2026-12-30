### (a) Should you apply GSM-7 limits and `Reply STOP` to onboarding emails and in-app toasts?

**No.** Carrier SMS rules (GSM-7 encoding, 160-septet limits, and `Reply STOP` keywords) do not apply to email or in-app UI.

- **3-email post-signup onboarding drip:** Email uses UTF-8 with no GSM-7 or 160-character cap. Focus on mobile-scannable subject lines (~35–50 characters as a starting point) paired with complementary preview text, one goal per email, explicit sequence stop rules (so completed users exit the drip), and a standard unsubscribe link/header — never `Reply STOP`.
- **In-app "Settings updated" toast:** No encoding cap or opt-out keyword applies. Keep it as a brief, scannable confirmation (160 characters is far too long for a save toast), use a polite accessible announcement, and fire it only after the save actually succeeds.

Are you also planning a separate SMS channel for onboarding or settings notifications? If so, share the draft and I can apply carrier rules to that channel.

---

### (b) Does the transactional SMS need a rewrite?

**No — it already works cleanly and does not need a rewrite.**

```text
Cedar Bank: Card ending 4812 was used for $42.10 at Metro Market on May 3. Not you? Call 800-555-0133
```
`101/160 septets | GSM-7 | 1 segment`

Why it holds up:
- **Encoding & headroom:** Every character — including `$`, `:`, `.`, `?`, and `-` — is 1 septet in the GSM-7 basic alphabet, with zero 2-septet extension characters or Unicode triggers, leaving 59 septets of headroom.
- **Identity & clarity:** Leads with the brand name (`Cedar Bank:`), keeps the event clear in the lock-screen preview, uses a concrete date (`May 3`) rather than a fragile relative word like "today," avoids generic URL shorteners, and gives a clear action if unrecognized.

Two short notes before shipping:
- **Dynamic template headroom & sanitization:** The fixed boilerplate (`Cedar Bank: Card ending  was used for  at  on . Not you? Call `) is **62 septets**, leaving **98 septets** across your five variables (`[last4]`, `[amount]`, `[merchant]`, `[date]`, `[phone]`) to stay within 1 GSM-7 segment. Sanitize upstream merchant names for curly quotes, dashes, or non-GSM characters: a single non-GSM character flips a 101-character alert to UCS-2, where 101 UTF-16 code units exceed the 70-unit single-segment limit and split into **2 segments** (67 units per part after 6-byte UDH overhead; 2-segment cap is 134).
- **Pre-send checks:** Verify the live fraud/support number before launch (`800-555-0133` is in a placeholder range) and confirm that your SMS program handles `STOP`/`HELP` replies automatically (for jurisdiction-specific consent or opt-out legal requirements, check with qualified counsel).
