### 1. Urgent flight-gate change notice → **1-segment GSM-7 SMS**

* **Why it wins:** SMS rides the cellular control/signaling channel, so it reaches travelers even with spotty mobile data, disabled data roaming, or no Wi-Fi—and requires no specific app or prior WhatsApp opt-in. Keeping it to a single segment avoids concatenation reassembly delays and partial/garbled arrival during an urgent gate change.
* **Why not the others:**
  * **MMS** requires mobile data to fetch media and has poor/inconsistent international roaming delivery.
  * **WhatsApp templates** require active data/Wi-Fi, that the traveler uses WhatsApp, and a verified opt-in—too risky when missing a gate means missing a flight.
* **Practical tradeoffs:**
  * Strict **160-character limit** (extended GSM-7 symbols like `^ { } [ ] \ ~ | €` count as 2 characters each). A single non-GSM-7 character—such as an emoji, smart quote, or non-Latin airport/city name—drops the encoding to UCS-2 (70 chars/segment) and silently triggers multi-segment splitting, so sanitize copy strictly to GSM-7.
  * Plain text only: no branding badge, buttons, or read receipts (so spoofability is higher than a verified WhatsApp profile).
  * International A2P SMS routing, sender ID rules, filtering, and roaming latency still vary by country and carrier, so keep the message self-contained (flight, new gate, time).

---

### 2. US seasonal gear bundle campaign → **MMS**

* **Why it wins:** It natively combines the product collage image and the 360-character story in one message, and reaches virtually any US mobile number without depending on a third-party app. In the US specifically, MMS works reliably across carriers while WhatsApp penetration is much lower than in many international markets.
* **Why not the others:**
  * **1-segment GSM-7 SMS** can't embed the image and can't fit 360 characters (sending 360 characters as SMS requires **3 GSM-7 segments** at 153 chars/segment, or **6 UCS-2 segments** at 67 chars/segment if an emoji or curly quote slips in).
  * **WhatsApp templates** limit reach among US consumers who don't use WhatsApp for brand messaging and add template-approval friction for marketing copy.
* **Practical tradeoffs:**
  * Higher per-message cost than a 1-segment SMS (though often comparable to or more effective than a 3–6 segment SMS plus an external image link).
  * Requires mobile data to download media, delivers slightly slower than SMS, and lacks consistent rendering (carriers compress images differently, so keep the file size modest—typically under ~300–600 KB—and avoid tiny text in the collage).
  * US carrier rules apply (opt-in/STOP compliance and A2P 10DLC, toll-free, or short-code registration), and you don't get native interactive buttons or read receipts.

---

### 3. Recurring international prescription alerts → **WhatsApp template**

* **Why it wins:** In markets with steep international SMS termination fees and strong WhatsApp adoption, pre-approved utility templates typically cut recurring per-message cost while reaching patients inside an app they already check (over Wi-Fi or mobile data). It also adds a verified business profile (reduces phishing concerns for healthcare messages), localization/rich formatting, delivery/read receipts, and quick-reply buttons (e.g., confirm refill or ask a question).
* **Why not the others:**
  * **1-segment GSM-7 SMS** directly hits the high international SMS fees you're trying to avoid, offers weaker sender trust, and leaves no easy two-way follow-up path (plus 160 chars is tight once translated across scripts—non-Latin scripts immediately drop to 70 chars/segment in UCS-2).
  * **MMS** has poor international interoperability and high/unpredictable cross-border costs.
* **Practical tradeoffs:**
  * Requires internet access (Wi-Fi or mobile data) and WhatsApp installed on the patient's number; for time-critical dosage alerts, keep an SMS fallback if delivery receipts fail.
  * Upfront governance overhead: WhatsApp Business verification, explicit opt-in records, and Meta template approval. Free-form replies are limited to the 24-hour customer service window after a patient responds.
  * Word templates strictly as transactional notices—promotional phrasing risks reclassification from **Utility** to **Marketing** (raising cost and tightening rules).
  * Healthcare privacy still applies: minimize sensitive clinical details inside the notification body and account for lock-screen previews and applicable health-data rules (e.g., GDPR, local laws, or HIPAA where relevant).

---

| Case | Best Channel | Core Driver | Main Caveat |
| :--- | :--- | :--- | :--- |
| 1. Urgent gate change | **1-segment GSM-7 SMS** | Works without data or specific apps | 160-char GSM-7 limit; sanitize non-GSM chars |
| 2. US gear bundle promo | **MMS** | Native image + 360-char copy + US reach | Higher cost, compression, carrier registration |
| 3. Intl Rx & dosage alerts | **WhatsApp template** | Lower intl cost, trusted UX, two-way replies | Needs data + template approval + privacy hygiene |
