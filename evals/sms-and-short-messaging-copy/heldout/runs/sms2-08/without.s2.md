Here is the best channel for each case and the practical tradeoffs to weigh:

---

### 1. Urgent flight-gate change notice → **1-segment GSM-7 SMS**

**Why it fits:**  
International travelers with spotty data and different apps need the lowest-friction delivery path. SMS rides over basic cellular signaling rather than mobile data, lands in the phone's native inbox regardless of installed apps, and avoids the reassembly delays or out-of-order arrival of multi-part SMS.

**Practical tradeoffs:**
- **Strict length and character limits:** You get **160 GSM-7 characters** (and extended characters like `^ { } \ [ ~ ] | €` count as 2). Including a single emoji, smart quote, or non-Latin character switches encoding to UCS-2 and drops the limit to **70 characters**, risking concatenation and higher cost.
- **Terse UX, no visuals:** You can send essential facts (flight, old/new gate, boarding time), not a terminal map or interactive rebooking buttons.
- **Still not 100% immune to travel gaps:** Phones in airplane mode or on Wi-Fi-only connections won't receive SMS; international roaming, carrier filtering, and sender ID regulations can still cause delays in certain countries.
- **Trust & phishing risk:** SMS has no verified brand badge, so keep sender identity clear and avoid generic URL shorteners that look suspicious or trigger carrier spam filters.
- **Tip:** Keep a concise GSM-7 template under 160 characters and optionally mirror the alert via push/WhatsApp if the traveler opted in.

---

### 2. US seasonal gear bundle campaign → **MMS**

**Why it fits:**  
The US market has near-universal native SMS/MMS support, and MMS lets you send both the product collage and the full 360-character story inline without requiring a specific chat app. (Text-only GSM-7 SMS would take **3 concatenated segments** at 153 chars/segment and still couldn't show the collage inline.)

**Practical tradeoffs:**
- **Higher unit cost:** MMS costs more per message than a 1-segment SMS, though the gap narrows compared to a 3+ segment SMS—especially when counting visual engagement/conversion.
- **Variable rendering & compression:** US carriers compress images and enforce differing size limits (keeping files small helps deliverability), and device clients vary in how they order/display media and text. Avoid tiny, hard-to-read text baked into the collage.
- **Data/provisioning edge cases:** MMS needs mobile data and carrier provisioning; a small share of MVNOs, prepaid plans, or Wi-Fi-only devices may fail to fetch the media.
- **Poor international portability:** MMS works well for US domestic campaigns, but falls back or fails in many other countries (where WhatsApp/RCS or SMS+link perform better).
- **Compliance & filtering:** Promotional sends require explicit opt-in, clear opt-out (`STOP`), registered sending numbers (e.g., 10DLC, toll-free, or short code), and quiet-hour/carrier spam compliance.
- **No interactivity or read receipts:** Unlike WhatsApp templates, MMS has no native quick-reply buttons or reliable read tracking.

---

### 3. Recurring international prescription & dosage alerts → **WhatsApp template**

**Why it fits:**  
When patients are already opted in and active on WhatsApp in markets with steep international SMS fees, WhatsApp delivers richer, localized, lower-cost messaging with much stronger trust and engagement.

**Practical tradeoffs:**
- **Cost & rich functionality:** Per-template utility pricing is typically far cheaper and more predictable than international SMS routes. Templates also support **non-Latin scripts/accents with no segment penalty**, **verified business profiles**, **delivery/read receipts**, and **quick-reply/CTA buttons** (e.g., *Confirm refill*, *Ask pharmacist*).
- **Template approval & category rules:** Outbound notifications outside an active service window require **pre-approved templates**. Keep wording strictly transactional/informational so Meta classifies them as *utility* rather than rejecting or reclassifying them as higher-cost *marketing* templates. Poor user feedback (blocks/reports) can degrade quality ratings or pause templates.
- **App & connectivity dependency:** Requires WhatsApp plus mobile data or Wi-Fi. Patients offline, traveling, or without data can miss time-sensitive dosage reminders—so consider an SMS or voice fallback for critical alerts.
- **Health-data & privacy compliance:** Check applicable regulations (e.g., GDPR, HIPAA, local health-data and pharmacy-messaging laws) and platform policies before including sensitive drug names, diagnoses, or exact dosages directly in a template or lock-screen preview. Many teams send a generic prompt (e.g., *"Your refill reminder is ready"*) that links into an authenticated patient portal.

---

### At a glance

| Case | Best Channel | Primary Advantage | Biggest Watch-out |
|---|---|---|---|
| **1. Gate change (global, spotty data)** | 1-segment GSM-7 SMS | Works without mobile data or a specific app | 160-char / GSM-7 limit; smart quotes/Unicode drop limit to 70 |
| **2. US gear campaign (photo + 360 chars)** | MMS | Native inline photo + story with broad US reach | Higher cost, carrier compression, US-centric, strict marketing opt-in |
| **3. Intl Rx/dosage alerts (opted in)** | WhatsApp template | Lower intl cost, Unicode, verified sender, buttons | Template approval/quality rules, data dependency, health-data privacy |
