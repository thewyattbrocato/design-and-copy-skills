```text
Bramble Goods: €25 starter kit - ends tonight! Don't miss out: https://bramblegoods.example/kit Reply STOP to opt out
```
`118/160 septets | GSM-7 | 1 segment`

### Bugs found in the original draft

Original quoted text (excluding the surrounding quotation marks):
`Don’t miss our €25 starter kit – ends tonight! Claim yours: tinyurl.com/y8k4p2nReply STOP to quit`
`97/134 code units | UCS-2 | 2 segments`

1. **Encoding — two silent UCS-2 triggers (and one 2-septet extension char)**
   - `’` in `Don’t` (`U+2019`, curly apostrophe): outside GSM-7; forces the **entire** message into 16-bit UCS-2. Replaced with straight ASCII `'`.
   - `–` (`U+2013`, en-dash): also outside GSM-7 and independently forces UCS-2, so fixing only one of the two would still leave the text in UCS-2. Replaced with straight ASCII `-`.
   - `€` in `€25` (`U+20AC`, euro sign): does **not** trigger UCS-2. It lives in the GSM-7 extension table and requires an escape byte (`0x1B`), so it costs **2 septets** instead of 1 once the text is back in GSM-7. Kept as `€25` and counted accordingly.

2. **Billing & segment math (plus count mismatch)**
   - **Length mismatch:** The quoted string is **97 visible characters (97 UTF-16 code units)**, not 124.
   - **Why it billed as 2 segments:** Every SMS payload holds 140 bytes (1,120 bits).
     - In **UCS-2**, 1 segment holds **70** code units. Once a message reaches 71, a 6-byte (3-code-unit) User Data Header (UDH) is added to every part, dropping the limit to **67 code units per segment** (2 segments cap at **134**). At 97 code units, the draft splits into 2 parts (**67 + 30**). Even if it were 124 code units, it would still fall in the 71–134 two-segment range.
     - In **GSM-7**, 1 segment holds **160** septets (dropping to **153** per concatenated segment after the 6-byte UDH, padded to 49 bits = 7 septets; 2 segments cap at **306**).
   - **Before/after math:**
     - Original draft: `97/134 code units | UCS-2 | 2 segments` (67 + 30).
     - Original with only `’` → `'` and `–` → `-`: `98/160 septets | GSM-7 | 1 segment` (97 chars + 1 escape septet for `€`), still broken on identity, link, and spacing.
     - Rewrite above: **117 visible characters + 1 escape septet (`€`) = `118/160 septets | GSM-7 | 1 segment`** (42 septets of headroom).

3. **Identity & link reputation**
   - **Missing sender name:** `Bramble Goods` never appears in the draft. Because long codes and international routes often omit or rewrite alphanumeric sender IDs, the brand needs to appear upfront. Putting `Bramble Goods: €25 starter kit - ends to` in the first 40 characters keeps the brand, price, and core offer visible in most lock-screen previews (previously, `Don’t miss our €25 starter kit` hid who sent it).
   - **Generic public shortener:** `tinyurl.com/y8k4p2n` obscures the destination domain and is commonly flagged by carrier spam filters. Replaced with your branded link `https://bramblegoods.example/kit` — adding `https://` improves mobile tap-to-open detection with plenty of room to spare.

4. **Formatting & opt-out clarity**
   - **Run-on link and opt-out:** `tinyurl.com/y8k4p2nReply` has no space or newline between the URL and `Reply`, which breaks tap-to-open link parsing (merging `Reply` into the URL path) and obscures the opt-out keyword. The rewrite puts a single space before `Reply STOP to opt out` and keeps trailing punctuation off the URL.
   - **Opt-out phrasing:** `Reply STOP to quit` retains the keyword (good — never drop it from a promo), though `Reply STOP to opt out` is clearer and avoids implying `QUIT` is the primary keyword.

### Notes
- **Timing & link check:** `"ends tonight"` is a fragile relative deadline if carrier queues lag or recipients span time zones — swap in a specific date/time (and time zone) if delivery timing isn't tightly controlled. Also verify `https://bramblegoods.example/kit` resolves over HTTPS; if it is HTTP-only or redirects unexpectedly, update it before sending.
- **Gateway handling:** Don't rely on gateway "smart encoding" to auto-convert curly quotes or dashes — send clean ASCII directly. Ensure your program honors `STOP` and standard synonyms (`QUIT`, `CANCEL`, `END`, `UNSUBSCRIBE`) case-insensitively with a single-segment GSM-7 confirmation (plus `HELP` replies). Because SMS consent and opt-out mandates vary by jurisdiction, consult qualified legal counsel for formal compliance requirements.
