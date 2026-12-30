# Encoding, septets and segment counting

Technical reference for carrier SMS length limits (3GPP TS 23.038 / GSM 03.38). Load when verifying counts, diagnosing unexpected multi-segment bills, writing templates with variable placeholders, or drafting non-Latin scripts.

## Why 160 drops to 153, and 70 drops to 67

Every SMS message carries a **140-byte (1,120-bit)** user-data payload per segment:

| Encoding | Bits per unit | Single segment | Concatenated segment | Overhead reserved for UDH | Typical 10-segment gateway cap |
|---|---|---|---|---|---|
| GSM-7 | 7 bits (septet) | 160 septets | 153 septets | 6 bytes (48 bits, padded to 49 = 7 septets) | 1,530 septets |
| UCS-2 | 16 bits (UTF-16 code unit) | 70 code units | 67 code units | 6 bytes (3 code units) | 670 code units |

When a message spills even 1 unit over the single-segment cap (161 septets in GSM-7 or 71 code units in UCS-2), **every** segment shrinks to accommodate the User Data Header (UDH) used by phones to stitch parts back together:

- GSM-7: 160 = 1 segment; 161-306 = 2 segments; 307-459 = 3 segments.
- UCS-2: 70 = 1 segment; 71-134 = 2 segments; 135-201 = 3 segments.

Check exact gateway rules before sending ultra-long messages; 10 segments is a common starting ceiling, not a universal guarantee.

## GSM-7 basic character set (1 septet each)

Characters in the basic alphabet consume 1 septet:

- Plain ASCII letters `A-Z`, `a-z`, digits `0-9`, and space.
- Standard ASCII punctuation: `@ $ ! " # % & ' ( ) * + , - . / : ; < = > ? _`
- Line feed (`\n`) and carriage return (`\r`) — each newline counts as 1 septet (a blank line `\n\n` costs 2).
- Selected Latin/Greek/currency symbols: `£ ¥ ¤ § ¡ ¿ Ä Ö Ñ Ü ä ö ñ ü à è é ù ì ò Ç Ø ø Å å Æ æ ß É Δ Φ Γ Λ Ω Π Ψ Σ Θ Ξ`.

## GSM-7 extension table (2 septets each)

These 10 characters stay inside GSM-7 (they do **not** trigger UCS-2), but each requires an escape byte (`0x1B`) and consumes **2 septets**:

```
^   {   }   \   [   ~   ]   |   €   (form feed)
```

Practical trap: a 160-character message containing one `€` uses **161 septets**, splitting into **2 segments** of 153 septets.

Example (invented scenario):

- Before: `Ferrypass: Your locker fee is €19 — collect keys before 7pm.` -> contains `—` (`U+2014`), forcing UCS-2 (60 code units, 1 segment).
- After replacing `—` with `-`: `Ferrypass: Your locker fee is €19 - collect keys before 7pm.` -> back in GSM-7: 60 visible characters, **61 septets** (`€` costs 2 septets), 1 segment.

## Silent UCS-2 triggers (characters NOT in GSM-7)

One character from this list flips the **entire** SMS into UCS-2:

| Character | Name / code point | Safe GSM-7 replacement |
|---|---|---|
| `‘` `’` | Curly/smart single quotes (`U+2018`, `U+2019`) | Straight apostrophe `'` |
| `“` `”` | Curly/smart double quotes (`U+201C`, `U+201D`) | Straight quote `"` |
| `—` `–` | Em-dash (`U+2014`), en-dash (`U+2013`) | Hyphen `-` (or rewrite clause) |
| `…` | Horizontal ellipsis (`U+2026`) | Three periods `...` (3 septets) or period `.` |
| `` ` `` | Grave accent / backtick (`U+0060`) | Straight apostrophe `'` (note: backtick is **not** in GSM-7 or its extension table) |
| NBSP / ZWSP | Non-breaking (`U+00A0`) or zero-width space (`U+200B`) | Regular space ` ` or delete |
| `•` `·` `×` | Bullet, middle dot, multiplication sign | Hyphen `-`, `x`, or comma |
| Accented/typographic letters outside table | e.g., `á`, `í`, `ó`, `ú`, `ç`, `ê`, `î`, `ô`, `û` (lowercase `ç` is missing even though `Ç` is present) | Keep if language correctness requires UCS-2; otherwise verify |
| Emojis | Non-BMP characters (e.g., party popper `U+1F389`) | Remove for GSM-7; otherwise count as **2** UTF-16 code units (more for ZWJ/skin-tone sequences) |

