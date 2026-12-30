### Fixed 1-segment SMS

```text
Bramble Goods: €25 starter kit ends tonight! Claim yours: https://bramblegoods.example/kit Reply STOP to opt out
```
`113/160 septets | GSM-7 | 1 segment` (112 visible characters + 1 extra septet for `€`; 47 septets of headroom)

---

### Audit: every bug in the original

Original text:
`Don’t miss our €25 starter kit – ends tonight! Claim yours: tinyurl.com/y8k4p2nReply STOP to quit`

1. **Length miscount (billing):** The original is **97 visible characters**, not 124 (all BMP, so 97 UTF-16 code units in UCS-2).
2. **Silent UCS-2 triggers (encoding & billing):**
   - `’` in `Don’t` (`U+2019`, curly apostrophe) is outside GSM-7.
   - `–` in `– ends tonight!` (`U+2013`, en-dash) is outside GSM-7.
   - Because encoding is all-or-nothing, either character alone switches the entire message from 7-bit GSM-7 to 16-bit UCS-2. (Do not rely on gateway "smart encoding" auto-conversion; send clean ASCII.)
3. **Hidden 2-septet billing trap (`€`):** `€` (`U+20AC`) does **not** trigger UCS-2. It sits in the GSM-7 **extension table** (along with `^`, `{`, `}`, `\`, `[`, `~`, `]`, `|`, and form feed), requiring an escape byte (`0x1B`) and costing **2 septets** in GSM-7 (versus 1 UTF-16 code unit in UCS-2). It does not split this message, but a 160-character GSM-7 text with one `€` becomes 161 septets and bills as 2 segments of 153.
4. **Missing sender identity:** `Bramble Goods` is absent. Long codes and international routes often omit or rewrite alphanumeric sender IDs, so lock-screen trust depends on naming the brand in the opening words. Leading with `Bramble Goods: €25 starter kit ends toni...` keeps the brand, price, and offer inside the first 40 characters.
5. **Spam-flagged shortener & bare domain (link trust):** `tinyurl.com/y8k4p2n` is a generic public shortener that carriers filter for phishing risk and hides your destination. Replaced with `https://bramblegoods.example/kit` (adding `https://` improves tap-to-open detection across mobile clients).
6. **Run-on link and opt-out (formatting):** `tinyurl.com/y8k4p2nReply` has no space or newline before `Reply STOP to quit`, so mobile link detection merges `Reply` into the URL path and breaks both the link and the visual separation of the opt-out. Separated cleanly with a space and no trailing punctuation on the URL.
7. **Copy & opt-out polish:** The rewrite removes `"Don’t miss our"` and the en-dash clause (`"–"`) rather than replacing them with `'` and `-`, tightening the lock-screen preview and freeing headroom. Opt-out phrasing is kept and standardized to `Reply STOP to opt out` (`STOP` should remain on promotional blasts).

---

### Before / after segment math

Every standard SMS segment holds **140 bytes (1,120 bits)**. Once a message exceeds 1 segment, every part loses **6 bytes** to the User Data Header (UDH):
- **UCS-2 (16-bit):** 70 code units for 1 segment; **67** code units per concatenated segment (6-byte / 3-unit UDH; 2-segment cap = **134** code units).
- **GSM-7 (7-bit):** 160 septets for 1 segment; **153** septets per concatenated segment (6-byte UDH padded to 49 bits = 7 septets; 2-segment cap = **306** septets).

| Version | Visible chars | Encoding | Count | Segments | Breakdown |
|---|---:|---|---|---:|---|
| Original | 97 | UCS-2 | 97 code units | **2** | 67 + 30 (exceeds 70; cap for 2 parts is 134) |
| Encoding-only fix (`’` → `'`, `–` → `-`) | 97 | GSM-7 | 98 septets (`€` = 2) | **1** | 98/160 (62 septets headroom) |
| Fixed rewrite (above) | 112 | GSM-7 | 113 septets (`€` = 2) | **1** | 113/160 (47 septets headroom) |

### Notes before sending

- **Confirm HTTPS & deadline timing:** Verify `https://bramblegoods.example/kit` resolves over HTTPS (dropping `https://` saves 8 septets to `105/160 septets`, at the cost of less consistent tap-to-open linking). Because `"tonight"` can go stale across delayed queues or time zones, swap in a specific end date/time and time zone if needed—47 septets remain.
- **Keyword handling:** Configure automated case-insensitive handling for `STOP` (plus synonyms such as `QUIT`, `CANCEL`, `END`, and `UNSUBSCRIBE`) and `HELP`, each replying in 1 GSM-7 segment.
