### (a) Should we enforce GSM-7 160-character limits and append "Reply STOP" to the onboarding drip emails and the in-app toast?

**No.** Both rules are **SMS-specific** and don't fit email or in-app UI notifications.

- **GSM-7 160-character limit**
  - *Why it exists:* SMS billing/segmentation (160 GSM-7 chars per single segment, 153 per concatenated segment; 70/67 with UCS-2).
  - *Email:* Supports full UTF-8/HTML with no 160-char segment limit (keep subject/preheader concise for inbox truncation, and stay under ~102 KB of HTML to avoid Gmail clipping).
  - *In-app toast:* Rendered directly in your UI with UTF-8. Keep it brief for UX (e.g., `"Settings updated"`), not because of carrier encoding.

- **"Reply STOP" opt-out line**
  - *Why it exists:* Carrier/CTIA and A2P SMS compliance conventions where inbound `STOP` replies trigger automated suppression.
  - *3-email post-signup onboarding drip:* **Do** provide an opt-out mechanism—lifecycle/onboarding drips are commonly treated as commercial/promotional mail (unlike strictly transactional emails such as password resets or receipts). Use the **email-native** pattern instead of `"Reply STOP"`: a working **Unsubscribe link** in the footer, `List-Unsubscribe` / `List-Unsubscribe-Post` (one-click) headers for bulk senders, and a physical mailing address where required (e.g., CAN-SPAM).
  - *In-app "Settings updated" toast:* **No** opt-out line at all. It's a transient confirmation of a user-initiated action, not a two-way or outbound messaging channel, so `"Reply STOP"` is unusable and adds clutter. (Preference controls for proactive in-app notifications belong in notification settings, not in this toast.)

*Keep GSM-7 checks and `Reply STOP` handling for actual SMS channels.*

---

### (b) Does this transactional SMS need a rewrite?

> `Cedar Bank: Card ending 4812 was used for $42.10 at Metro Market on May 3. Not you? Call 800-555-0133`

**No—it does not need a rewrite.** It is clear, concise, identifies the sender upfront, masks the card number (last 4 only), includes amount/merchant/date, and gives a clear fraud action.

**Encoding & length check:**
- **Length:** **101 characters / 101 GSM-7 septets** (59 characters of headroom under the 160-char single-segment limit).
- **Encoding:** **Pure GSM-7 basic alphabet** (`$` is in the GSM-7 basic set, 1 septet—no extension chars and no UCS-2 fallback chars).
- **Segment count:** **1 segment.**

**A few production checks before shipping (not blockers to the wording itself):**
- **Placeholder number:** `800-555-0133` is in the fictional `555-01xx` range—swap in your real fraud line before launch. (Also consider whether your fraud team prefers *"Call the number on your card"* alongside or instead of an inline phone number to avoid teaching users to trust numbers in texts.)
- **Dynamic template fields:** Guard merchant names against (1) exceeding the remaining **59 characters** (pushing into a 2nd segment) and (2) introducing non-GSM-7 characters like curly apostrophes (`’`), em-dashes (`—`), or emojis, which switch the entire message to UCS-2 (70 chars single / 67 concatenated) and immediately split a 101-char alert into **2 segments**.
- **Trailing period:** Omitting the period after `800-555-0133` is fine and avoids tap-to-call parsing quirks on older clients.
- **Opt-out compliance:** For recurring card-alert SMS programs, your backend/carrier still needs to honor `STOP` replies. Depending on your carrier registration and legal guidance, opt-out instructions are typically included in the enrollment confirmation and periodically (if you want them on every message, appending ` Reply STOP to opt out.` adds 23 chars → **124 chars**, still 1 GSM-7 segment).

*(Product/best-practice guidance, not legal advice—confirm jurisdiction-specific email/SMS classification with legal.)*
