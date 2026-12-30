A 145-character SMS containing curly quotation marks (`“` `”`), an em-dash (`—`), and a coffee cup emoji (`☕`) cannot fit in 1 SMS segment — at 145 UTF-16 code units it splits into **3 segments** (billed **3×**, not 1× or 2×).

Below are three options depending on whether you prioritize **1-segment billing** or **the Unicode styling**.

### 1. Recommended: 1-segment GSM-7 (plain ASCII punctuation, no emoji)

```text
[brand]: VIP early access - our "[release]" roast is live. Shop: [link]
Reply STOP to opt out
```
`71 fixed septets (up to 145/160 with budgets) | GSM-7 | 1 segment`

### 2. Short 1-segment UCS-2 (keeps curly quotes, em-dash, and ☕)

```text
[brand]: VIP “early access” — [link] ☕
Reply STOP to opt out
```
`47 fixed code units (up to 68/70 with budgets) | UCS-2 | 1 segment`

### 3. Full 145-unit UCS-2 (if you keep both the length and the special characters)

```text
[brand]: VIP “early access” — our [release] roast is live. Shop: [link] ☕
Reply STOP to opt out
```
`73 fixed code units (up to 145/201 with budgets; 67/part) | UCS-2 | 3 segments`

---

### Why 145 characters with those characters bills 3×

Every standard SMS segment carries **140 bytes (1,120 bits)** of payload:

- **GSM-7 (7-bit):** **160** septets for 1 segment, or **153** septets per segment once concatenated (6 bytes / 7 septets reserved per part for the User Data Header).
- **UCS-2 (16-bit UTF-16):** **70** code units for 1 segment, or **67** code units per segment once concatenated (6 bytes / 3 code units reserved per part for the header).

The switch is **all-or-nothing**: a single character outside GSM-7 flips the entire message into UCS-2. Curly quotes (`U+201C`, `U+201D`), em-dash (`U+2014`), and `☕` (`U+2615`, 1 UTF-16 code unit in the Basic Multilingual Plane) all trigger UCS-2. In UCS-2, 1 segment caps at 70 code units, 2 segments cap at 134 (`2 × 67`), and 3 segments cover 135–201 (`3 × 67`) — so a 145-unit message bills as **3 segments** (and anything from 71–134 units bills as 2).

### Notes

- **Placeholder budgets (replace before sending — `[` and `]` count as 2 septets each in GSM-7):**
  - *Option 1 (GSM-7, max 145/160):* `[brand]` max **18**, `[release]` max **22**, `[link]` max **34** (fits a branded `https://` URL; avoid generic public shorteners). Leave 15 septets of headroom below 160, and sanitize CMS inputs so curly apostrophes/dashes (e.g., `O’Connor`) or emojis don't flip the draft to UCS-2. Don't rely on gateway "smart encoding" to convert them automatically.
  - *Option 2 (UCS-2, max 68/70):* `[brand]` max **7**, `[link]` max **14** — tight enough that you'll likely need to omit `https://` (which can reduce reliable tap-to-open detection on some phones). Keep `☕` as plain `U+2615`; adding the emoji variation selector (`U+FE0F`) adds 1 code unit, and reaching 71 units spills into 2 segments.
  - *Option 3 (UCS-2, max 145/201):* `[brand]` max **18**, `[release]` max **20**, `[link]` max **34** — still **3 segments** at full budget (or 2 segments if the rendered total stays between 71 and 134).
- **Details to confirm & opt-out handling:** Supply your actual brand name, roast/release name, and branded URL (no discount, code, or deadline was added since none was provided). Keep `Reply STOP to opt out` on its own line and make sure `STOP` (and standard synonyms) plus `HELP` automatically return single-segment GSM-7 replies.
