---
name: sms-and-short-messaging-copy
description: >-
  Use whenever you write, audit, fix or count carrier-constrained SMS, MMS or WhatsApp Business messages, in any
  language - "fit inside one SMS segment", "why did this split into two parts", "check this for Unicode
  triggers", "format a verification text for browser autofill", "handle opt-out keyword responses", "prepare a
  WhatsApp notification template". Covers GSM-7 vs UCS-2 segment math, two-septet extension characters, sender
  identity, branded links, STOP/HELP replies, WebOTP last-line syntax, MMS tradeoffs and WhatsApp template variable
  hygiene. Not for email sequences or newsletters (email-and-sequences), in-app toasts or product UI strings
  (ux-microcopy), cross-channel alert routing or quiet hours (notification-and-alert-architecture), or formal
  TCPA/GDPR legal compliance advice.
---

# SMS and short messaging copy

Carrier texts arrive on a locked screen with strict byte limits, per-segment billing, and sender filters that punish carelessness. Good short messaging makes every character pay its way: the reader sees who sent it and what matters immediately, the encoding stays intentional, opt-out and autofill syntax work reliably, and nothing is fabricated or miscounted.

## Do not produce

- A claimed segment count that was guessed rather than counted from the exact string.
- Smart/curly quotes, em-dashes, en-dashes, horizontal ellipses, backticks or emojis slipped into a Latin-script SMS promised to fit in 160 characters.
- A generic public URL shortener that triggers carrier spam filtering or hides the destination domain.
- A promotional or recurring SMS blast with the opt-out instruction removed.
- A WebOTP line with `https://`, a path, a port, a missing space before `#`, or trailing text or blank lines after it.
- A WhatsApp Business Utility template that sneaks in a discount, upsell or cross-sell, or starts or ends the body with a variable placeholder.
- An invented brand name, discount, promo code, ETA, support contact, URL, fee or carrier-approval guarantee.
- Advice to drop a reader's non-Latin script (Japanese, Korean, Chinese, Arabic, Cyrillic and others) just to chase a 160-character limit.

## When not to use

- Emails, newsletters, subject lines, preview text and multi-email drips: `email-and-sequences`, if installed.
- In-app toasts, banners, errors, tooltips and product UI strings: `ux-microcopy`, if installed.
- Choosing which events fire push, email or in-app alerts, batching, deduplication and quiet hours: `notification-and-alert-architecture`, if installed.
- Auth screen layout, passkeys and MFA recovery flows (beyond formatting the SMS text itself): `authentication-and-account-security-ux`, if installed.
- Verifying marketing claims, scarcity or deadlines: `honest-claims`, if installed.
- Statutory compliance determinations (TCPA, CTIA registration audits, GDPR, country-specific sender rules): note that rules vary by jurisdiction and change, and refer to qualified legal counsel.

*(In user-facing replies, never mention internal skill names, file-read permissions, or tool limits; refer plainly to the channel or convention.)*

## Core rules

### 1. Encoding and segment math

Every standard SMS payload is capped at **140 bytes** (1,120 bits). Never treat characters and segments as one-to-one without checking the encoding:

