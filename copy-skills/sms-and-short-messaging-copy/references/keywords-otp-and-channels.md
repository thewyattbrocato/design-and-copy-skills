# Keywords, WebOTP, MMS and WhatsApp templates

Operational guide for SMS trust/opt-out conventions, browser OTP autofill syntax, MMS payloads, WhatsApp Business templates and channel selection. Load when handling `STOP`/`HELP` replies, login verification codes, rich-media messages or cross-channel choices.

*(Note: Messaging laws, carrier registration programs and consent mandates differ by country and change over time. Treat the rules below as industry best practice and refer legal-compliance questions to qualified counsel.)*

## Sender identity, preview text and links

- **Put the brand name first.** Alphanumeric sender IDs are unsupported or rewritten on many long-code routes, so leading with the sender name prevents immediate spam deletion.
- **Fit the point inside ~40 characters** (starting point for phone lock-screen previews): lead with who it is and the primary event, code or time.
- **Use a branded domain for links.** Carriers frequently filter or block generic public shorteners because phishing campaigns abuse them. Never fabricate a domain; leave `[link]` when unsupplied.
- **Honor quiet timing and frequency expectations** stated at sign-up. Keep promotional and transactional traffic on separate opt-ins and senders whenever possible.

## Consent, STOP and HELP keyword replies

General best practice (aligned with CTIA messaging principles in the US):

- **Promotional / recurring SMS:** obtain explicit consent before sending (double opt-in provides stronger proof than single opt-in), disclose message frequency and data-rate notices at sign-up, and include a concise GSM-7 opt-out line (`Reply STOP to opt out`) in promotional blasts.
- **STOP handling:** treat `STOP` and standard synonyms (`CANCEL`, `END`, `QUIT`, `UNSUBSCRIBE`, plus plain-language opt-out intent) case-insensitively. Send **one** final confirmation message in 1 GSM-7 segment and suppress further sends until the person opts back in.
- **HELP handling:** treat `HELP` (and `INFO`) case-insensitively. Return the program/brand name, at least one real support contact (phone, email or URL), a message/data-rates notice, and the opt-out keyword — inside 1 GSM-7 segment.
- **Do not drop `STOP` from a promo blast just to save space.** Shorten adjectives or extra phrasing first.

Worked examples (invented scenario, verified GSM-7 single segment):

- **Reminder** (`124/160 septets | GSM-7 | 1 segment`):
  `Northgate Heating: Tech arrives Thu Jun 4, 1:45-3:45 PM. Need to change? Call 303-555-0174 or visit northgate.example/visit`
- **STOP reply** (`131/160 septets | GSM-7 | 1 segment`):
  `Northgate Heating Alerts: You are unsubscribed and will not receive more texts. Reply START anytime to rejoin or call 303-555-0174.`
- **HELP reply** (`137/160 septets | GSM-7 | 1 segment`):
  `Northgate Heating Alerts: For support call 303-555-0174 or email help@northgate.example. Msg/data rates may apply. Reply STOP to opt out.`

*(Only include `START` re-entry, phone, email or rates disclosures when confirmed by the program setup; bracket anything unsupplied.)*

## Origin-bound one-time code SMS (WebOTP)

The WebOTP format (WICG Origin-Bound One-Time Codes) lets browsers extract verification codes and bind them strictly to the real login origin, reducing phishing:

1. **Human-readable text first:** name the product, state the code and expiry (only if supplied), and add a short warning not to share the code.
2. **Blank line or newline separator**, then the binding line as the **very last line**.
3. **Exact final-line grammar:** `@<host> #<code>`
   - Start with `@` immediately followed by the **bare hostname** (e.g., `signin.fieldwork.example`).
   - **Never** include `http://`, `https://`, a port number, or a path (`/login`).
   - Put **exactly one space** between the host and `#`.
   - Immediately follow `#` with the code (no spaces inside the code).
   - **Nothing may follow it** — no trailing period, signature, opt-out footer, blank line or marketing note. Any trailing content breaks browser parsing.
4. **Stay inside 1 GSM-7 segment** so the code arrives quickly and intact without reassembly delays.

Worked example (`123/160 septets | GSM-7 | 1 segment`, invented scenario):

```text
Fieldwork: Your sign-in code is 739204. It expires in 10 minutes. Never share this code.

@signin.fieldwork.example #739204
```

