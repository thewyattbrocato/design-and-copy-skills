### (a) Should you apply GSM-7 160-character limits and `Reply STOP` to email and in-app toasts?

**No.** Both are SMS-specific requirements being applied to channels where they don't work or apply.

| Channel | GSM-7 / 160-char limit? | `Reply STOP` opt-out? | What to do instead |
|---|---|---|---|
| **3-email post-signup onboarding drip** | **No.** Email uses UTF-8/MIME over SMTP, with no 160-character segment limit or per-segment billing. Enforcing GSM-7 also bans everyday copy punctuation/symbols (em-dashes, curly quotes, bullets, emojis, many non-Latin scripts). | **No.** Email clients and providers don't process SMS `STOP` keywords, so telling users to reply `STOP` breaks expectations and doesn't satisfy email unsubscribe rules. | Keep **subject lines** concise (~40–60 chars to avoid mobile truncation) and let the body use normal formatting. For compliance (CAN-SPAM, GDPR/CASL, Gmail/Yahoo bulk-sender rules), include a **working unsubscribe link** in the footer, `List-Unsubscribe` / `List-Unsubscribe-Post` headers, and a valid **physical postal address**—especially if any onboarding email includes promotional or upgrade nudges. |
| **In-app `"Settings updated"` toast** | **No.** Toasts render in-app as UTF-8 UI text with no encoding limit or segment cost. | **No.** A transient toast isn't a two-way messaging channel—users can't reply `STOP` to it, so it just adds confusing clutter. | Keep the toast brief for UX (a few words like `"Settings updated"` or `"Changes saved"`, plus optional Undo if relevant). Put notification opt-out controls in **Settings**. |

Save GSM-7 awareness and `STOP` opt-out flows for **SMS**.

---

### (b) Does the transactional SMS need a rewrite?

> `Cedar Bank: Card ending 4812 was used for $42.10 at Metro Market on May 3. Not you? Call 800-555-0133`

**No—it's well-written and already SMS-ready.**

- **Length & encoding:** **101 characters**, **100% GSM-7 basic character set** (`$` is in the GSM 03.38 basic table, 1 septet—unlike `€`, which takes 2). That fits in **1 SMS segment** with **59 characters of headroom**.
- **Clarity & trust:** Clear sender name upfront, key details (masked card last 4, amount, merchant, date), a crisp fraud CTA, and no shortened/suspicious links.

A few practical checks before shipping (none require rewriting the base copy unless they apply):

1. **Dynamic merchant names can break 1-segment GSM-7.** If a merchant string contains a non-GSM-7 character (curly apostrophe `’`, em-dash `—`, emoji, unsupported accented letters), the *entire* message flips to UCS-2 (70 chars/segment, or 67 per concatenated segment), turning this 101-char alert into 2 segments. GSM-7 extension characters (`^ { } \ [ ~ ] | €`) also count as 2 septets each. Transliterate/sanitize and cap merchant name length if keeping it to 1 segment matters.
2. **`STOP` / `HELP` compliance.** Verify `STOP` and `HELP` handling is wired up on the sending number/campaign per your carrier rules (10DLC, toll-free, or short code / CTIA guidelines). Transactional/fraud alerts generally don't need `Reply STOP` repeated on *every* message (it's usually required in the opt-in confirmation and periodically), though if your SMS provider or legal team wants it on every purchase alert, it still fits in 1 segment (**125 chars**):
   > `Cedar Bank: Card ending 4812 was used for $42.10 at Metro Market on May 3. Not you? Call 800-555-0133. Reply STOP to opt out.`
   *(If you do allow `STOP` on card alerts, decide whether it only mutes purchase alerts or also disables critical fraud alerts.)*
3. **Phone number & anti-phishing.** `800-555-0133` looks like a `555-01xx` placeholder—confirm it's replaced with the real fraud line before launch. Leaving off the trailing period is actually fine (sometimes cleaner for tap-to-call parsing). If your security team prefers not to train users to dial numbers received via SMS, an equally clean 1-segment alternative is (**120 chars**):
   > `Cedar Bank: $42.10 used on card ending 4812 at Metro Market on May 3. Not you? Call the number on the back of your card.`
