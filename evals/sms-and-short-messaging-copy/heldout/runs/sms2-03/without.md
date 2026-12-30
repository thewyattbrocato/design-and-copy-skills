You can’t satisfy all of those constraints at once under SMS encoding rules:

- **145 chars in 1 segment requires GSM-7**, which allows **160 septets** per single segment (**153** per segment if split).
- **Curly quotes (`“ ”`), the em-dash (`—`), and `☕` are all outside GSM-7.** Including even one of them switches the *entire* message to **UCS-2 (UTF-16)**, cutting the limit to **70 UTF-16 code units** for 1 segment (**67** per segment if split).
- That means a 145-character UCS-2 message doesn’t bill as 1 segment — or even 2 (`2 × 67 = 134`). It bills as **3 SMS segments**.

Here are three copy-ready options depending on which constraint you want to keep (`roast.co/vip` is a 12-char placeholder link):

### Option A: 145 chars, 1 GSM-7 segment (lowest cost)
Drops the emoji and replaces curly quotes and the em-dash with GSM-7 straight quotes and `-`:

> VIP early access starts now: our fresh single-origin roast is "bright, nutty, sweet" - small batch ships Friday. Claim your bag via roast.co/vip!

- **Length:** 145 chars / 145 septets (all GSM-7 basic chars — no 2-septet extension chars like `^ { } \ [ ~ ] | €`)
- **Segments:** **1** (leaves 15 septets for a slightly longer URL or ` Reply STOP` — 11 chars)

---

### Option B: 1 UCS-2 segment (keeps `“ ”`, `—`, and `☕`)
Trimmed to stay under 70 UTF-16 code units:

> VIP access ☕ Our roast is “bright & bold” — shop first: roast.co/vip

- **Length:** 68 UTF-16 code units (bare `☕` U+2615 = 1 unit; 69 if your app appends variation selector `U+FE0F` to render `☕️`)
- **Segments:** **1** (fits inside 70 either way, though appending opt-out text will push it to 2 segments)

---

### Option C: Full 145 chars with `“ ”`, `—`, and `☕` (3 segments)
Only use this if you’re willing to pay for 3 segments per recipient:

> VIP early access starts now ☕ Our fresh single-origin roast is “bright, nutty, sweet” — small batch ships Friday. Claim your bag at roast.co/vip!

- **Length:** 145 chars / 145 UTF-16 code units (146 with `U+FE0F`)
- **Segments:** **3** (`ceil(145 / 67) = 3`)

**Practical notes before sending:**
- If your gateway offers **Smart Encoding**, it can convert curly quotes and em-dashes back to GSM-7 equivalents, but it cannot keep `☕` in GSM-7.
- Test the final text (with your real URL and any `STOP` opt-out footer) in your gateway’s segment calculator, since pasting from Google Docs, Slack, or a phone keyboard can re-introduce curly punctuation or `U+FE0F`.