Downstream warning: remind engineering not to append global SMS footers or trailing newlines after the `@host #code` line.

## MMS payload rules (US and Canada)

- **When MMS beats concatenated SMS:** once a message needs an image/GIF/contact card or exceeds ~3 GSM-7 SMS segments (~460 septets), MMS often renders more cleanly as a single payload.
- **Body length:** major US and Canadian API platforms (such as Twilio) accept up to **1,600 characters** in an MMS body; keep copy concise and readable on a phone screen rather than treating it like an email.
- **Media size:** API gateways may accept up to ~5 MB, but carrier gateways frequently compress or drop large files; target **under ~600 KB to 1 MB** as a practical starting point.
- **Subject lines are unreliable:** many US and Canadian carriers strip or ignore the MMS Subject field. Put the opening hook or title directly at the top of the body text instead.

## WhatsApp Business message templates

WhatsApp Business templates are reviewed and categorized by Meta before broadcast outside the 24-hour customer-service window. Keep two checks tight:

1. **No leading or trailing variables:** fixed text must appear **before** the first variable placeholder and **after** the last variable placeholder in template bodies and headers.
   - Fails review: `{{1}}, your invoice is ready for {{2}}`
   - Clean: `Hello {{1}}, your invoice for order {{2}} is ready to view.`
2. **Strict Utility vs Marketing separation:**
   - **Utility templates** must stay strictly factual and tied to a user-initiated action or ongoing transaction (order confirmation, parcel status, appointment update, receipt).
   - Even one line of upsell, discount code, referral ask or cross-sell can cause Meta to **silently approve the submission as Marketing** (instead of rejecting it), billing at higher Marketing rates. Always verify the approved category after review and request a category review if a purely transactional template was misclassified.
   - **Never guarantee approval or category pricing** — final classification happens during Meta review. Keep runtime variable payloads equally free of promotional lines.
3. **Static-to-variable ratio and clean sample values:**
   - Hardcode known static identifiers (such as a single business's name) as fixed template text once finalized, rather than turning every noun into a variable; keep variable density modest and numbering sequential (`{{1}}`, `{{2}}`, `{{3}}`) with no gaps.
   - Supply clearly labeled illustrative sample values in a separate list or table marked as placeholder examples (never wrap `[example: ...]` brackets inside the sample text itself).
4. **Runtime parameter formatting limits (Cloud API):**
   - Dynamic parameter values cannot contain newlines (`\n`), tabs (`\t`), or more than 4 consecutive spaces (hardcode line breaks in the approved template body itself; invalid parameters trigger validation errors such as `132018`).
   - Avoid stacking adjacent raw variables with no fixed words between them, and avoid excessive line breaks or uppercase shouting. Optional static headers, short footers, or action buttons may be noted when helpful, without adding SMS GSM-7 limits or `Reply STOP` notes to a WhatsApp-only template.

## Choosing SMS vs MMS vs WhatsApp Business

| Scenario | Best default | Why / key tradeoffs |
|---|---|---|
| Urgent OTP / security code, broad global reach, unknown app/data availability | **1-segment GSM-7 SMS** | Works over basic cellular with no data or app install; fast, cheap, supports `@host #code` autofill. Watch UCS-2 traps. |
| Visual promotion or product reveal with image + multi-sentence caption (US/Canada) | **MMS** | Single payload with image + up to ~1,600-char body avoids fragmented 3+ segment SMS. Mind ~600 KB–1 MB media target and inconsistent subject-line display. |
| Rich transactional updates / international audience explicitly opted into WhatsApp | **WhatsApp Business Utility template** | Avoids high international SMS segment costs and 160-char squeezing; structured details. Requires prior WhatsApp opt-in and template review; strip all promos to hold Utility pricing. |
| Recurring text-only reminders / alerts in SMS-first markets | **1-segment GSM-7 SMS** | Low cost and universal delivery when brand is upfront and length stays <=160 septets (or <=70 UCS-2 units for non-Latin scripts). |
| Multi-paragraph narrative, newsletters, or sequences | **Email** (`email-and-sequences`) | Not a carrier short-messaging task; avoid forcing GSM-7 or `STOP` syntax. |
| Ephemeral in-product feedback (toasts, banners) | **In-app microcopy** (`ux-microcopy`) | No carrier segment cap or opt-out keyword applies. |
