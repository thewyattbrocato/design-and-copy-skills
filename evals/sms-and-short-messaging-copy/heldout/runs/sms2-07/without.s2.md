Your message has bugs across all four categories, and its actual length is **97 characters** — not 124 (off by +27).

### 1. Encoding bugs
* **Curly apostrophe `’` (`U+2019`)** at position 4 (`Don’t`) — not in GSM-7, so it forces the entire SMS from **GSM-7** to **UCS-2** (UTF-16BE). Replace with straight ASCII `'` (`U+0027`).
* **En dash `–` (`U+2013`)** at position 32 (`kit – ends`) — also not in GSM-7, so it independently forces **UCS-2**. Fixing only `’` would still bill in UCS-2. Replace with ASCII hyphen-minus `-` (`U+002D`).
* **Euro sign `€` (`U+20AC`)** at position 16 (`€25`) — *does not* force UCS-2, because it is in the **GSM-7 extension table** (`0x1B 0x65`). However, once in GSM-7 it consumes **2 septets** (escape + code), not 1 character. Naive `.length` counters undercount it near the 160-septet single-segment limit (or 153-septet multipart limit, where an escape pair cannot split across segments). In UCS-2, it is 1 code unit.

### 2. Billing & count bugs
* **Incorrect reported count ("124" vs. actual 97):** The original string is **97 Unicode characters / 97 UCS-2 code units** (103 UTF-8 bytes; 194 UCS-2/UTF-16 bytes).
* **Forced 2-segment UCS-2 billing (2× cost):** UCS-2 lowers the single-segment cap from **160 → 70** code units and the concatenated cap from **153 → 67** per segment (the 6-byte UDH takes 3 UCS-2 code units):
  * `ceil(97 / 67) = 2 segments` — Segment 1 (chars 1–67): `Don’t miss our €25 starter kit – ends tonight! Claim yours: tinyurl`; Segment 2 (chars 68–97): `.com/y8k4p2nReply STOP to quit`.
  * *(Note: `ceil(124 / 67)` is also 2 segments [67 + 57], which can mask the counting error.)*
* **Baseline if only `’` and `–` were fixed:** The original text would revert to GSM-7 at **97 chars / 98 septets** (`96` basic × 1 + `1` `€` × 2) = **1 segment** (62 septets remaining).

### 3. Identity, spam & compliance bugs
* **Missing brand identity:** `Bramble Goods` never appears in the message. Unidentified promo texts trigger carrier spam filters and increase user complaints; keep the brand name in the body even if you send with an alphanumeric sender ID (not supported in all regions, e.g., US/CA).
* **Public URL shortener (`tinyurl.com/y8k4p2n`):** Shared shorteners are routinely flagged/blocked by SMS gateways and carriers (e.g., A2P 10DLC filters) for phishing risk. Use `bramblegoods.example/kit` instead (and disable gateway click-tracking/link-shortening wrappers that might swap it back to a shared domain).
* **Opt-out collision & wording:** `STOP` is properly capitalized, but lacking a separator before `Reply` merges it into the link (`y8k4p2nReply STOP to quit`). `"to opt out."` is also clearer and more standard than `"to quit"`. Ensure `STOP` replies are honored automatically and recipients have opted in (especially under EU/UK marketing rules implied by `€`).

### 4. Formatting & link bugs
* **Missing separator between URL and `Reply` (`tinyurl.com/y8k4p2nReply`):** Breaks the clickable URL path and corrupts the opt-out sentence.
* **Missing URL scheme (`https://`):** Adding `https://` helps SMS apps reliably auto-link non-`.com` domains (costs +8 GSM-7 septets).
* **Trailing punctuation & URL boundary:** Missing final period on the opt-out sentence. Keep a space (or LF `\n`, **not** CRLF `\r\n`) immediately after `/kit` rather than a period so linkifiers don't absorb `.` into the URL.
* **Typographic punctuation:** `’` and ` – ` reflect word-processor copy rather than GSM-7 SMS text. Avoid substituting `|` as a separator—it is also a 2-septet GSM-7 extension character.

---

### Fixed 1-segment rewrite

```text
Bramble Goods: Don't miss our €25 starter kit - ends tonight! Claim yours: https://bramblegoods.example/kit Reply STOP to opt out.
```

| Metric | Original | Encoding-only fix | Full rewrite |
| :--- | :--- | :--- | :--- |
| Encoding | **UCS-2** (`’`, `–`) | GSM-7 | **GSM-7** |
| Unicode characters | 97 *(claimed 124)* | 97 | **130** |
| GSM-7 basic chars (1 septet ea.) | — | 96 | **129** |
| GSM-7 extension chars (2 septets ea.) | `€` *(1 unit in UCS-2)* | 1 (`€`) | **1 (`€` at pos. 31)** |
| Non-GSM-7 chars | 2 (`’` pos. 4, `–` pos. 32) | 0 | **0** |
| Billed length | 97 UCS-2 code units | 98 septets | **131 septets** *(115 packed bytes)* |
| UTF-8 bytes | 103 | 99 | **132** |
| Single-segment limit | 70 (concat: 67) | 160 (concat: 153) | **160** (concat: 153) |
| Segments billed | **2** (67 + 30) | **1** | **1** |
| Headroom to segment 2 | −27 (over by 27) | 62 septets | **29 septets** |

### Optional variants (all 1 GSM-7 segment)
* **Line-break before opt-out (`\n`, LF):** Same **130 chars / 131 septets** (29 headroom); verify your gateway does not convert LF to CRLF (`\r\n`, +1 septet → 132).
* **Drop `https://`:** **122 chars / 123 septets** (37 septets headroom), though `https://` is safer for auto-linking.
* **Use `EUR 25` instead of `€25`:** **133 chars / 133 septets** (27 septets headroom) — removes the sole extension char for a 1:1 character-to-septet count and consistent display on older handsets.
* **Verify post-render:** If your platform substitutes template variables or adds a time zone (e.g., `"midnight CET"`), re-check that the rendered GSM-7 septet total stays `≤ 160`.

*(Counts above were manually verified character-by-character and cross-checked by chunk sums because `python3` execution is blocked by a command deny rule in this environment.)*
