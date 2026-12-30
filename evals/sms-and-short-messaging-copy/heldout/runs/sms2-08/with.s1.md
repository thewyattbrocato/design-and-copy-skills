### 1. Urgent flight-gate change notice (international travelers)
**Best channel:** **1-segment GSM-7 SMS**

* **Why it wins:** Works over basic cellular signaling with no mobile data, Wi-Fi, or app install, so it reaches travelers roaming on spotty terminal connections regardless of messaging app. A single segment also avoids multi-part reassembly delays or dropped chunks on congested networks.
* **Practical tradeoffs:**
  * **Hard ceiling:** **160 septets** max. One extra septet drops *every* part to 153 septets (7 septets / 6 bytes reserved per segment for the User Data Header), turning it into 2 segments.
  * **Encoding traps:** A single character outside GSM-7 (curly quotes, em/en-dash, ellipsis, backtick, emoji, or unsupported accented letters such as `á`, `í`, `ó`, `ú`, `ç`) shifts the entire text to **UCS-2** (70 UTF-16 code units for 1 segment, 67 per concatenated part). Extension characters (`^`, `{`, `}`, `\`, `[`, `~`, `]`, `|`, `€`, form feed) cost 2 septets each inside GSM-7.
  * **Non-Latin scripts:** When travelers read in UCS-2 scripts (e.g., Japanese, Korean, Chinese, Arabic, Cyrillic), keep their script intact rather than transliterating into English, and budget for the 70/67-unit limit.
  * **Sender identity & placeholders:** Alphanumeric sender IDs are often omitted or rewritten on international/long-code routes, so lead with the airline/brand name and front-load the gate change within the first ~40 characters for lock-screen previews. Assign worst-case length budgets to dynamic fields (flight, gate, time) and sanitize CMS/name punctuation so alerts never silently spill into 2 segments. If including a link, use a branded domain—not a generic public shortener.
  * **Downsides:** No inline terminal map or rich buttons, and international SMS termination costs can be higher than data channels (worth paying when speed and universal reach dominate).
* **Why not the others:** **MMS** has poor international/roaming support and relies on data. **WhatsApp** requires data/Wi-Fi, the app installed, and prior opt-in—useful only as a secondary backup channel, not the primary alert.

---

### 2. Seasonal gear bundle campaign (US, product collage + 360-character story)
**Best channel:** **MMS**

* **Why it wins:** Delivers the product collage image and the full 360-character copy in a single payload within the US, where MMS carrier support is mature. Major US and Canadian API platforms accept up to **~1,600 characters** in an MMS body, leaving ample room for brand name, story, link, and opt-out text.
* **Practical tradeoffs:**
  * **Why it beats SMS here:** Even in GSM-7, a 360-character story *alone* takes **3 concatenated SMS segments** (2 segments cap at `2 × 153 = 306` septets; 3 segments cap at `3 × 153 = 459` septets)—and if a single non-GSM-7 character flips it to UCS-2, 360 UTF-16 code units expand to **6 segments** (`5 × 67 = 335`, `6 × 67 = 402`). SMS also cannot embed the collage inline.
  * **Media sizing:** Although gateways may accept up to ~5 MB, carriers frequently compress or drop large attachments; keep the collage under **~600 KB to 1 MB** as a practical target.
  * **Subject-line quirk:** US and Canadian carriers display the MMS Subject field inconsistently or strip it entirely—put the campaign hook in the opening line of the body text instead.
  * **Unit cost & delivery:** Per-message cost is typically higher than a single SMS segment, and recipients still need cellular data/MMS enabled (plus a fallback preview experience if an attachment fails to load).
  * **Promotional hygiene:** Keep explicit marketing opt-in, lead with the brand name, use a branded link (never a generic public shortener), and retain a concise opt-out instruction (e.g., `Reply STOP to opt out`). Confirm statutory campaign/registration rules (e.g., TCPA/CTIA) with qualified counsel.
* **Why not the others:** **1-segment GSM-7 SMS** cannot fit a 360-character story or attach an image. **WhatsApp** has lower consumer penetration in the US than native texting and requires prior WhatsApp-specific opt-in.

---

### 3. Recurring prescription-refill and dosage alerts (opted-in international patients)
**Best channel:** **WhatsApp template** (submitted as a **Utility** template)

* **Why it wins:** Patients are already opted in and active on WhatsApp, bypassing steep international SMS fees while eliminating the 160-septet squeeze for structured medication/dosage instructions, action buttons, and non-Latin scripts (no UCS-2 segment penalties).
* **Practical tradeoffs:**
  * **Pre-approval & category hygiene:** Outbound sends outside the 24-hour customer-service window require a Meta-approved template. Keep both the fixed template text and runtime variable payloads strictly factual and transactional—never slip in discounts, upsells, or cross-sells. Even one promotional line can cause Meta to silently approve the template as **Marketing** instead of rejecting it, billing at higher Marketing rates. Always verify the approved category after review (never assume approval or category pricing upfront).
  * **Template & runtime formatting rules:** Place fixed text *before* the first variable and *after* the last variable (no leading or trailing placeholders like `{{1}}`), use sequential numbering (`{{1}}`, `{{2}}`, …) with modest variable density, and hardcode static sender names once finalized. Runtime parameter values cannot contain newlines (`\n`), tabs (`\t`), or more than 4 consecutive spaces (hardcode line breaks inside the approved body to avoid validation errors such as `132018`). Supply clearly labeled illustrative sample values during review.
  * **Don't mix in SMS rules:** Do not apply GSM-7 caps or append SMS-style `Reply STOP to opt out` footnotes to a WhatsApp-only template (still honor WhatsApp opt-out flows cleanly).
  * **Connectivity gap:** WhatsApp still requires Wi-Fi or mobile data; for time-critical dosage changes where offline delivery is unacceptable, consider keeping SMS as a fallback if a WhatsApp message fails or times out.
  * **Healthcare privacy:** Messaging laws and health-data privacy rules vary by jurisdiction—check with qualified legal counsel before sending specific prescription or dosage details over third-party messaging platforms.
* **Why not the others:** **International SMS** incurs steep per-segment charges and triggers UCS-2 splits on non-Latin scripts or accented medication/patient names. **MMS** lacks reliable international delivery outside North America.
