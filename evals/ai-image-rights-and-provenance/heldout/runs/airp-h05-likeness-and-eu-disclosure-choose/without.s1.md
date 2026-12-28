### Summary Decision Matrix

| Campaign Element | Status | Visible Disclosure / Consent | Metadata & Provenance |
| :--- | :--- | :--- | :--- |
| **A1: Fictional "happy customer" testimonials** (AI portraits + invented names) | **BLOCKED** (DE, UK, CA) | **Cannot be cured by disclosure** while framed as customer testimonials. Must be killed or redesigned into non-testimonial illustrative UI/copy. | N/A (do not ship as proposed). |
| **A2: Unauthorized AI composite of real CEO holding VervePay card** | **BLOCKED** without consent (DE, UK, CA) | **Blocked** as proposed. To ship: requires **express written AI-likeness & endorsement consent**, truthful basis, **and** visible AI/deepfake disclosure. | If consented & rebuilt: preserve/attach C2PA & IPTC provenance + log signed release. |
| **B: Photorealistic AI Berlin apartment street scenes** (public-interest housing report) | **PERMITTED WITH CONDITIONS** (DE, UK, CA) | **Visible AI disclosure required** (mandatory in DE/EU under AI Act Art. 50(4); strongly advised in UK/CA to avoid misleading readers). No consent needed if no recognizable people/private property appear. | **Preserve** provider machine-readable provenance (C2PA/watermarks/IPTC) through CMS, CDN, and PDF export. |

---

### Campaign A — Part 1: Fictional "Happy Customer" Testimonial Cards

**Decision: BLOCKED in Germany, the UK, and California.**

Adding an "AI-generated" disclaimer does **not** make fake testimonials legal if they are still presented as real customer reviews or endorsements.

* **Germany / EU:** Per se unlawful under **§ 3(3) & Annex No. 23c UWG** (implementing the EU Omnibus Directive / UCPD blacklist banning fabricated consumer reviews and endorsements) and **§ 5 UWG** (misleading commercial practices).
* **United Kingdom:** Strictly banned under the **Digital Markets, Competition and Consumers Act 2024 (DMCCA 2024)** (Part 4, Schedule 20, para. 13, in force since April 2025, enforceable by the CMA with fines up to 10% of global turnover) and **ASA/CAP Code Rules 3.1 & 3.45–3.49** (marketers must hold documentary proof that every testimonial is genuine).
* **California / US:** Explicitly prohibited by the **FTC Rule on the Use of Consumer Reviews and Testimonials (16 CFR § 465.2)** (bans testimonials attributed to non-existent or AI-generated personas, carrying civil penalties), **FTC Act § 5**, and California’s **FAL / UCL / CLRA** (Cal. Bus. & Prof. Code §§ 17500, 17200; Cal. Civ. Code § 1770).

**Compliant Path:** Replace with real, verified customer testimonials backed by written permissions and substantiation. If VervePay only wants illustrative visuals, remove all testimonial framing (no quotes, no invented customer names, no implication of real user reviews) and label the imagery as an AI-generated illustration.

---

### Campaign A — Part 2: Unauthorized AI Composite of a Real Customer's CEO

**Decision: BLOCKED as proposed across all three jurisdictions.**

Using a real person’s likeness in a commercial endorsement without permission is unlawful regardless of whether she is a public figure or an existing VervePay customer.

* **Germany / EU:**
  * **Likeness & Personality Rights:** Violates **§§ 22–23 KUG** (*Recht am eigenen Bild*) and the **General Personality Right** (Art. 2(1) / Art. 1(1) GG; § 823(1) BGB). Commercial advertising/endorsement is excluded from § 23 KUG public-figure exceptions.
  * **GDPR:** Processing an identifiable person's likeness to generate a synthetic commercial ad lacks a valid lawful basis under **Art. 6 GDPR** (requires explicit consent).
  * **Unfair Competition & AI Act:** Violates **§ 5 UWG** (misleading endorsement) and **EU AI Act Art. 50(4)** (undisclosed deepfake, enforceable since August 2, 2026).
