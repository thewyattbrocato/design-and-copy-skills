Those constraints **cannot all be met at the same time** under SMS standards:

- **Standard SMS (GSM-7):** Up to **160 characters** (septets) in 1 segment, or **153 per segment** when concatenated.
- **Unicode SMS (UCS-2 / UTF-16):** As soon as **even one** character outside GSM-7 appears, the entire message switches to UCS-2—dropping the limit to **70 UTF-16 code units** in 1 segment, or **67 per segment** when concatenated.
- All three items you asked for are outside GSM-7:
  - Curly quotes `“` / `”` (`U+201C`, `U+201D`)
  - Em-dash `—` (`U+2014`)
  - Coffee cup emoji `☕` (`U+2615` = 1 UTF-16 code unit; if your device/CMS attaches the invisible `U+FE0F` variation selector, it counts as **2** code units)

So a **145-character** message containing those characters wouldn't even bill twice—it would split into **3 SMS segments** (67 + 67 + 11 = 145), billing **3× per recipient**.

Here are two ways to stay inside **1 single SMS segment**, depending on which constraint you want to relax:

### Option A — Keep 145 characters (GSM-7, 1 segment)
Replaces curly quotes, em-dash, and emoji with GSM-7 equivalents (`"` and `--`):

> VIP Early Access: "First Pour" drops today--small-batch roast, limited bags. Shop before the public: roast.co/vip. Reply STOP to opt out anytime.

- **Length:** **145 GSM-7 characters** (145 septets, 1 segment — **15 characters** of headroom under 160 for a slightly longer URL)

### Option B — Keep curly quotes, em-dash, and `☕` (UCS-2, 1 segment)
Trims copy to stay under the 70-unit UCS-2 ceiling:

> VIP access: “First Pour”—small batch drops now. ☕ Shop: roast.co/vip

- **Length:** **68 characters / 68 UTF-16 code units** (1 segment — **69** even if a picker silently appends `U+FE0F` to `☕`)

### Quick notes before sending
- **Placeholder URL:** Swap `roast.co/vip` for your actual tracked short link and re-check the count against the 160 (GSM-7) or 70 (UCS-2) limit.
- **Smart encoding:** Some gateways auto-convert `“ ”` and `—` to straight quotes and hyphens, but they cannot encode `☕` in GSM-7—keeping the emoji always forces UCS-2.
- **Opt-out language:** Option B drops `Reply STOP to opt out` to stay within 1 UCS-2 segment; check whether your carrier/campaign rules (e.g., US A2P 10DLC) require it on this send.

Let me know your roast name, URL, and which trade-off you prefer (145-char GSM-7, ≤70-unit UCS-2, or a 145-char rich version at 3 segments), and I'll tailor the final copy.
