### (a) Onboarding email drip & in-app toast — **No, don't apply either rule.**

Both **GSM-7 160-character limits** and **`Reply STOP` opt-out lines** are **SMS-specific** rules (telecom encoding/segment billing and SMS keyword opt-out compliance such as TCPA/CTIA/carrier rules). They don't fit email or in-app UI:

| Rule | 3-email onboarding drip | In-app "Settings updated" toast |
| --- | --- | --- |
| **GSM-7 160-char limit** | **No.** Email uses MIME/UTF-8 with no 160-char or segment billing constraint. (Keep subject lines short for mobile preview readability as a UX guideline, not an encoding limit.) | **No.** Toasts are rendered directly in your UI with no carrier encoding or segment limit. Keep them brief for UX — e.g., `"Settings updated"`. |
| **`Reply STOP` opt-out** | **No.** Replying `STOP` doesn't reliably unsubscribe email recipients. Use email-appropriate compliance instead: a visible unsubscribe link, `List-Unsubscribe` / `List-Unsubscribe-Post` one-click headers (required for bulk senders by Gmail/Yahoo), accurate sender info, and a physical postal address where commercial email laws (e.g., CAN-SPAM) apply. | **No.** It's an ephemeral confirmation of a user-initiated action — users can't reply to a toast, and there's no recurring campaign to opt out of. Put notification controls in settings instead. |

Reserve GSM-7 awareness and `Reply STOP` strictly for actual **SMS/MMS** messages.

---

### (b) Transactional SMS check — **No rewrite needed for core length, encoding, or clarity.**

Message:
> `Cedar Bank: Card ending 4812 was used for $42.10 at Metro Market on May 3. Not you? Call 800-555-0133`

**What already passes:**
- **Length & encoding:** **101 characters**, **101 GSM-7 septets**, **1 SMS segment** (59 characters of headroom under the 160-character limit). Every character—including `$`, `:`, `?`, `.`, and ASCII `-`—is in the basic GSM-7 table (1 septet each).
- **Content & trust:** Leads with the brand (`Cedar Bank:`), masks the card to the last 4 digits, includes amount/merchant/date, avoids links/URL shorteners (good for anti-phishing and carrier filtering), and gives a clear action if unauthorized.

**Three things to verify before shipping (not blockers to the wording itself):**
1. **Dynamic merchant names & encoding:** If the merchant name or amount comes from live card-network data, a long merchant name (>59 extra chars) or a single non-GSM-7 character (e.g., `€`, accented letters, curly quotes `’`, en/em dashes `–`/`—`) will push the message to 2+ segments or switch the entire SMS to UCS-2 (70 chars/segment). Transliterate/sanitize and cap the merchant field length.
2. **Opt-out / carrier requirements (`STOP`/`HELP`):** One-off transactional/fraud alerts generally don't need `Reply STOP` inside every message as long as your program still handles inbound `STOP`/`HELP` keywords and sends opt-out terms at enrollment and periodically. If your legal/carrier review requires an explicit opt-out line on recurring spend alerts, appending `. Reply STOP to opt out.` brings this example to **125 chars** (still 1 GSM-7 segment, leaving 35 chars of headroom) — just confirm whether `STOP` suppresses *spend alerts only* vs. critical fraud alerts.
3. **Placeholder phone number & anti-phishing:** `800-555-0133` is in the reserved fictional `555-01xx` range, so swap in your verified fraud number before launch. If your security team prefers not to include phone numbers in bank texts (to reduce spoofing/phishing), replacing the ending with `Not you? Call the number on the back of your card.` also lands at **125 chars** (1 GSM-7 segment).
