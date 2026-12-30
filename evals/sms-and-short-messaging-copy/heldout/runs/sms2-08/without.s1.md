Here is the best channel for each scenario and the key practical tradeoffs to watch for:

---

### 1. Urgent flight-gate change notice for international travelers
**Best choice: 1-segment GSM-7 SMS**

* **Why it wins:**
  * **Works without mobile data or a specific app:** SMS travels over cellular signaling channels rather than IP data, so it still reaches travelers in dead-data zones inside terminals and across roaming networks—unlike WhatsApp (requires data/Wi-Fi and the app) or MMS (requires carrier data/APN routing).
  * **Single-segment speed and predictability:** A concise gate alert (e.g., flight number, old → new gate, boarding time) fits easily inside the **160-character GSM-7 limit**, avoiding multi-part reassembly delays or out-of-order delivery.
* **Practical tradeoffs:**
  * **Strict encoding limit:** Stay strictly within GSM-7 (note extended characters like `€`, `[`, `]`, `{`, `}`, `\`, `~`, `^`, `|` count as 2 characters). A single emoji, smart quote, or non-Latin character (e.g., accented names outside GSM-7, CJK, Arabic, Cyrillic) forces a fallback to **UCS-2**, slashing the single-segment cap to **70 characters** and splitting the alert into multiple billed segments.
  * **No rich UX or confirmation:** No read receipts, verified logo branding, or interactive buttons, and minimal context fits inside 160 characters.
  * **Roaming & filtering quirks:** Delivery latency can still spike during carrier roaming handoffs or under destination-country A2P sender-ID/firewall rules, and international SMS termination fees are higher per message than domestic SMS (keeping it to 1 segment controls cost).

---

### 2. US seasonal gear bundle campaign with a product collage photo and 360-character story
**Best choice: MMS**

* **Why it wins:**
  * **Native media + longer copy:** MMS delivers the product collage directly in the message thread alongside the full 360-character story (US carriers generally allow up to ~1,600 characters of text on MMS, well above 360).
  * **Broad US reach without app friction:** Native messaging reaches US consumers regardless of whether they use WhatsApp (whose penetration in the US lags other regions), with no Meta template pre-approval required.
* **Practical tradeoffs:**
  * **Cost vs. SMS (narrower than it looks):** MMS costs more per message than a 1-segment SMS, but a 360-character SMS cannot fit in 1 segment—it requires **3 concatenated GSM-7 segments** (153 chars/segment, or more with emojis/UCS-2) and still cannot embed the photo. That narrows the price gap while delivering much stronger visual impact.
  * **Carrier compression & delivery quirks:** Images must be sized conservatively (typically under ~500 KB, depending on aggregator/carrier) or carriers will heavily compress or reject them. MMS also depends on cellular data settings and generally has slightly lower delivery reliability/speed than plain SMS on weak connections.
  * **Compliance & lack of rich telemetry:** Requires US A2P registration (10DLC, toll-free, or short code) plus TCPA marketing opt-in/opt-out handling, and offers no read receipts, carousels, or native call-to-action buttons (only clickable links).

---

### 3. Opted-in international patients receiving recurring prescription-refill and dosage alerts
**Best choice: WhatsApp template**

* **Why it wins:**
  * **Dramatically lower international cost:** Avoids steep cross-border SMS termination fees by delivering over data/Wi-Fi at market-specific WhatsApp template rates (a recurring transactional **Utility** template is far cheaper than repeated international SMS).
  * **Trust, clarity, and interactivity:** Supports a verified business profile (reduces phishing/spam skepticism compared to unfamiliar sender IDs), longer localized copy in any script without UCS-2 cost penalties, delivery/read receipts, and quick-reply buttons (e.g., *Confirm Refill*, *Ask Pharmacist*) that open a two-way support thread within a 24-hour customer-service window.
  * **Meets patients where they are:** Because they are already opted in and active on WhatsApp, engagement and response rates beat cold SMS.
* **Practical tradeoffs:**
  * **Template approval & lifecycle friction:** Business-initiated alerts outside the 24-hour window must use Meta-pre-approved templates. Wording changes require re-approval, and templates can be rejected if copy looks promotional or triggers policy flags (keep content strictly transactional/care-reminder oriented).
  * **Connectivity & fallback gap:** Messages stall if a patient lacks Wi-Fi/mobile data or drops WhatsApp. For time-sensitive missed-dose alerts, monitoring delivery receipts and triggering an SMS fallback after a timeout is a sensible safeguard.
  * **Healthcare privacy & compliance:** Even with strong transport protections, WhatsApp Business Platform API messages route through Meta's infrastructure under business terms rather than pure consumer device-to-device E2EE. Check local healthcare privacy requirements (e.g., GDPR, HIPAA/BAA limits) and minimize sensitive diagnoses or unnecessary PHI in alert text.

---

### Quick summary

| Case | Channel | Deciding constraint | Main risk to manage |
| :--- | :--- | :--- | :--- |
| 1. Flight-gate change | 1-segment GSM-7 SMS | Signaling-plane reach without data or specific app | Accidental UCS-2 fallback (>70 chars/segment) |
| 2. US gear campaign | MMS | Inline photo + 360-char copy + US native reach | Image size/carrier compression & 10DLC/TCPA rules |
| 3. Patient refill/dosage | WhatsApp template | Low global cost, local scripts, trust & 2-way actions | Template approval, offline fallback, health-data privacy |
