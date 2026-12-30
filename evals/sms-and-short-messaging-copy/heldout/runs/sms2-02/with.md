```text
[clinic]: [item] for [pet_name] ready for pickup at [address] ([hours]).
[link]
```
`33/160 fixed septets (156/160 max with budgets below) | GSM-7 | 1 segment`

**1. Placeholder budgets (rendered values, excluding `[...]` delimiters)**

| Placeholder | Max septets | Format / example |
|---|---|---|
| `[clinic]` | 24 | Final clinic name (placed first for lock-screen trust) |
| `[item]` | 12 | Enum: `Lab results` (11) or `Prescription` (12); avoids `is`/`are` bugs |
| `[pet_name]` | 12 | Fallback if blank: `your pet` (8) |
| `[address]` | 25 | Street address only (e.g., `1234 Main St, Ste 200` = 21) |
| `[hours]` | 18 | Compact range with ASCII `-` (e.g., `Mon-Fri 8am-6pm` = 15; `M-F 8a-6p, Sa 9-1` = 17) |
| `[link]` | 32 | Branded domain incl. `https://` (8 chars), e.g., `https://clinic.example/p/ab12` (29) |

- **Total:** 33 fixed + 123 variable max = **156/160 septets** (4 septets headroom).
- **Optional tweaks:** Hardcoding `Lab results/Rx` (14) instead of `[item]` (max 12) shifts fixed boilerplate to 47 and max rendered to **158/160**. Adding `Portal: ` (8) before `[link]` pushes the max to **164/160** (2 segments at 153 septets/part), so trim at least 4–8 septets from the budgets if you add it. Dropping `https://` saves 8 septets but reduces reliable mobile tap-to-open linking.

**2. Engineering caveats**

- **Count rendered septets, not string length:** Use LF (`\n`, 1 septet) rather than CRLF (`\r\n`, 2 septets). Characters in the GSM-7 extension set (`^`, `{`, `}`, `\`, `[`, `~`, `]`, `|`, `€`, form feed) cost **2 septets** each; guard against unreplaced `[` or `]` leaking into sends. Keep trailing punctuation off `[link]`, and use a branded domain rather than a generic public shortener (which carriers often filter).
- **Sanitize punctuation, not real names/scripts:** Normalize CMS smart punctuation before send (`‘ ’` → `'`, `“ ”` → `"`, `– —` → `-`, `…` → `...`, NBSP → space, strip `` ` `` and emojis). A single non-GSM-7 character—including `á`, `í`, `ó`, `ú`, lowercase `ç`, `ê`, `î`, `ô`, `û`, emojis (2+ UTF-16 code units), or non-Latin scripts—flips the entire SMS to **UCS-2** (**70** code units for 1 segment; **67**/segment concatenated, 134 max for 2 segments due to the 6-byte UDH). Do not strip genuine client accents or non-Latin names to hit 160 septets; budget/route those sends as UCS-2.
- **Keywords & legal check:** Wire automatic `STOP` (plus `CANCEL`, `END`, `QUIT`, `UNSUBSCRIBE`) and `HELP` handling with single-segment GSM-7 replies on the sending number. Because messaging rules vary by jurisdiction, confirm with counsel whether transactional pickup alerts require an inline opt-out; appending `\nReply STOP to opt out` adds **22 septets** (pushing this max to **178/160**, 2 segments of 153 septets, unless you cut 18+ septets from the variable budgets).
