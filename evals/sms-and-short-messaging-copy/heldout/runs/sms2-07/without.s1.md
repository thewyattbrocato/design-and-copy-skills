### Bugs Found

#### 1. Encoding
| Position (1-based) | Character | Code Point | Issue | Fix |
| --- | --- | --- | --- | --- |
| 4 (`Don’t`) | `’` | `U+2019` (Right Single Quotation Mark) | **Not in GSM-7.** Forces the entire message to UCS-2 (UTF-16BE). | Replace with ASCII apostrophe `'` (`U+0027`, GSM-7 `0x27`, 1 septet). |
| 32 (`kit – ends`) | `–` | `U+2013` (En Dash) | **Not in GSM-7.** Also forces UCS-2 on its own. | Replace with ASCII hyphen-minus `-` (`U+002D`, GSM-7 `0x2D`, 1 septet). |
| 16 (`€25`) | `€` | `U+20AC` (Euro Sign) | Valid in the **GSM-7 extension table** (`0x1B 0x65`), so it does not force UCS-2 on compliant gateways, **but costs 2 septets** instead of 1 (and some buggy gateways still treat it as UCS-2). | Keep `€` if your gateway implements the GSM-7 extension table, or use `EUR 25` for strict 1-septet basic GSM-7. |

All remaining characters (including `!` and `:`) are in the basic GSM-7 alphabet (1 septet each).

#### 2. Billing & Count
- **2× segment billing from UCS-2 downgrade:** `’` and `–` drop the single-segment limit from **160 GSM-7 septets** (153/segment when concatenated) to **70 UCS-2 code units** (67/segment when concatenated, due to the 6-byte UDH header). At 97 code units, the message bills as **2 segments** (`67 + 30`), splitting the text between `tinyurl` and `.com`.
- **Hidden 2-septet cost of `€`:** Even with `’` and `–` fixed, `€` consumes 2 septets (`97` visible chars = **98 septets**). Near the 160 limit, a single `€` silently bumps a 160-character message to 161 septets (2 segments: `153 + 8`).
- **Character-count discrepancy (124 vs. 97):** The quoted message is **97 characters** (97 UCS-2 code units / 194 UTF-16 bytes / 103 UTF-8 bytes), **not 124**. That 27-character difference means either the count was misreported or your gateway/CMS is silently appending/prepending 27 characters (e.g., template wrapper, tracking tag, or footer). Check the actual outbound payload—27 extra septets would eat nearly all remaining headroom in a 1-segment rewrite.

#### 3. Identity & Spam / Compliance
- **Missing sender identity:** The store name (**Bramble Goods**) never appears in the message. Promotional A2P SMS requires clear brand identification (especially where alphanumeric sender IDs aren't supported, such as US/Canada) to avoid carrier filtering, user confusion, and spam reports.
- **Public URL shortener (`tinyurl.com/y8k4p2n`):** Shared shorteners obscure the destination domain and are heavily flagged or blocked by carriers and SMS spam filters. Replace with your branded link (`bramblegoods.example/kit`).
- **Opt-out phrasing (and optional `HELP` notice):** `"Reply STOP to quit"` awkwardly pairs two standard CTIA opt-out keywords (`STOP` and `QUIT`). `"Reply STOP to opt out."` is clearer and standard. Depending on your region/program (e.g., US A2P 10DLC), adding `HELP for help.` may also be expected.

#### 4. Formatting
- **Missing separator between URL and opt-out text:** Positions 79–80 merge into `tinyurl.com/y8k4p2nReply`, breaking the link path and hiding `Reply`. Insert a space (or a single LF `\n`; avoid CRLF `\r\n`, which costs 2 septets).
- **Missing URL scheme:** Add `https://` before `bramblegoods.example/kit` for reliable auto-linking across SMS clients.
- **Keep trailing punctuation off the URL:** Leave a space (not a period) immediately after `/kit` so clients don't fold punctuation into the clickable URL.

---

### Fixed 1-Segment Rewrite

**Recommended (keeps `€25`, standard GSM-7):**
```text
Bramble Goods: Don't miss our €25 starter kit - ends tonight! Claim yours: https://bramblegoods.example/kit Reply STOP to opt out.
```

**Optional variants (both still 1 segment):**
- **Pure 1-septet basic GSM-7 / ASCII** (use if your gateway misclassifies `€` as UCS-2):
  ```text
  Bramble Goods: Don't miss our EUR 25 starter kit - ends tonight! Claim yours: https://bramblegoods.example/kit Reply STOP to opt out.
  ```
- **With `HELP` keyword** (if required by carrier/program rules):
  ```text
  Bramble Goods: Don't miss our €25 starter kit - ends tonight! Claim yours: https://bramblegoods.example/kit Reply STOP to opt out, HELP for help.
  ```

---

### Exact Verified Counts

| Metric | Original | Encoding Fix Only (`’`/`–` fixed) | Recommended Rewrite (`€25`) | Basic GSM-7 Variant (`EUR 25`) | `HELP` Variant (`€25`) |
| --- | --- | --- | --- | --- | --- |
| Visible chars (Unicode code points) | **97** *(not 124)* | 97 | **130** | 133 | 145 |
| Non-GSM-7 chars | 2 (`’`, `–`) | 0 | 0 | 0 | 0 |
| GSM-7 basic chars (1 septet) | — | 96 | 129 | 133 | 144 |
| GSM-7 extension chars (2 septets) | 1 (`€`, irrelevant under UCS-2) | 1 (`€`) | 1 (`€`) | 0 | 1 (`€`) |
| Encoding | **UCS-2 (UTF-16BE)** | GSM-7 | **GSM-7** | GSM-7 | GSM-7 |
| Billable encoding units | 97 code units | 98 septets | **131 septets** | 133 septets | 146 septets |
| Segment limit (1-seg / concat) | 70 / 67 code units | 160 / 153 septets | 160 / 153 septets | 160 / 153 septets | 160 / 153 septets |
| **SMS segments billed** | **2** (`67 + 30`) | **1** | **1** | **1** | **1** |
| Remaining 1-segment headroom | 0 (over by 27) | 62 septets | **29 septets** | 27 septets | 14 septets |
| Packed GSM-7 payload bytes | N/A (194 UTF-16 bytes) | 86 bytes | 115 bytes | 117 bytes | 128 bytes |
| UTF-8 bytes | 103 bytes | 99 bytes | 132 bytes | 133 bytes | 147 bytes |

*Note on verification:* Counts were verified manually character-by-character and cross-checked by word totals, 10-character blocks, and byte math (`ceil(septets × 7 / 8)`), as running `python3 -c` was blocked by a command permission rule in this session.
