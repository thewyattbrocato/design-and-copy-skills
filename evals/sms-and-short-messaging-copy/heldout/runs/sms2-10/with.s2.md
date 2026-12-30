### (a) Should we apply GSM-7 160-character limits and `Reply STOP` to the email drip and in-app toast?

**No.** Carrier SMS constraints (GSM-7 encoding, 160-septet segments, and `Reply STOP` keywords) do not apply to email or in-app UI surfaces, and enforcing them there hurts usability without any carrier benefit.

Use each channel's own conventions instead:

- **3-email onboarding drip:** Emails use UTF-8 with no GSM-7 cap. Aim for mobile-scannable subject lines (~35–50 characters as a starting point) paired with complementary preview text, one goal per email, clear sequence stop rules (for example, stopping onboarding nudges once the user finishes setup), and a standard unsubscribe link/header — never `Reply STOP`.
- **In-app "Settings updated" toast:** Keep it brief and scannable (160 characters is far too long for a save confirmation; `"Settings updated"` is already the right scale), omit any opt-out keyword, use a polite accessible announcement for screen readers, and trigger it only after the save succeeds.

Are you also planning a separate SMS channel for onboarding or alerts? If so, carrier rules apply only to those text messages.

---

### (b) Does this transactional SMS need a rewrite?

**No rewrite needed.** Keep it as written:

```text
Cedar Bank: Card ending 4812 was used for $42.10 at Metro Market on May 3. Not you? Call 800-555-0133
```
`101/160 septets | GSM-7 | 1 segment`

What already works:
- **Encoding & headroom:** Every character — including `$`, `:`, `.`, `?`, and the ASCII hyphens `-` — is in the GSM-7 basic set (1 septet each; zero 2-septet extension characters and zero UCS-2 triggers), leaving 59 septets of headroom in a single segment.
- **Identity & clarity:** Opens with the brand name (`Cedar Bank:`), specifies the card last four digits (`4812`), amount, merchant, explicit date (`May 3`), and a single fraud action without a generic URL shortener or promotional clutter.

Two quick checks before sending:
- **Confirm the phone number and dynamic field limits:** Verify `800-555-0133` is your live fraud line (555-01xx is typically a placeholder range). If this renders from a template, set a worst-case length cap for merchant names (staying within the 59 remaining septets to avoid spilling into 2 segments at 153 septets per part) and sanitize CMS/merchant curly quotes, dashes, or emojis that would flip the entire text to UCS-2 (70/67-unit limit); also note that `€` costs 2 septets if you later localize currencies.
- **Preview & opt-out notes:** The dollar amount (`$42.10`) starts at character 43, just past a typical ~40-character lock-screen preview (`Cedar Bank: Card ending 4812 was used fo`), though who/what is already clear. You do not need to add `Reply STOP` to a one-off transactional alert the way you would for a promotional or recurring campaign — just keep automated `STOP`/`HELP` keyword handling active on the sending program as required (confirm exact jurisdictional rules with legal counsel).
