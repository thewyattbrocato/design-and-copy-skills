### (a) Should you apply GSM-7 limits and `Reply STOP` to email and an in-app toast?

**No.** Carrier SMS rules (GSM-7 160-character caps, segment math, and `Reply STOP` keywords) do not apply to email or in-app UI. Apply each surface's own conventions instead:

- **3-email post-signup onboarding drip:** Emails use UTF-8 with no GSM-7 limit. Aim for a mobile-scannable subject line (~35–50 characters as a starting point) paired with complementary preview text, one goal per email, explicit sequence stop rules (for example, stopping once the user completes onboarding), and a plain unsubscribe link/header—never `Reply STOP`.
- **In-app "Settings updated" toast:** Keep it to a brief, scannable confirmation (160 characters is far too long for a save toast) with no opt-out keyword. Make it a polite, accessible announcement and trigger it only after the save succeeds.

Are you also planning a separate SMS channel for onboarding or alerts? If so, carrier SMS rules would apply there only.

---

### (b) Transactional SMS check

**No rewrite needed.** The message already works cleanly as written:

```text
Cedar Bank: Card ending 4812 was used for $42.10 at Metro Market on May 3. Not you? Call 800-555-0133
```
`101/160 septets | GSM-7 | 1 segment`

**Why it passes:**
- **Encoding & headroom:** Every character—including `$`, `:`, `.`, `?`, and `-`—is in the basic GSM-7 alphabet (1 septet each; zero 2-septet extension characters and zero UCS-2 triggers), leaving 59 septets of headroom.
- **Clarity & trust:** Leads with the brand name (`Cedar Bank`), states one job clearly (card last 4 `4812`, amount `$42.10`, merchant `Metro Market`, explicit date `May 3`, and fraud-check phone number), avoids generic URL shorteners, and omits trailing punctuation after `800-555-0133` so it stays clean for tap-to-call parsing.

**Two quick notes before shipping:**
- **Dynamic fields:** If `Cedar Bank`, merchant name, or amount are populated dynamically, sanitize typographic punctuation (such as curly apostrophes `’` or em-dashes `—`) so a single merchant string cannot silently flip the SMS to UCS-2 (70 code units for 1 segment), and cap merchant length within your 59-septet headroom. (If cards are used across countries or time zones, confirm whether adding the currency code or year is needed; the current lock-screen preview at ~40 characters shows `Cedar Bank: Card ending 4812 was used fo`, with `$42.10` starting at character 43.)
- **Opt-out & compliance:** Transactional fraud alerts are distinct from promotional blasts that require `Reply STOP`, though opt-out and registration rules vary by jurisdiction and carrier program—confirm with qualified legal counsel. If you do append `. Reply STOP to opt out`, the message becomes `124/160 septets | GSM-7 | 1 segment`.