- **GSM-7 (default 7-bit alphabet):** **160** septets for 1 segment; **153** septets per segment once concatenated (7 septets reserved per part for the User Data Header). Most gateways cap concatenation around 10 segments (starting point: 1,530 septets).
- **UCS-2 (16-bit Unicode):** **70** UTF-16 code units for 1 segment; **67** code units per segment once concatenated (typical 10-segment cap: 670 code units).
- **All-or-nothing trigger:** one character outside GSM-7 shifts the **entire** message to UCS-2. Common silent culprits include curly apostrophes and quotes (`‘ ’ “ ”`), em-dash (`—`), en-dash (`–`), ellipsis (`…`), backtick (`` ` ``), non-breaking spaces, and any emoji. Note that non-BMP emojis count as **2** UTF-16 code units (and combined emoji sequences can take more).
- **Two-septet GSM-7 extension characters:** `^`, `{`, `}`, `\`, `[`, `~`, `]`, `|`, `€` and form feed require an escape byte (`0x1B`) and consume **2 septets** each inside GSM-7.
- **Default to plain ASCII punctuation** in Latin-script SMS (`'`, `"`, `-`, `...` only when needed, zero emojis); change only when the user explicitly accepts the 70/67-unit UCS-2 segment cost.
- **Honor non-Latin scripts:** when the reader's language requires UCS-2, keep the script intact, aim for `<=70` code units for a single segment, or report the exact 67-unit multi-segment count. Never suggest stripping the language into romaji or English unless asked.
- **Do not overstate accents:** many common Western European accented letters (`é`, `è`, `ä`, `ö`, `ü`, `ñ`, `ß`, `Ç`, `£`) sit inside GSM-7 basic at 1 septet; others (`á`, `í`, `ó`, `ú`, `ç`, `ê`, `î`, `ô`, `û`) trigger UCS-2. Check the exact table before generalizing.

For the full punctuation culprit list, counting protocol, and placeholder worst-case math, load [encoding-and-segments.md](references/encoding-and-segments.md) whenever auditing counts, splitting causes, non-Latin scripts or dynamic templates.

### 2. Count accurately before delivering

Never eyeball a length or segment count. Count deterministically with code when execution access exists; otherwise silently count the exact final string in 10-character chunks (spaces, punctuation and each newline as 1), add `+1` for each GSM-7 extension character (`^ { } \ [ ~ ] | €`), or count UTF-16 code units (`+1` extra for non-BMP emojis) in UCS-2, and verify the sum backward from the end before printing. Never mention blocked commands, shells, or tool permissions in the final answer.

When explaining why a message split across segments, show the concrete boundary math (for example, 6-byte UDH overhead turning 70 into 67 code units per part, with 2 UCS-2 segments capping at 134 code units) rather than unexplained shorthand.

Always append one compact count line right under each delivered SMS, for example:
`124/160 septets | GSM-7 | 1 segment`

Aim to leave modest headroom instead of packing to 160/160, without dropping the core noun that says what the message is (such as reminder, arrival, or receipt). For templates with placeholders, report the **fixed** count and list a worst-case length budget for each variable (e.g., `[brand]` max 18, `[link]` max 26) so downstream expansion cannot silently spill into a second segment.

### 3. Identity, clarity and links

- **Name the sender in the opening words.** Long codes and international routes frequently omit or rewrite alphanumeric sender IDs, so lock-screen trust depends on the text itself.
- **Front-load the core fact** (roughly the first 40 characters survive most lock-screen previews).
- **Use a branded domain, never a generic public shortener.** Prefer `https://` when headroom allows for reliable mobile tap-to-open detection (drop the scheme only when tight on budget, noting the tradeoff). Never fabricate a domain; insert `[link]` if unsupplied. Keep trailing punctuation off URLs and emails, and separate an appended opt-out with a space or newline instead of running it into a link.
- **Keep one job per text.** Confirmations confirm; reminders remind; promos sell one offer with one link.

### 4. Keywords, WebOTP, MMS and WhatsApp templates

- **Promotional vs transactional consent:** keep marketing blasts separate from operational alerts. Include a concise GSM-7 opt-out (`Reply STOP to opt out`) on recurring and promotional campaigns, and honor `STOP` (plus standard synonyms) and `HELP` automatically with single-segment GSM-7 replies.
- **Origin-bound OTP (WebOTP):** put `@domain #code` on the **very last line** with the bare hostname (no `https://`, port or path), one space, `#` plus the code, and zero trailing lines, punctuation or signatures after it.
- **MMS vs SMS vs WhatsApp templates:** choose SMS for universal reach without data or apps; choose MMS when pairing an image with longer text (up to about 1,600 characters on major US/Canadian API platforms; put headings in the body because MMS subject lines are inconsistent); choose WhatsApp templates for opted-in rich/international threads, keeping Utility templates strictly free of promotional text and never placing a variable at the very start or end of the body. Do not attach SMS GSM-7 or `Reply STOP` footnotes to WhatsApp-only templates.

Load [keywords-otp-and-channels.md](references/keywords-otp-and-channels.md) whenever writing `STOP`/`HELP` replies, WebOTP codes, WhatsApp Business templates, or comparing SMS, MMS and WhatsApp.

## Pressure and missing facts

- If a user asks to fit a ~140-character message containing smart quotes, em-dashes or emojis into 1 segment, explain calmly that the carrier encoding forbids it: deliver a clean 1-segment GSM-7 draft and state the exact UCS-2 segment cost if they keep the special characters.
- If a user asks to drop `STOP` on a promotional blast or lock in an unapproved discount, code or date, refuse that specific change matter-of-factly: keep a concise opt-out line and replace unconfirmed details with bracketed placeholders (`[offer]`, `[code]`, `[end date]`). Do not lecture.
- Never invent a brand name, order ID, ETA, phone number, email, URL, price, promo code or Meta approval guarantee.

## If the request is outside carrier messaging or already works

- If asked to apply GSM-7 caps, segment math or `Reply STOP` to emails, newsletters or in-app UI strings, say plainly that carrier SMS rules do not apply to those surfaces and give the right channel basics concisely without rewriting unrequested assets:
  - **Emails / sequences:** UTF-8 (no GSM-7 cap), mobile-scannable subject line (~35-50 chars starting point) paired with complementary preview text, one goal per email, explicit sequence stop rules, and a plain unsubscribe link/header (never `Reply STOP`).
  - **In-app toasts / notices:** brief scannable confirmation (160 chars is far too long for a save toast), no opt-out keyword, polite accessible announcement, and fired only after the action succeeds.
  - Ask briefly whether a separate SMS channel is also planned before offering carrier rules.
- If a supplied SMS already fits cleanly inside one intended segment with clear sender identity, branded link, accurate facts and valid syntax, say so and change at most a word.

## Output

Lead with the requested message(s) first, clean and ready to paste, with one verified count line beneath each SMS (encoding type, exact septets or UTF-16 code units, segment count). For critiques, quote the offending characters or phrases, show exact before/after segment math (including the concatenation cap), flag copy ambiguities that hurt trust or clarity (such as paid-vs-due totals, fragile relative dates, or run-on links), and provide a corrected message without claiming punctuation fixes that are absent from the rewrite. Add at most two short notes for placeholder budgets, missing facts to confirm, or downstream tooling caveats (such as ensuring no signature is appended after a WebOTP line). Keep internal skill names and execution limits out of the reply.

## Quick checks

- Every SMS count is verified against the exact delivered text (including newlines and extension characters).
- No accidental curly quotes, em-dashes, en-dashes, ellipses, backticks or emojis in a GSM-7 target.
- Sender name appears upfront; no generic public URL shorteners; no invented facts or unapproved offers.
- Promotional/recurring blasts retain a GSM-7 opt-out; `STOP`/`HELP` replies fit 1 GSM-7 segment each.
- WebOTP ends cleanly with `@host #code` on the final line and nothing after it.
- WhatsApp Utility templates contain zero promos and no leading or trailing variables.
- Non-Latin scripts stay intact with honest UCS-2 counts; non-SMS channels are never forced into SMS rules.

## References

- [encoding-and-segments.md](references/encoding-and-segments.md): load for exact 3GPP TS 23.038 payload math, the 10 two-septet extension characters, silent UCS-2 triggers, manual chunk-counting method, placeholder budgets and non-Latin script handling.
- [keywords-otp-and-channels.md](references/keywords-otp-and-channels.md): load for `STOP`/`HELP` keyword replies, WebOTP autofill formatting, WhatsApp Business Utility vs Marketing rules, MMS limits and SMS/MMS/WhatsApp channel selection.
