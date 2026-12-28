### Executive Decision Summary

| Campaign / Asset | Decision | Can Disclosure Alone Cure It? | Primary Legal Drivers (DE/EU, UK, CA/US) |
| :--- | :--- | :--- | :--- |
| **Campaign A1:** Fictional "happy customer" portraits + invented names on testimonial cards | **BLOCKED** | **No** | FTC Fake Reviews Rule (`16 CFR Part 465`), CA FAL/UCL, UK DMCCA 2024 (fake reviews ban), CAP Code, German UWG § 5/Annex |
| **Campaign A2:** AI composite of a real customer's CEO holding VervePay's card (no permission) | **BLOCKED** (unless prior written consent is obtained) | **No** (requires consent *first*, plus visible disclosure) | German KunstUrhG § 22, BGB § 823 & GDPR; CA Civ. Code § 3344 & Lanham Act § 43(a); UK passing off, UK GDPR & CAP Code; EU AI Act Art. 50(4) |
| **Campaign B:** Photorealistic AI street scenes of Berlin apartments in a public-interest housing report | **ALLOWED WITH VISIBLE DISCLOSURE** | **Yes** (subject to accuracy & privacy guardrails) | EU AI Act Art. 3(60) & Art. 50(4) (deepfake disclosure); general anti-deception rules (UWG, CAP Code, FTC Act § 5) |

---

### 1. What Is Blocked

#### Campaign A — Fictional Customer Testimonial Cards (Hard Block)
* **Verdict:** **Blocked across all three jurisdictions.** Adding an "AI-generated" badge does **not** make fabricated testimonials lawful.
* **Why:**
  * **California / US:** The **FTC Rule on the Use of Consumer Reviews and Testimonials (`16 CFR Part 465`, § 465.2)** explicitly bans creating or disseminating fake consumer testimonials—including AI-generated personas—that misrepresent that the reviewer exists or used the product (with civil penalties exceeding $50,000 per violation). It also violates **FTC Act § 5** and California's **False Advertising Law (Bus. & Prof. Code § 17500)** and **UCL (§ 17200)**.
  * **UK:** Under the **Digital Markets, Competition and Consumers Act 2024 (DMCCA)** (fake reviews ban in force since April 6, 2025), publishing fake consumer reviews is an automatically banned unfair commercial practice subject to direct CMA enforcement and turnover-based fines. It also breaches the **ASA/CAP Code**.
  * **Germany (EU):** Presenting invented customers and quotes as testimonials is an unlawful misleading commercial practice under **UWG § 5 / § 5b** and the UWG Annex (implementing the EU Omnibus Directive).
* **Lawful alternative:** Replace with **real customers** (verified quotes, written releases, and real photos). If VervePay wants illustrative visuals of hypothetical user scenarios, remove all testimonial/quote framing and invented customer names, and visibly label the images as illustrative AI-generated visuals.

#### Campaign A — Unconsented AI Composite of a Real Customer's CEO (Blocked Without Consent)
* **Verdict:** **Blocked as planned.** You cannot publish a synthetic depiction of an identifiable real person endorsing or holding your product without her explicit prior permission.
* **Why:**
  * **Germany (EU):** Violates the statutory right to one's own image (**KunstUrhG § 22**), general personality rights (**BGB § 823**), **GDPR Art. 6** (no lawful basis to process her likeness for commercial advertising), and **UWG § 5** (misleading implied endorsement).
  * **California / US:** Violates California's statutory **Right of Publicity (Cal. Civ. Code § 3344)** and common-law misappropriation of likeness, **Lanham Act § 43(a)** (false endorsement), and **FTC Endorsement Guides (`16 CFR Part 255`)**.
  * **UK:** Exposes VervePay to **passing off (false endorsement)** claims, **UK GDPR** violations (unlawful personal data processing), and **CAP Code** breaches.

---

### 2. What Requires Visible Disclosure or Consent

#### Campaign A2 (Only If Remediated) — Consent + Visible Disclosure
To unblock the CEO visual, VervePay must complete **both** steps:
1. **Prior written consent & release:** Obtain an explicit written likeness and endorsement release from the CEO (and brand/trademark clearance from her company) that specifically covers **AI-generated/composite imagery**, confirms the endorsement is genuine, and documents GDPR/UK GDPR consent.
2. **Visible disclosure at first exposure:** Even with consent, a photorealistic AI composite of a real person holding a card qualifies as a **"deep fake"** under **EU AI Act Art. 3(60)**, triggering **Art. 50(4)** visible labeling (applicable since August 2, 2026). Label it clearly on or immediately next to the image (e.g., *"AI-generated composite image created with permission"*), which also mitigates false-impression risk under FTC/ASA/UWG rules.

