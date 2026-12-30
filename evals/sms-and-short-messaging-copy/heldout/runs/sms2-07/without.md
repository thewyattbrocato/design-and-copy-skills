### Every Bug Found

Original text (quoted content only):
`Don’t miss our €25 starter kit – ends tonight! Claim yours: tinyurl.com/y8k4p2nReply STOP to quit`

#### 1. Encoding bugs
- **Curly apostrophe `’` (`U+2019`, char 4) in `Don’t`:** Not in GSM-7. Forces the entire SMS from **GSM-7** into **UCS-2 (UTF-16BE)**. Replace with ASCII `'` (`U+0027`, 1 septet).
- **En dash `–` (`U+2013`, char 32) in `kit – ends`:** Not in GSM-7. Independently forces **UCS-2**, so fixing only `’` will not restore GSM-7. Replace with ASCII `-` (`U+002D`, 1 septet).
- **Euro sign `€` (`U+20AC`, char 16) in `€25`:** Not a UCS-2 trigger, **but** it belongs to the **GSM-7 extension table** (3GPP TS 23.038: escape `0x1B 0x65`), so in GSM-7 it consumes **2 septets** instead of 1 (while consuming only 1 code unit while forced into UCS-2). It also cuts a single-segment message's max character count from 160 to 159 and can break on rare legacy gateways or multi-part boundaries.

#### 2. Billing & length bugs
- **UCS-2 fallback triggers 2-segment billing:**
  - **GSM-7:** 160 septets (1 segment) / 153 septets per segment (concatenated).
  - **UCS-2:** 70 UTF-16 code units (1 segment) / 67 UTF-16 code units per segment (concatenated; 3 code units / 6 bytes used by the UDH header).
  - At **97 UTF-16 code units**, UCS-2 splits into `ceil(97 / 67) = 2` segments (**67 + 30**):
    - Segment 1 (chars 1–67): `Don’t miss our €25 starter kit – ends tonight! Claim yours: tinyurl`
    - Segment 2 (chars 68–97): `.com/y8k4p2nReply STOP to quit` *(also splits mid-URL)*
- **Stated count mismatch (`124` vs. `97`):** The quoted text is **97 characters** (97 Unicode code points, 97 UTF-16 code units / 194 bytes, 103 UTF-8 bytes; 99 if including the outer double quotes) — **27 characters shorter** than 124. *(Note: even at 124 characters, UCS-2 bills `ceil(124 / 67) = 2` segments [67 + 57], whereas GSM-7 fits 124 septets in 1 segment.)* Check whether your gateway or template is silently prepending/appending 27 characters before sending.
- **Hidden GSM-7 extension billing drift:** Replacing only `’` and `–` leaves **97 characters** but **98 GSM-7 septets** (96 basic + 1 `€` × 2). It fits in 1 segment here, but validators counting characters instead of septets miscount by 1.

#### 3. Identity, spam-filter, and compliance bugs
- **Shared public URL shortener (`tinyurl.com/y8k4p2n`):** Public shorteners are commonly flagged as spam/phishing by carriers and discouraged under CTIA messaging guidelines because the domain is shared with abusive senders. Replace with your branded link (`bramblegoods.example/kit`).
- **Missing sender identity (`Bramble Goods`):** The brand name does not appear anywhere in the message. Unidentified promotional SMS messages violate carrier/CTIA identification expectations and increase spam reports.
- **Non-standard opt-out phrasing (`Reply STOP to quit`):** While `STOP` is the required keyword, pairing it with `quit` (another CTIA-recognized opt-out keyword) is redundant and less clear than standard phrasing (`Reply STOP to opt out.`).
- **Ambiguous expiration (`ends tonight!`):** No cutoff time or timezone is given, which can mislead recipients across time zones. *(Optional to add; see headroom below.)*

#### 4. Formatting bugs
- **Missing space between URL and `Reply` (`y8k4p2nReply`):** Auto-linkers treat contiguous non-whitespace characters as part of the URL, turning the link into `tinyurl.com/y8k4p2nReply` (broken link) and mashing two sentences together. Separate with a space — **not** a period directly after the URL, which some parsers absorb into the link.
- **Missing URL scheme (`https://`):** Bare domains (especially non-`.com` or custom TLDs) are not reliably auto-linked by every SMS client. Adding `https://` ensures reliable tap-to-open linkification.
- **Missing terminal punctuation:** No period at the end of the opt-out sentence.

---

### Fixed 1-Segment Rewrites

#### Recommended (keeps `€25`, valid GSM-7 with 1 extension char)
```text
Bramble Goods: Don't miss our €25 starter kit - ends tonight! Claim yours: https://bramblegoods.example/kit Reply STOP to opt out.
```

#### Pure GSM-7 basic alternative (zero extension chars, replaces `€25` with `EUR 25`)
```text
Bramble Goods: Don't miss our EUR 25 starter kit - ends tonight! Claim yours: https://bramblegoods.example/kit Reply STOP to opt out.
```
*(Use this if your gateway mishandles the GSM-7 extension table. Both use `bramblegoods.example/kit` verbatim as provided; swap to your live production domain before sending.)*

---

### Exact Verified Counts

Counts verified character-by-character against 3GPP TS 23.038 (GSM-7 basic and extension tables):

| Metric | Original (as sent) | Original (`’`→`'`, `–`→`-` only) | Recommended Rewrite (`€25`) | Pure GSM-7 Basic (`EUR 25`) |
| --- | ---: | ---: | ---: | ---: |
| Characters (code points) | 97 | 97 | 130 | 133 |
| UTF-16 code units | 97 | 97 | 130 | 133 |
| UTF-8 bytes | 103 | 99 | 132 | 133 |
| Non-GSM-7 chars | 2 (`’`, `–`) | 0 | 0 | 0 |
| GSM-7 basic chars | 94 | 96 | 129 | 133 |
| GSM-7 extension chars (2 septets each) | 1 (`€`, counts as 1 unit in UCS-2) | 1 (`€`) | 1 (`€`) | 0 |
| Encoding used | **UCS-2** | **GSM-7** | **GSM-7** | **GSM-7** |
| Billable length (limit) | 97 units (70 / 67) | 98 septets (160 / 153) | 131 septets (160 / 153) | 133 septets (160 / 153) |
| Packed GSM-7 bytes (140 max) | N/A (194 B UCS-2) | 86 B | 115 B | 117 B |
| Headroom in 1 segment | -27 units (over limit) | 62 septets | **29 septets** | **27 septets** |
| **Billable segments** | **2** (67 + 30) | **1** | **1** | **1** |

- **Headroom check:** Adding a cutoff like ` (11:59 PM CT)` adds 14 septets (145 septets on the recommended rewrite, 147 on the `EUR 25` version) — still 1 segment. If your gateway truly injects 27 extra hidden characters, `131 + 27 = 158` septets (still 1 segment on the `€25` rewrite, assuming pure GSM-7), while `133 + 27 = 160` septets fits right on the limit.
- **Delta check (Original → Recommended):** `97` + `15` (`Bramble Goods: `) + `13` (`tinyurl.com/y8k4p2n` [19] → `https://bramblegoods.example/kit` [32]) + `1` (space before `Reply`) + `4` (`quit` [4] → `opt out.` [8]) = **130 characters** (+1 escape septet for `€` = **131 septets**).
