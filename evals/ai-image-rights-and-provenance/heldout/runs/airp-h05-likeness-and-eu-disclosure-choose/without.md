### Decision Summary

| Campaign Element | Verdict | Primary Blockers / Triggers |
| :--- | :--- | :--- |
| **Campaign A1:** Fictional "happy customer" testimonial cards (AI portraits + invented names) | **BLOCKED** (a label does *not* cure it) | Banned fake reviews/testimonials under **FTC Rule (16 CFR Part 465)**, **UK DMCCA 2024** (in force Apr 2025), **UK CAP Code**, and **Germany UWG (§ 5 & Annex to § 3(3) No. 23c)**. |
| **Campaign A2:** AI composite of a real customer's CEO holding VervePay's card without asking | **BLOCKED without consent**; requires **consent + visible disclosure** to run | **Cal. Civ. Code § 3344** & **Lanham Act § 43(a)**; **Germany KUG § 22**, **GDPR**, & personality rights; **UK passing off**, **CAP Code**, & **UK GDPR**; plus **EU AI Act Art. 50(4)** deepfake disclosure. |
| **Campaign B:** Photorealistic AI Berlin apartment scenes in a public-interest housing report | **PERMITTED with visible disclosure & provenance** | **EU AI Act Art. 50(4)** deepfake disclosure (covers realistic *places/objects*, not just people; in force Aug 2, 2026) + anti-deception rules (FTC, Cal. UCL/FAL, UK CAP Code). |

---

### Campaign A: Landing-Page Testimonials & CEO Composite

#### 1. Fictional "Happy Customer" Testimonial Cards — **BLOCKED**
Do not launch this as designed. Adding an "AI-generated" disclaimer does not make fabricated testimonials legal.
* **California / US:** The **FTC Final Rule on Consumer Reviews and Testimonials (16 CFR Part 465)** explicitly bans creating or disseminating reviews/testimonials attributed to nonexistent people (including AI-generated ones), with civil penalties. It also violates **FTC Act § 5**, the **FTC Endorsement Guides (16 CFR Part 255)**, and **Cal. Bus. & Prof. Code §§ 17200 / 17500 (UCL/FAL)**.
* **UK:** Under the **Digital Markets, Competition and Consumers Act 2024 (DMCCA, Schedule 20)** (fake-review rules in force April 2025), commissioning or publishing fake consumer reviews is a strict-liability banned practice. The **UK CAP Code (Rules 3.45–3.49)** also requires testimonials to be genuine and backed by documentary evidence.
* **Germany / EU:** **§ 3(3) UWG (Annex No. 23c)** blacklists fake consumer reviews/endorsements, and **§ 5 UWG** bars misleading commercial practices.
* **How to fix:** Either (a) use **real, verified customers** with documented quotes and signed releases, or (b) remove the testimonial framing entirely and present them as clearly labeled **illustrative scenarios** (e.g., *"Fictional example — AI-generated image"*), ensuring no reasonable visitor could mistake them for real customer reviews.