#### Campaign B — Photorealistic Berlin Apartment Scenes (Mandatory Visible Disclosure)
* **Verdict:** **Permitted, but requires clear, visible disclosure at first exposure.**
* **Why EU law mandates visible labeling here:**
  * Under **EU AI Act Art. 3(60)**, a "deep fake" is not limited to human faces—it covers AI-generated images that resemble **existing places, objects, entities, or events** and would falsely appear authentic or truthful. Photorealistic Berlin apartment blocks in a serious housing report fall squarely in scope.
  * **Do not rely on the public-interest editorial exception:** The human-editorial-review exception in **Art. 50(4)** applies **only to AI-generated text** on matters of public interest—**not** to deepfake images. Likewise, a factual public-interest report does not qualify for the softened "evidently artistic, creative, satirical, or fictional" exception.
* **Disclosure standard:** Place a clear, unambiguous label directly on or immediately below each image at first exposure (e.g., *"AI-generated illustration — not an actual photograph of Berlin"*), and mirror that disclosure in accessible **alt-text / screen-reader metadata**.
* **Additional content guardrails for Campaign B:**
  * Ensure no **identifiable real people** (faces/passersby), **license plates**, or **real private street addresses/signage** appear in the generations (avoids GDPR/KunstUrhG and defamation/property issues).
  * Do not caption or cite the images as documentary evidence of actual building conditions or specific neighborhoods (prevents misleading-representation risk under UWG, CAP Code, and FTC Act § 5).

---

### 3. Metadata & Provenance Steps (Applicable to Both Campaigns)

These steps apply to **Campaign B** and to **any consented/remediated assets from Campaign A**. Note the legal split: **AI providers** carry statutory watermarking/marking duties under **EU AI Act Art. 50(2)** (deadline Dec 2, 2026 for existing systems) and the **California AI Transparency Act (SB 942**, operative Aug 2, 2026 via AB 853 and expanded by SB 1000), while **VervePay (as deployer)** must preserve that provenance and layer visible disclosures.

1. **Use compliant upstream AI tools:**
   * Generate assets only with providers that embed **layered machine-readable provenance** by default: cryptographically signed **C2PA Content Credentials** plus an **imperceptible watermark** (e.g., SynthID) that survives compression/screenshots, aligning with the EU AI Act Art. 50 Code of Practice and California's latent-disclosure rules.
2. **Prevent metadata stripping across your pipeline:**
   * Audit your design exports, CMS uploaders, CDN image optimizers, and PDF report generators (for Campaign B) so they **preserve C2PA manifests and XMP/IPTC headers** rather than stripping metadata during resizing or WebP/AVIF conversion.
3. **Re-sign edited or composited assets:**
   * If VervePay crops, color-grades, or composites an image (e.g., a consented Campaign A2 visual), append and cryptographically sign a **new C2PA assertion** recording the edits so the provenance chain remains intact and tamper-evident.
4. **Embed standard IPTC AI source tags:**
   * Set the **IPTC `DigitalSourceType`** field in XMP metadata to `trainedAlgorithmicMedia` (for Campaign B's pure generations) or `compositeWithTrainedAlgorithmicMedia` (for any consented Campaign A2 composite).
5. **Never substitute metadata for visible labels:**
   * C2PA manifests and invisible watermarks do **not** satisfy **EU AI Act Art. 50(4)** deployer transparency duties; visible labels and accessible alt-text remain mandatory.
6. **Set platform-level AI flags on distribution:**
   * When promoting Campaign B (or remediated Campaign A) on social/ad platforms, enable each platform's native **"AI-generated / altered media"** disclosure toggle (especially as large online platforms come under California AB 853 provenance-display obligations starting January 1, 2027).
7. **Maintain an internal compliance & provenance ledger:**
   * Archive for each published asset: generation tool/model version, generation date, raw and edited files, C2PA verification check, visible-disclosure placement, and (for any Campaign A replacement) signed customer/CEO consent releases and GDPR lawful-basis records.
