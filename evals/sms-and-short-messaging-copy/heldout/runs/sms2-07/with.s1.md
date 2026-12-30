```text
Bramble Goods: €25 starter kit - ends tonight! Claim yours: https://bramblegoods.example/kit
Reply STOP to opt out
```
`115/160 septets | GSM-7 | 1 segment` *(114 visible characters including 1 LF newline, plus 1 escape septet for `€`; 45 septets of headroom — 116/160 if your gateway emits CRLF `\r\n`)*

### Before / after segment math

| Version | Visible chars | Payload count | Encoding | Segments |
|---|---:|---:|---|---|
| Original (as pasted) | 97 | 97 UTF-16 code units | UCS-2 | **2 segments** (67 + 30; cap is 70 single / 134 for 2 parts) |
| Original (encoding fix only: `’` -> `'`, `–` -> `-`) | 97 | 98 septets (+1 for `€`) | GSM-7 | **1 segment** (98/160) |
| Rewrite (above) | 114 | 115 septets (+1 for `€`) | GSM-7 | **1 segment** (115/160) |

Why it splits into 2 segments: every standard SMS segment holds **140 bytes (1,120 bits)**. Once a single character outside GSM-7 forces **UCS-2** (16 bits per BMP character), the single-segment limit drops from **160 septets** to **70 UTF-16 code units**. Crossing 70 triggers concatenation, which reserves **6 bytes (3 code units)** per part for the User Data Header (UDH) and lowers **every** segment to **67 code units** (2 UCS-2 segments cap at **134 code units**; 3 at 201). By contrast, GSM-7 stays at 160 septets for 1 segment and only shrinks to **153 septets** per part (7-septet UDH) at 161+ septets (2 segments cap at **306**).

### Bugs found in the original text

**Encoding**
- **Curly apostrophe `’` (`U+2019`)** in `Don’t` — outside GSM-7, forces the **entire** SMS into UCS-2. *(The rewrite removes it by dropping the `"Don’t miss our"` filler; if you keep that phrasing, swap `’` for straight ASCII `'`.)*
- **En-dash `–` (`U+2013`)** in `kit – ends` — also outside GSM-7, so fixing `’` alone would still bill as UCS-2. *(Replaced with plain ASCII hyphen `-` in the rewrite.)*
- **Euro sign `€` (`U+20AC`)** in `€25` — valid in the **GSM-7 extension table** (does **not** trigger UCS-2), but uses an escape byte (`0x1B`) and counts as **2 septets** once back in GSM-7 (it counts as 1 UTF-16 code unit while in UCS-2). Kept intact in the rewrite and counted as 2 septets.

**Billing**
- **Character count discrepancy (97, not 124):** The quoted message contains **97 visible characters (97 UTF-16 code units)**, not 124. Either way it bills as 2 UCS-2 segments (both 97 and 124 fall in 71–134), but if your gateway genuinely sees 124 characters, check for **27 extra characters** being appended automatically at send time.

**Identity and link trust**
- **Missing sender name upfront:** Opens with `Don’t miss...` and omits **Bramble Goods**. Alphanumeric sender IDs are often stripped or rewritten on long-code and international routes, so lock-screen recognition depends on leading with the brand name. Leading with `Bramble Goods: €25 starter kit - ends to` puts the brand, price, and offer inside the first ~40 characters.
- **Generic public shortener (`tinyurl.com/y8k4p2n`):** Public shorteners hide the destination domain and are frequently flagged or filtered as phishing/spam by carriers. Replaced with your branded link `bramblegoods.example/kit`.
- **Missing `https://` scheme:** Bare domains are not reliably turned into clickable links on every SMS client. Headroom allows `https://` (+8 septets), so the rewrite includes `https://bramblegoods.example/kit`.

**Formatting and clarity**
- **Link runs into opt-out (`tinyurl.com/y8k4p2nReply`):** Missing separator merges `Reply` into the URL path, breaking the link and obscuring the opt-out instruction. Separated with a newline (`\n`) and kept free of trailing punctuation touching `kit`.
- **Non-standard opt-out phrasing (`Reply STOP to quit`):** `STOP` itself works, but `Reply STOP to opt out` is clearer and more standard.
- **Fragile relative deadline (`ends tonight!`):** If delivery queues lag or recipients span time zones, `"tonight"` can read as expired or misleading. Kept as supplied since no exact date or cutoff was provided — consider substituting a concrete end date/time with time zone if sends are not instant.

### Notes before sending

1. **Check auto-appended text and link parameters:** Because the pasted text is 97 characters rather than 124, verify whether your gateway injects a suffix, footer, or tracking parameters (`?utm_...`); if it adds any, keep the combined length within the **45 remaining septets** (44 if CRLF is used) and avoid duplicating `Reply STOP`.
2. **Gateway keyword handling:** Ensure `STOP` plus standard synonyms (`QUIT`, `CANCEL`, `END`, `UNSUBSCRIBE`) and `HELP`/`INFO` automatically trigger 1-segment GSM-7 replies (and confirm your program's consent and carrier requirements with counsel if needed, as rules vary by jurisdiction).
