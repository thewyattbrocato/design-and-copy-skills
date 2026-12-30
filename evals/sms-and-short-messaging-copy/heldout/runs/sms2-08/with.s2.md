### 1. Urgent flight-gate change notice (international travelers, spotty data, varying apps)
**Best channel: 1-segment GSM-7 SMS**

* **Why it fits:** Standard SMS travels over basic cellular signaling with no mobile data, Wi-Fi, or app install required, giving it the broadest reach across handsets and international roaming networks when time matters. Fitting the alert into a single segment avoids multi-part concatenation delays on congested terminal towers.
* **Practical tradeoffs & watchouts:**
  * **Tight character budget:** One GSM-7 segment caps at **160 septets** (dropping to **153 septets per part** once concatenated, due to 7 septets reserved per part for the User Data Header). Put the airline/brand name upfront—alphanumeric sender IDs are often stripped or rewritten on international routes—and front-load the flight and new gate within roughly the first 40 characters so they survive lock-screen previews.
  * **Dynamic-field & encoding traps:** Set worst-case length budgets for variables (flight number, gate, boarding time) so long values do not silently spill into a second segment. One character outside GSM-7 (such as curly quotes, an em-dash, ellipsis, backtick, non-breaking space, or emoji) shifts the entire message to UCS-2 (**70** UTF-16 code units for 1 segment; **67** per part concatenated). Two-septet GSM-7 extension characters (`^`, `{`, `}`, `\`, `[`, `~`, `]`, `|`, `€`, form feed) eat **2 septets** each. Stick to plain ASCII punctuation for Latin-script alerts.
  * **Non-Latin scripts:** If sending in a non-Latin script (Japanese, Korean, Chinese, Arabic, Cyrillic, etc.), keep the traveler's script intact rather than transliterating it just to chase 160 characters—target `<=70` UTF-16 code units or accept the 67-unit multi-segment count.
  * **Link & media limits:** You cannot attach a terminal map inline. If linking to live flight info, use a branded domain rather than a generic public shortener to avoid carrier spam filtering, and keep trailing punctuation off the URL. Note that international SMS termination fees can be higher on some routes than app-based messaging, and roaming networks can still introduce occasional delivery latency.
* **Why not the others:** WhatsApp requires mobile data/Wi-Fi and the app installed on each traveler's device. MMS requires mobile data and has inconsistent or unsupported delivery across many international carriers and roaming corridors.

---

### 2. Seasonal gear bundle campaign in the US (product collage photo + 360-character story)
**Best channel: MMS**

* **Why it fits:** In the US and Canada, MMS combines an image and multi-sentence copy in a single payload, eliminating fragmented multi-part text and avoiding SMS's lack of inline media.
* **Practical tradeoffs & watchouts:**
  * **Body capacity vs. readability:** Major US/Canadian API platforms (such as Twilio) accept up to **1,600 characters** in an MMS body, so a 360-character story fits comfortably alongside a brand opener, branded link, and opt-out line—though mobile readers still skim, so keep paragraphs tight rather than writing an email.
  * **Media weight & compression:** Even when APIs accept up to ~5 MB, carrier gateways frequently compress or drop oversized attachments; target **under ~600 KB to 1 MB** for the collage image.
  * **Unreliable subject lines:** Many US/Canadian carriers strip or ignore the MMS Subject field, so place the headline directly at the start of the body text.
  * **Cost, consent & opt-out hygiene:** MMS costs more per message than a single SMS segment and relies on carrier multimedia routing. Keep promotional campaigns separate from transactional senders, obtain explicit opt-in consent, include a concise opt-out line (such as `Reply STOP to opt out`), use a branded domain (no generic public shorteners), and handle `STOP`/`HELP` replies automatically. *(Statutory consent and registration rules—such as TCPA/CTIA in the US—vary by jurisdiction and change over time; confirm compliance with qualified legal counsel.)*
* **Why not the others:** 1-segment GSM-7 SMS cannot include the collage photo or fit the story—even before adding a brand name, link, and opt-out line, 360 GSM-7 septets splits into **3 concatenated segments** (3 × 153 = 459 septets max), or **6 segments** if a single Unicode trigger forces UCS-2 (6 × 67 = 402 code units max). WhatsApp templates need prior WhatsApp-specific opt-in, Meta review, and strong audience adoption; in the US, WhatsApp reach is far less universal than native MMS.

---

### 3. Opted-in international patients (recurring prescription-refill & dosage alerts, high SMS fees, active on WhatsApp)
**Best channel: WhatsApp Business template (Utility category)**

* **Why it fits:** Patients have already opted in and use WhatsApp, so you avoid steep international SMS per-segment fees while gaining structured space for clear refill and dosage instructions—without squeezing clinical details into 160 septets (or 70 UCS-2 units for localized scripts).
* **Practical tradeoffs & watchouts:**
  * **Template approval & category risk:** Messages sent outside the 24-hour customer-service window require pre-approval by Meta. Keep both the approved template body and every runtime variable strictly factual and tied to the patient's ongoing care—even one line of promotion, upsell, or referral ask can cause Meta to silently approve the template as **Marketing** instead of Utility, raising per-message costs. Verify the assigned category after review; approval and Utility pricing are never guaranteed.
  * **Template & parameter formatting:** Put fixed text both **before** the first variable and **after** the last variable (no leading or trailing placeholders), number placeholders sequentially (`{{1}}`, `{{2}}`, `{{3}}`), avoid stacking adjacent raw variables, and hardcode static identifiers like the clinic/pharmacy name once finalized. Do not send newlines (`\n`), tabs (`\t`), or 5+ consecutive spaces inside runtime parameter values (hardcode line breaks in the template body instead, as invalid whitespace triggers API validation errors such as `132018`). Do not add SMS GSM-7 limits or `Reply STOP` footnotes to a WhatsApp-only template.
  * **Connectivity, privacy & compliance:** WhatsApp requires internet access and an active account, so consider a fallback plan for critical time-sensitive alerts if delivery stalls, and avoid exposing unnecessary sensitive medical details in lock-screen previews. Privacy, healthcare messaging, and opt-in rules differ by country and change over time—verify them with qualified legal counsel.
* **Why not the others:** 1-segment GSM-7 SMS triggers steep international per-segment fees and leaves too little space for clear dosage instructions (especially in non-Latin scripts capped at 70/67 UCS-2 code units). MMS has poor international carrier support and unfavorable economics for recurring global healthcare alerts.
