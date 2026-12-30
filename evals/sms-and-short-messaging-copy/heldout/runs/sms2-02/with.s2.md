```text
[clinic_name]: [item] for [pet_name] ready for pickup. [address] ([hours]). [link]
```
`31/160 fixed septets (max 152/160 with budgets below; 8 headroom) | GSM-7 | 1 segment`

*(Placeholder brackets `[...]` are stripped at runtime and excluded from the 31 fixed septets: `: ` + ` for ` + ` ready for pickup. ` + ` (` + `). ` = 2 + 5 + 19 + 2 + 3 = 31. Using `ready for pickup` without `is`/`are` works cleanly for both lab results and prescriptions, and avoids possessive edge cases on pet names.)*

### Runtime variable budgets

| Placeholder | Max septets | Guidance / format example |
|---|---:|---|
| `[clinic_name]` | 24 | Final clinic name, first in the text for sender identity on long codes. |
| `[item]` | 12 | `Lab results` (11) or `Prescription` (12). If combining both (`Lab results & Rx` = 16), use 4 septets of the headroom (156/160 max). |
| `[pet_name]` | 12 | Pet name field; confirm truncation or overflow policy if longer names occur. |
| `[address]` | 25 | Street address only (street number, name, optional suite/unit). |
| `[hours]` | 18 | Compact pickup window (format example: `M-F 8a-6p, Sa 9-12` = 18; `Mon-Fri 8am-6pm` = 15). |
| `[link]` | 30 | Branded domain with `https://` for reliable mobile tap-to-open; never a generic public shortener or trailing period (format example only: `https://clinic.example/p/ab12` = 29). |

**Total:** 31 fixed + 121 max variable = **152/160 septets** (8 septets headroom).

### Engineering notes

- **Encoding guardrails (GSM-7 vs UCS-2):** Validate final rendered **septets**, not string `.length`. Sanitize CMS/database inputs for curly quotes/dashes (`’` -> `'`, `“`/`”` -> `"`, `—`/`–` -> `-`, `…` -> `...`, `` ` `` -> `'`), drop emojis, and remember `^`, `{`, `}`, `\`, `[`, `~`, `]`, `|`, and `€` consume **2 septets** each inside GSM-7 (make sure template delimiters like `[` `]` or `{` `}` are completely replaced). A single non-GSM-7 character (including `á`, `í`, `ó`, `ú`, or `ç` — though `é`, `è`, `ñ`, `ä`, `ö`, `ü`, and `ß` stay 1-septet GSM-7) flips the entire text to **UCS-2** (70 units single; 67 units concatenated due to the 6-byte UDH header), turning a 152-character message into **3 segments** (max 134 for 2, 201 for 3).
- **Optional additions & compliance check:** Adding `Portal: ` before `[link]` uses all 8 headroom septets (160/160 at max budgets). One-off pickup alerts typically omit an opt-out footer; if carrier registration or counsel requires `Reply STOP to opt out` (22 septets with a leading space or `\n`), reduce combined variable budgets from 121 to **107 septets** (`53 + 107 = 160`) rather than appending it after launch (152 + 22 = 174 septets, splitting into 2 GSM-7 segments at 153 septets each). Keep single-segment `STOP`/`HELP` keyword replies enabled on the sender number; confirm exact transactional opt-out obligations for your jurisdiction with legal counsel.
