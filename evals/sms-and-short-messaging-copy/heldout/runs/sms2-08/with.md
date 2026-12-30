| Case | Best Channel | Core Reason |
|---|---|---|
| 1. Urgent international flight-gate change | **1-segment GSM-7 SMS** | Reaches phones over basic cellular signaling with no data or app dependency, in one atomic payload |
| 2. US seasonal gear bundle (collage + 360-char story) | **MMS** | Delivers the photo and 360-character copy together in one message instead of 3+ fragmented SMS parts |
| 3. Opted-in international Rx-refill & dosage alerts | **WhatsApp Business Utility template** | Uses patients' existing channel, avoids steep international SMS fees, and supports clear structured copy |

---

### 1. Urgent flight-gate change notice (international travelers, spotty data, mixed apps)
**Best choice: 1-segment GSM-7 SMS**

* **Why it wins:** Standard SMS travels over basic cellular signaling, so it arrives without Wi-Fi, mobile data, or a specific app installed. Keeping it in a single segment (≤160 septets) avoids multi-part reassembly delays or missing pieces on the lock screen.
* **Key tradeoffs & watchouts:**
  * **Zero tolerance for silent Unicode triggers:** One character outside GSM-7 — curly quotes (`‘ ’ “ ”`), em-/en-dashes (`—` `–`), ellipsis (`…`), backtick (`` ` ``), emoji, or unsupported accents (e.g., `á`, `í`, `ó`, `ú`, `ç`, `ê`, `î`, `ô`, `û`) — shifts the **entire** message to UCS-2 (70 UTF-16 code units single, 67 concatenated). Even GSM-7 extension characters (`^ { } \ [ ~ ] | €` and form feed) cost **2 septets** each; 160 characters containing one `€` becomes 161 septets and splits into 2 segments.
  * **Non-Latin scripts:** If a traveler's language requires UCS-2 (e.g., Japanese, Korean, Chinese, Arabic, Cyrillic), keep that script intact rather than dropping it to chase 160 characters — aim for ≤70 UTF-16 code units or budget for 67-unit concatenated segments (2 segments = up to 134 units).
  * **Dynamic field budgets:** Sanitize punctuation coming from upstream airline systems and cap variable lengths (`[airline]`, `[flight]`, `[gate]`, `[time]`) so worst-case expansion stays inside 160 septets.
  * **Sender identity & preview clarity:** International routes often drop or rewrite alphanumeric sender IDs, so name the airline first and front-load the flight and new gate within roughly the first 40 characters for lock-screen previews.
  * **Text-only ceiling:** No embedded terminal maps or interactive buttons; if adding a link, use a branded domain (avoid generic public shorteners) and ensure headroom remains.

---

### 2. Seasonal gear bundle campaign in the US (product collage photo + 360-character story)
**Best choice: MMS**

* **Why it wins:** SMS cannot attach a collage image, and 360 characters of GSM-7 text alone overflows into **3 concatenated SMS segments** (after UDH overhead, concatenated GSM-7 drops from 160 to 153 septets per segment: 161–306 = 2 segments, 307–459 = 3 segments). Adding a concise `Reply STOP to opt out` line (21 characters plus a separating space or newline = 22) brings it to 382 septets — still 3 segments — and a single UCS-2 trigger would push 360 units to **6 segments** (67 units per part, 5 × 67 = 335, 6 × 67 = 402). Major US and Canadian API platforms (such as Twilio) accept up to **1,600 characters** in an MMS body, so the photo and story ship together as one payload without requiring US recipients to have WhatsApp.
* **Key tradeoffs & watchouts:**
  * **Media size and compression:** Gateways may accept up to ~5 MB, but carriers frequently compress or drop oversized images; aim for **under ~600 KB to 1 MB** for the collage.
  * **Unreliable Subject line:** Many US and Canadian carriers strip or ignore the MMS Subject field, so put the headline hook at the top of the body text instead.
  * **Data dependency and cost:** MMS generally costs more per message than a single SMS (even though it avoids multi-segment fragmentation), depends on cellular data/MMS provisioning, and lacks read receipts or rich interactive buttons.
  * **Opt-out and link hygiene:** Because this is a promotional campaign, keep marketing consent separate from transactional alerts, use a branded domain rather than a generic shortener, and retain a clear opt-out line (`Reply STOP to opt out`). Keep the copy scannable on mobile rather than filling all 1,600 characters.

---

### 3. Recurring prescription-refill and dosage alerts (opted-in international patients, high SMS fees, WhatsApp-first)
**Best choice: WhatsApp Business template (Utility category)**

* **Why it wins:** Patients are already opted in on WhatsApp, which avoids steep international SMS pricing and frees you from 160-septet / 70-UCS-2 limits — particularly useful for multilingual or non-Latin scripts and clear dosage instructions. Structured headers, footers, and action buttons also make refill confirmations easier to act on than plain SMS.
* **Key tradeoffs & watchouts:**
  * **App and internet requirement:** WhatsApp will not reach patients who are offline, have no data connection, or have uninstalled the app. For time-critical clinical notices where non-delivery carries risk, SMS remains the more resilient offline fallback.
  * **Meta review and strict Utility vs. Marketing separation:** Proactive messages outside the 24-hour customer-service window require pre-approved templates. Utility templates must stay strictly factual and tied to the patient's ongoing care — **do not** include any discount, upsell, cross-sell, or referral line (including inside runtime variables). Even one promotional line can cause Meta to silently approve the template as **Marketing** rather than rejecting it, billing at higher Marketing rates. Neither approval nor category pricing is guaranteed in advance; verify the assigned category post-review and request a review if a purely transactional template is misclassified.
  * **Template and parameter rules:**
    * Keep fixed text **before the first variable** and **after the last variable** (no leading or trailing placeholders).
    * Hardcode static identifiers (such as the clinic/pharmacy name), number placeholders sequentially (`{{1}}`, `{{2}}`, `{{3}}`), and avoid stacking adjacent raw variables without fixed words between them.
    * On the Cloud API, runtime variable values cannot contain newlines (`\n`), tabs (`\t`), or more than 4 consecutive spaces (hardcode line breaks inside the approved template body to avoid parameter errors such as `132018`).
  * **Avoid SMS-only conventions:** Do not apply GSM-7 caps or `Reply STOP` SMS footnotes to a WhatsApp-only template.

*(Note: Carrier registration, opt-in rules, and healthcare-data privacy obligations vary by country and change over time — confirm statutory compliance for all three programs with qualified legal counsel.)*
