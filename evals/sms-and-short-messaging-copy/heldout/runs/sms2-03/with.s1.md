A 145-character SMS containing curly quotation marks, an em-dash, and a coffee cup emoji cannot fit inside 1 SMS segment — carrier encoding switches the entire text to **UCS-2**, where 145 UTF-16 code units actually splits into **3 segments** (billed 3×, not 2×).

Here is a clean 1-segment **GSM-7** draft (replacing `“ ”` with `"`, `—` with `-`, and dropping `☕`) alongside the exact **UCS-2** cost if you keep those characters.

### Recommended: 1-segment GSM-7

```text
[Brand]: VIP early access to "[roast]" - shop before public release: [link] Reply STOP to opt out
```
`77/160 fixed septets (excl. placeholders) | GSM-7 | 1 segment`

### If you keep curly quotes, em-dash, and `☕` (UCS-2)

```text
[Brand]: VIP early access to “[roast]” — shop before public release: [link] ☕ Reply STOP to opt out
```
`79/134 fixed code units (excl. placeholders) | UCS-2 | 2 segments`

### Why it splits (boundary math)

Every standard SMS segment holds **140 bytes (1,120 bits)**, and encoding is all-or-nothing:

- **GSM-7 (7-bit):** **160** septets for 1 segment. Past 160, a 6-byte User Data Header (padded to 7 septets) reduces every part to **153** septets (`161–306` = 2 segments; `307–459` = 3 segments).
- **UCS-2 (16-bit UTF-16):** **70** code units for 1 segment. Past 70, the 6-byte UDH (3 code units) reduces every part to **67** code units (`71–134` = 2 segments; `135–201` = 3 segments).
- **Offending characters:** any single one of `“` (`U+201C`), `”` (`U+201D`), `—` (`U+2014`), or `☕` (`U+2615`) flips the whole SMS to UCS-2. Even before filling the placeholders, the UCS-2 boilerplate is already **79** code units (2 segments). Filling 66 units (e.g., 16-char brand + 16-char roast + 34-char link) hits **145/201 code units | UCS-2 | 3 segments**. (If your picker inserts `☕️` with variation selector `U+FE0F`, it adds +1 code unit: 80 fixed / 146 filled, still 3 segments. Non-BMP emojis cost 2 code units each.)

### Notes

- **Placeholder budgets & missing facts:** For the GSM-7 template to stay at **≤145/160 septets** (leaving 15 septets of headroom; max combined variable budget is `160 - 77 = 83` septets), keep **`[Brand]` ≤ 16**, **`[roast]` ≤ 16**, and **`[link]` ≤ 36** septets. Replace brackets before sending (if left literal, `[` and `]` — like `^ { } \ ~ | €` — cost 2 septets each in GSM-7). Confirm your brand name, release name, and branded `https://` URL (avoid generic public shorteners); add any approved offer, code, or end date only within the remaining budget. If you need both stylized characters/imagery and ~145+ characters as one payload in the US/Canada, consider **MMS** (higher per-message rate, up to ~1,600 chars).
- **Opt-out & encoding hygiene:** Keep `Reply STOP to opt out` on promotional sends (separated from `[link]` by a space, with no trailing punctuation on the URL), and ensure `STOP` and `HELP` auto-replies fit inside 1 GSM-7 segment each. Do not rely on gateway "smart encoding" to silently convert curly quotes or dashes to ASCII — send plain ASCII directly and sanitize dynamic fields for UCS-2 triggers (`‘ ’ “ ” — – …`, backticks, non-breaking spaces, emojis, and non-GSM-7 accents).
