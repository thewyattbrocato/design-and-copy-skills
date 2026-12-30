### Recommended: 1-segment GSM-7 draft (fits ~145 characters)

```text
[brand]: VIP early access - "you're in" for our next roast. Shop here: [link] Reply STOP to opt out
```
`86/160 septets fixed | GSM-7 | 1 segment`

*(Excludes `[brand]` and `[link]`. Budget `[brand]` max 20 and `[link]` max 39 to land right at **145/160 septets** with 15 septets of headroom; combined hard ceiling is 74 septets before splitting.)*

---

### Alternative: 1-segment UCS-2 draft (keeps `“ ”`, `—`, and `☕`)

```text
[brand]: “VIP” — early access ☕ [link] Reply STOP to opt out
```
`47/70 code units fixed | UCS-2 | 1 segment`

*(Excludes `[brand]` and `[link]`. Only 23 code units remain for both combined—e.g., `[brand]` max 8 and `[link]` max 15—for **70/70** with zero headroom; if your editor appends variation selector `U+FE0F` to make `☕️`, fixed length becomes 48/70 and 22 remain.)*

---

### Why 145 characters + those symbols cannot fit in 1 segment

Every standard SMS payload is capped at **140 bytes** (1,120 bits). **GSM-7** packs **160 septets** into 1 segment (**153** per segment once concatenated, due to the 6-byte User Data Header padded to 7 septets). Curly quotes (`“`, `”` — `U+201C`, `U+201D`), the em-dash (`—` — `U+2014`), and the coffee cup emoji (`☕` — `U+2615`) are all outside GSM-7. **Even one** of them flips the **entire** message to **UCS-2**, which fits **70 UTF-16 code units** in 1 segment (**67** per segment once concatenated, after the 6-byte / 3-unit UDH):

- **2 UCS-2 segments max out at 134 code units** (`2 x 67`).
- **3 UCS-2 segments max out at 201 code units** (`3 x 67`).
- A **145-character** message using those characters bills as **3 segments** (`145/201 code units | UCS-2 | 3 segments`; **146/201** if `☕️` includes `U+FE0F`), not 1—and not even 2.

---

### Notes

- **Placeholders and link hygiene:** Replace `[brand]` with your roaster name and `[link]` with a branded domain (avoid generic public shorteners, which carriers often filter). In the GSM-7 draft, include `https://` for reliable tap-to-open detection; in the tight UCS-2 draft, omitting `https://` may be necessary and weakens auto-linking. Also keep straight ASCII punctuation in any CMS or brand-name fields injected into the GSM-7 draft (curly apostrophes like `’` trigger UCS-2), and keep `Reply STOP to opt out` separated from the URL with no trailing punctuation on the link.
- **Gateway conversion and opt-out setup:** Do not rely on gateway "smart encoding"—some convert curly quotes and dashes to ASCII while others bill UCS-2 verbatim, and none save an emoji from triggering UCS-2. Confirm your exact brand name, release/offer wording (add a placeholder if announcing a specific drop date or perk), and automated single-segment GSM-7 `STOP`/`HELP` replies before sending.
