You can’t meet all of these constraints at the same time due to how SMS encoding works:

- **1-segment GSM-7 limit:** **160 septets** (standard ASCII-like characters only).
- **1-segment UCS-2 (UTF-16) limit:** **70 UTF-16 code units** — triggered as soon as a message contains **even one** non-GSM-7 character.
- **All three requested characters** — curly quotes (`“` / `”`), the em-dash (`—`), and the coffee cup emoji (`☕`) — are outside GSM-7 and force the entire message into **UCS-2**.
- **Billing catch:** Concatenated UCS-2 messages reserve 3 code units per segment for headers, dropping the limit to **67 code units per segment**. A 145-character UCS-2 SMS therefore splits into **3 segments** (1–67, 68–134, 135–201) — billed **3×**, not 2×.

Here are three exact drafts depending on which constraint you want to keep:

### Option 1 — 1 single SMS segment, keeping all special characters (UCS-2, max 70)
> VIP: “First Light” is live—get early access now ☕ roaster.co/vip

- **Length:** 64 characters / **64 UTF-16 code units** → **1 segment** (6 units of headroom, or 5 if your tool adds `U+FE0F` to turn `☕` into `☕️`).

### Option 2 — 1 single SMS segment, exact 145 characters (GSM-7, max 160)
> VIP early access: Our new "First Light" single-origin roast is live now - claim your bag before the public drop at roaster.co/vip. Roasted today!

- **Length:** 145 characters / **145 GSM-7 septets** → **1 segment** (uses straight quotes `"` and hyphen `-`, no emoji; 15 septets of headroom).

### Option 3 — Exact 145 characters with all special characters (**3 segments**, not 1)
> VIP early access: Our new “First Light” single-origin roast is live now—claim your bag before the public drop at roaster.co/vip. Roasted today! ☕

- **Length:** 145 characters / **145 UTF-16 code units** (146 if `U+FE0F` is added) → **3 UCS-2 segments** (`67 × 2 = 134 < 145 ≤ 201`).

---

### A few practical gateway notes
- **Smart encoding won’t save the emoji:** Gateways with smart encoding (e.g., Twilio) can automatically downgrade curly quotes and em-dashes to `"` and `-` to stay in GSM-7, but `☕` has no GSM-7 equivalent and still forces UCS-2.
- **Emoji code-unit gotcha:** Plain `☕` (`U+2615`) is 1 UTF-16 code unit; pasting `☕️` (with variation selector `U+FE0F`) or newer emojis like `🫘` (`U+1FAD8`) costs **2** code units each.
- **Final URL & opt-out text:** `roaster.co/vip` is a 14-character placeholder — adjust for your real link length, avoid GSM-7 extended characters (`[ ] { } ^ ~ \ | €`, which cost 2 septets each), and remember that adding `Reply STOP to opt out.` (22 chars + a space) pushes both Option 1 (87 > 70) and Option 2 (168 > 160) into a 2nd segment unless you shorten the copy first.

If you share your real link length, roast name, and whether you need opt-out text included, I can dial in the exact copy for whichever option you prefer.