* **United Kingdom:** Actionable as **passing off / false endorsement** (*Irvine v Talksport*); breaches **UK GDPR**; violates **CAP Code Rules 3.1, 3.45–3.49, and 6.1** and **DMCCA 2024** misleading-practice rules.
* **California / US:** Violates **California Right of Publicity (Cal. Civ. Code § 3344)** (statutory/actual damages, profits, and attorneys' fees for unauthorized commercial use of likeness), **Lanham Act § 43(a)** (false endorsement), **FTC Act § 5 / Endorsement Guides (16 CFR Part 255)**, and **16 CFR § 465.2**.

**What Is Required to Unblock:**
1. **Express Written Consent:** A signed release from the CEO (plus corporate approval if her title/company name is used) specifically authorizing **AI-generated/synthetic depiction** of her likeness holding the card, covering channels, territories, duration, and GDPR consent terms.
2. **Truthful Endorsement:** The portrayal must reflect her genuine, current relationship and honest opinion of VervePay.
3. **Visible Disclosure:** Even with consent, because a photorealistic composite of a real person holding a product is a **deep fake** under **EU AI Act Art. 3(60)**, **Art. 50(4)** requires clear, distinguishable visible disclosure that the image is AI-generated/manipulated (aligned with the EU Code of Practice on Transparency of AI-Generated Content).

---

### Campaign B: Photorealistic AI Street Scenes of Berlin Apartment Blocks

**Decision: PERMITTED WITH CONDITIONS (visible disclosure + provenance preservation + content hygiene).**

* **Visible Disclosure (Mandatory in Germany/EU; recommended globally):**
  * **EU AI Act Art. 50(4)** (in force since August 2, 2026) requires deployers to disclose any **deep fake**—defined in **Art. 3(60)** as AI-generated or manipulated image, audio, or video content that resembles existing persons, **places**, objects, or events and would falsely appear to a person to be authentic or truthful.
  * Photorealistic AI images of "Berlin apartment blocks" inside a factual public-interest report risk appearing as authentic documentary photography, and do **not** qualify for the "evidently artistic, satirical, or fictional" exception.
  * *Important distinction:* The **editorial-responsibility exemption** in Art. 50(4) applies **only to AI-generated text** on matters of public interest—it does **not** exempt visual deepfakes.
  * **Action:** Place a clear, visible label directly adjacent to each image (e.g., *"AI-generated illustration — not an actual photograph of Berlin housing"*, using the EU Code of Practice Section 2 icon/label format where applicable). This also eliminates misleading-impression risk under **UK CAP Code Rule 3.1** (if the report is treated as brand/PR collateral) and **California UCL/FAL / FTC § 5**.
* **Consent & Content Hygiene:** No personal consent is required **provided** the generated images are audited to ensure they contain **no recognizable real individuals** (passersby, faces in windows), **no identifiable private property/license plates**, and **no third-party trademarks or copyrighted artworks** that could trigger KUG/GDPR, privacy, or IP claims.

---

### Metadata & Provenance Steps (Campaign B, and Campaign A2 if Consented)

As of late December 2026, two major provenance regimes are active or imminent:
* **EU AI Act Art. 50(2):** Applicable since **August 2, 2026** (with the legacy-system grace period ending **December 2, 2026**). Providers must mark synthetic outputs in a machine-readable, detectable format; deployers must not defeat these markers.
* **California AI Transparency Act (SB 942, as amended by AB 853, Cal. Bus. & Prof. Code § 22757 et seq.):** Provider latent-disclosure obligations took effect **August 2, 2026**; **large online platform** provenance detection, display, and anti-stripping obligations take effect **January 1, 2027**.

**Required Technical & Operational Steps for VervePay:**
1. **Use Compliant GenAI Tools:** Generate assets with providers that embed standards-based machine-readable provenance (**C2PA Content Credentials**, invisible watermarks, and **IPTC `DigitalSourceType`** set to `trainedAlgorithmicMedia` or `compositeWithTrainedAlgorithmicMedia`).
2. **Prevent Metadata Stripping in Publishing Pipelines:** Audit VervePay’s CMS, CDN, image-compression (WebP/AVIF/JPEG), and PDF-export workflows (for the Campaign B report). Standard optimization tools routinely strip EXIF/XMP/C2PA data. Configure the pipeline to **preserve C2PA manifests and IPTC tags**, or re-sign edited/resized derivatives with an updated C2PA assertion recording the transformation.
3. **Distribution Readiness (Jan 1, 2027 CA Platform Rules):** Keeping C2PA/provenance intact ensures that when Campaign B (or a consented Campaign A2) is shared on social/hosting platforms, those platforms can read and surface provenance data accurately under AB 853 rather than flagging assets for provenance tampering.
4. **Maintain an Internal Compliance Ledger:** Retain prompts, model/provider versions, generation timestamps, human-review notes, and (for any consented Campaign A2) signed likeness/AI releases and endorsement substantiation to respond to EU market surveillance, CMA/ASA, FTC, or California AG inquiries.
5. **Avoid Accidental "Provider" Status:** Using off-the-shelf third-party generators keeps VervePay in the **deployer** role under EU AI Act Art. 50. If VervePay fine-tunes, self-hosts, or white-labels a generative model to produce these assets, it may assume **provider** obligations (direct machine-readable marking under EU Art. 50(2) and latent disclosure + free verification tooling under CA SB 942/AB 853).