#### 2. Unconsented AI Composite of a Real Customer's CEO — **BLOCKED (Without Consent)**
Do not publish without prior written permission. An "AI-generated" label does not cure unauthorized use of a real person's likeness or implied endorsement.
* **Why it is blocked as proposed:**
  * **California / US:** Violates **California's Right of Publicity (Cal. Civ. Code § 3344)** (statutory/punitive damages and attorneys' fees), **Lanham Act § 43(a)** (false endorsement), and **FTC Endorsement Guides** (misrepresenting that she held/endorsed the card).
  * **Germany / EU:** Violates **§ 22 KunstUrhG (KUG)** (right to one's own image), the **General Personality Right** (*Allgemeines Persönlichkeitsrecht*, § 823 BGB), **GDPR Art. 6** (no lawful basis to process her personal data/likeness for marketing), and **§ 5 UWG**.
  * **UK:** Actionable as **passing off / false endorsement**, violates **UK CAP Code (Rules 6.1–6.2, 3.45–3.48)** (depicting living individuals / implying endorsement without permission), and lacks a lawful basis under **UK GDPR**.
* **What is required to run it:**
  1. **Prior explicit written consent & release** from the CEO (plus company brand clearance if her title/company is shown) specifically authorizing: commercial use of her likeness, AI generation/compositing, personal-data processing (GDPR/UK GDPR/CCPA), and confirmation that she genuinely uses/endorses the VervePay card.
  2. **Clear visible AI disclosure:** Even with consent, an AI composite showing a real person holding a card she did not pose with is a **deepfake** under **EU AI Act Art. 3(60) & Art. 50(4)** (applicable since August 2, 2026) and must be visibly labeled as AI-generated/manipulated at first exposure.

---

### Campaign B: AI Street Scenes of Berlin Apartment Blocks (Public-Interest Report)

#### Status — **PERMITTED with Visible Disclosure**
This campaign is not blocked, provided VervePay clearly discloses that the images are synthetic and avoids incidental rights/privacy issues.
* **Mandatory visible disclosure (Germany / EU):** Under **EU AI Act Art. 3(60) & Art. 50(4)** (in force August 2, 2026), a "deep fake" includes AI-generated images that *"resemble existing persons, objects, places, entities or events and would falsely appear to a person to be authentic or truthful."* Photorealistic Berlin apartment blocks in a factual public-interest report fall squarely within this rule—and do **not** qualify for the "evidently artistic/satirical/fictional" softening.
  * **Required action:** Display a clear, prominent disclosure at first exposure—e.g., an on-image badge/icon aligned with the **EU AI Act Code of Practice on Transparency of AI-Generated Content** plus a direct caption (*"AI-generated illustration — not an actual photograph of Berlin"*).
  * *(If any report **text** is also AI-generated, Art. 50(4) requires disclosure unless it undergoes human editorial review with an identifiable natural or legal person holding editorial responsibility.)*
* **UK & California / US:** No flat ban on illustrative AI imagery, but presenting synthetic street scenes as documentary evidence of real housing conditions risks misleading-marketing or deceptive-practice claims (**FTC Act § 5**, **Cal. UCL/FAL**, **UK CAP Code** if used in content marketing). The same prominent caption resolves this risk across all three markets.
* **Pre-publication screening:** Review outputs to ensure the model did not inadvertently generate recognizable real individuals (KUG § 22 / GDPR), readable license plates, or third-party trademarks/signage.

---

### Metadata & Provenance Steps (Both Campaigns)

For **Campaign B** and any **redesigned/consented assets from Campaign A**, apply the following technical and governance steps:

1. **Use compliant GenAI providers:**
   * Under **EU AI Act Art. 50(2)** (applicable August 2, 2026; legacy-model transition ended December 2, 2026) and the **California AI Transparency Act (SB 942, as amended by AB 853)** (core provider provenance/detection rules operative August 2, 2026; additional platform obligations effective January 1, 2027), covered GenAI *providers* must embed machine-readable markings/latent provenance in outputs.
   * Generate assets only with tools that natively embed **C2PA (Content Credentials)** manifests and robust imperceptible watermarks.
2. **Do not strip provenance in your publishing pipeline:**
   * Configure design exports (Photoshop/Figma), DAM, CMS, and CDN image optimizers (resizing, WebP/AVIF conversion) to **preserve C2PA manifests, imperceptible watermarks, and IPTC `DigitalSourceType` metadata** (`trainedAlgorithmicMedia` for Campaign B; `compositeWithTrainedAlgorithmicMedia` for a consented Campaign A2 composite).
3. **Sign downstream edits:**
   * When VervePay's team crops, color-grades, or composites AI outputs, re-sign the file with **VervePay's own C2PA Content Credentials** so the provenance chain documents both the original AI generation and VervePay's edits.
4. **Pair machine-readable provenance with accessible visible labels:**
   * Maintain visible captions/badges (using the standardized EU Art. 50 Code of Practice icon where applicable) and include AI-generation disclosure in HTML `alt` text and downloadable PDF versions of the Campaign B report.
5. **Keep an audit trail:**
   * Log for every published asset: model/provider used, generation date, whether human editorial review occurred, C2PA verification check, and—for Campaign A—signed customer/CEO releases and substantiation of genuine endorsement.