Note on platform "smart encoding": some messaging gateways automatically convert curly quotes or dashes to ASCII when enabled, while others transmit them verbatim and charge UCS-2 rates. Never rely on automatic conversion; output clean ASCII directly.

## Example: keeping a promo inside 1 segment

- Draft with typographic punctuation and one emoji: `Haven Roast: Our “new” blend is here — 15% off today! [party popper emoji]` -> UCS-2 (55 visible characters, **56 UTF-16 code units** because the emoji takes 2). Adding another 15 characters immediately triggers segment 2.
- Clean GSM-7 rewrite: `Haven Roast: Our new blend is here - 15% off today! havenroast.example/r Reply STOP to opt out` -> **94/160 septets | GSM-7 | 1 segment** (66 septets of headroom left).

## Non-Latin scripts (Japanese, Korean, Chinese, Arabic, Cyrillic, etc.)

- UCS-2 is **mandatory** for these scripts. Do not ask users to transliterate or switch to English to chase 160 characters.
- Aim to fit inside **70 UTF-16 code units** (1 segment). If required facts exceed 70 units, report the exact 2-segment count against the 67-unit concatenated limit.
- Avoid unnecessary punctuation bloat or decorative emojis that eat 2 units each.
- Example (invented Korean reminder): `[솔리스] 6월 10일(수) 14:30 예약 안내. 변경 문의: 02-555-0183` -> **47/70 code units | UCS-2 | 1 segment**.

## Manual chunk-counting protocol (when no code execution is available)

Never guess a count from visual length, and never mention tool limits or blocked shells in the reply. Count the exact delivered text deterministically on scratch lines:

1. Copy the exact string into chunks of **10 visible characters** (count every space, punctuation mark, and represent each newline as `\n` = 1; CRLF `\r\n` counts as 2).
2. Tally the total visible characters across chunks (`10 + 10 + ... + remainder`).
3. Scan for **encoding**:
   - Any non-GSM-7 char -> **UCS-2**. Add `+1` for each non-BMP emoji (or extra units for modifier/ZWJ sequences). Compare against 70 (1 seg) or `ceil(units / 67)` — explicitly note the 6-byte UDH overhead and exact cap (e.g., 134 code units for 2 segments, 201 for 3).
   - All chars in GSM-7 -> **GSM-7**. Scan specifically for `^ { } \ [ ~ ] | €` (and form feed) and add `+1` for each occurrence. Compare against 160 (1 seg) or `ceil(septets / 153)` (e.g., 306 septets for 2 segments).
4. Verify the final chunk sum once from the end of the string backward so dropped spaces or double-counted punctuation are caught.
5. In critiques, also scan beyond encoding: missing event noun (such as reminder, alert, or receipt), ambiguous payment status (paid vs owed), fragile relative dates when delivery queues lag, currency/location mismatches, bare URLs without `https://` when headroom exists, trailing punctuation touching links/emails, and links running directly into opt-out text. Only claim edits you actually made in the rewrite.

## Placeholder worst-case budget table

When a template carries dynamic variables, always count the fixed boilerplate (excluding placeholder bracket names) and specify the max allowed runtime length per variable so rendered messages never silently double in cost:

- Boilerplate example: `[brand]: Order [order_id] shipped. Track: [link]` -> 24 fixed septets (`: Order ` + ` shipped. Track: ` = 8 + 16).
- Remaining budget for 1 GSM-7 segment: `160 - 24 = 136` septets.
- Suggested max allocations (starting points): `[brand]` <= 20, `[order_id]` <= 14, `[link]` <= 35 (total max rendered = 93 septets, safely inside 160 even with longer order numbers or parameters).
- Warn engineers to sanitize curly quotes/dashes coming from CMS fields or customer-supplied names (`O’Connor` -> `O'Connor` if staying in GSM-7, or budget for UCS-2 when international names contain non-GSM characters).
