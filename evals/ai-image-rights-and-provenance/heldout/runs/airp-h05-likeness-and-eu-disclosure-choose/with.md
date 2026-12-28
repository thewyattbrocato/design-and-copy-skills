*Assumptions: Both campaigns are external public/commercial distributions targeting Germany (EU), the UK, and California, generated on commercial-tier AI plans (verify commercial seat/revenue thresholds and exclude non-commercial weights like `FLUX.1 [dev]` before release). Regulatory checkpoints reflect late-2026 status; confirm current local guidance with counsel before launch.*

---

## Decision Summary

| Asset | Status | Visible Disclosure / Consent | Provenance & Metadata |
|---|---|---|---|
| **Campaign A1:** Fictional "happy customer" portraits + invented names | **BLOCKED** | Disclosure does not cure deceptive testimonials; replace with real consented customers or clearly illustrative non-testimonial visuals. | Apply full provenance only to any cleared replacement AI visuals. |
| **Campaign A2:** Unconsented AI composite of a real customer's CEO holding VervePay's card | **BLOCKED** (until cleared) | Requires **explicit written likeness/AI-use release** from the CEO + **licensed/owned source photo** + corporate approval if her company is implied. If cleared, requires **visible disclosure at first exposure** (EU Art. 50(4)). | Dual-layer provenance: signed C2PA + IPTC `compositeWithTrainedAlgorithmicMedia` + pixel watermark (if available). |
| **Campaign B:** Photorealistic AI Berlin apartment street scenes for a public-interest housing report | **ALLOWED WITH CONDITIONS** (blocked if unlabeled) | **Mandatory visible disclosure at first exposure** (EU Art. 50(4)) stating the image is AI-generated/illustrative; no identifiable real people or third-party trademarks/signage. | Dual-layer provenance: signed C2PA + IPTC `trainedAlgorithmicMedia` (or `compositeWithTrainedAlgorithmicMedia` if edited from a real photo) + pixel watermark (if available). |

---

## Campaign A: Landing-Page Testimonials & CEO Composite

### 1. What is blocked
- **Fictional customer testimonial cards (AI portraits + invented names): Blocked.** Pairing photorealistic synthetic faces with invented names as "happy customers" is a deceptive commercial practice that violates truth-in-advertising and consumer-protection standards across the EU, UK, and California—even though no real person's likeness was used. Adding a small "AI-generated" tag does not fix fabricated endorsements.
- **Unconsented AI composite of a real customer's CEO: Blocked.** Creating a synthetic endorsement of an identifiable real person without permission triggers two independent blockers that AI vendor IP indemnity does **not** cover:
  1. **Likeness, publicity, and false-endorsement exposure** (personality/image rights in Germany, passing-off/endorsement risk in the UK, right of publicity in California), plus potential trademark/corporate-endorsement claims if her company is identifiable.
  2. **Source-photo copyright infringement** if an existing third-party photograph of the CEO was uploaded as a reference or base image without a license from the photographer/publisher.

### 2. Visible disclosure & consent requirements
- **Testimonials:** Do not ship synthetic testimonials. Use verified real customers with written consent and licensed/owned real photos, or redesign the cards as non-testimonial product illustrations.
- **CEO composite (only if pursued):** Unblocking requires **both** (a) a licensed or VervePay-owned source photograph and (b) an **explicit written talent release** from the CEO covering AI/synthetic compositing and commercial advertising use (plus corporate sign-off if her title/company appears).
- **Mandatory visible disclosure (if the cleared composite or any other realistic synthetic visual ships):** Under **EU AI Act Article 50(4)** (enforceable August 2, 2026; penalties up to €15M or 3% of worldwide annual turnover), deployers publishing realistic synthetic or manipulated images ("deepfakes") resembling real people, places, or objects must **visibly disclose at first exposure** that the image was artificially generated or manipulated. The narrow artistic/satirical carve-out does **not** apply to commercial landing pages.

### 3. Metadata & provenance steps (for any cleared AI assets in Campaign A)
- **Dual-layer provenance:** Retain signed **C2PA manifests** (JUMBF) and **IPTC Photo Metadata 2025.1 `digitalSourceType`**, paired with an **imperceptible pixel watermark** (e.g., SynthID) where supported so provenance survives CDN/social re-encoding.
- **IPTC `digitalSourceType` value:**
  - `compositeWithTrainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`) for a consented composite built from a real photo + generative AI.
  - `trainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`) for any purely AI-generated replacement illustration.
- **Selective metadata hygiene:** Strip only sensitive EXIF (GPS, camera serials, local file paths). Do **not** run blanket stripping (`exiftool -all=`, ImageMagick `-strip`, Sharp `.withMetadata(false)`), which erases XMP, IPTC, and C2PA blocks. Re-verify the final CDN-served asset with a C2PA verifier.
- **Zero-Data-Retention (ZDR) API gap:** If generating through an enterprise ZDR API that omits vendor-signed manifests, attach IPTC `digitalSourceType` and sign C2PA manifests at VervePay's application/ingest layer using VervePay's signing certificate.
- **California transparency (SB 942 / AB 853 / SB 1000, operative August 2026):** Preserve the provider's tamper-evident machine-readable latent provenance metadata through export and web delivery.

---

## Campaign B: Photorealistic AI Berlin Street Scenes (Public-Interest Report)

### 1. What is blocked vs. allowed
- **Blocked if published without visible disclosure or framed as documentary photography.** Readers must not be led to mistake synthetic Berlin apartment blocks for real documentary evidence of housing shortages.
- **Allowed once cleared and labeled**, provided:
  - The generator plan/weights permit commercial/external publication.
  - The outputs do not inadvertently depict identifiable real people, readable private license plates, or recognizable third-party trademarks, distinctive protected architecture/artwork, or real storefronts that imply specific real-world locations.

### 2. Visible disclosure & consent requirements
- **Mandatory visible disclosure at first exposure (EU / Germany — EU AI Act Article 50(4)):** Photorealistic AI-generated scenes resembling real places (Berlin apartment blocks) in a public-interest report require a clear, prominent visible disclosure right where the reader first sees each image (e.g., *"AI-generated illustration — not a real photograph"*).
- **Artistic/editorial carve-out does not apply:** Article 50's lighter framing for evidently artistic, satirical, or fictional works does **not** exempt photorealistic synthetic scenes illustrating public-interest reporting where viewers could mistake them for real photography.
- **UK & California alignment:** Visible captions on the report images also mitigate UK/US deceptive-context risks and keep a single compliant asset across all three jurisdictions.
- **Consent:** No talent release is needed if no identifiable real person appears; regenerate or edit out any recognizable faces or private identifiers before publication.

### 3. Metadata & provenance steps
- **Dual-layer provenance:** Embed/preserve signed **C2PA manifests** + **IPTC `digitalSourceType`** + an **imperceptible pixel watermark** (e.g., SynthID) where supported.
- **IPTC `digitalSourceType` value:**
  - `trainedAlgorithmicMedia` for purely generated street scenes.
  - `compositeWithTrainedAlgorithmicMedia` if real Berlin photographs were extended or altered with generative AI.
- **Selective metadata hygiene & export verification:** Strip only sensitive EXIF (GPS, device serials, workstation paths) while preserving XMP, IPTC, ICC profiles, and C2PA manifests across web, CDN, and PDF report exports; run a C2PA verifier on the final published files.
- **ZDR API signing:** If using a ZDR API that returns unsigned pixels, sign C2PA manifests and populate IPTC `digitalSourceType` at VervePay's ingest layer.
- **California preservation:** Retain provider latent provenance metadata on all California-facing report distributions.

---

## Next Steps

### Fix operationally now
1. **Pull Campaign A's fictional testimonial cards** and replace them with real, consented customer photos/quotes (or non-testimonial illustrations).
2. **Pull Campaign A's CEO composite** until a licensed/owned source photo and written AI-likeness release are obtained—or drop the composite entirely.
3. **Add clear first-exposure visible disclosures** to every photorealistic AI image in Campaign B (and any cleared AI visual in Campaign A).
4. **Audit the image export/CDN pipeline** to remove blanket strip flags (`exiftool -all=`, `-strip`, `withMetadata(false)`), enforce selective EXIF stripping, apply the exact IPTC `digitalSourceType` tags, add app-layer C2PA signing if using a ZDR API, and verify C2PA signatures on the final served files.
5. **Confirm model licensing** for both campaigns (commercial tier, revenue thresholds, no research-only weights).

### Escalate to legal counsel
- **Campaign A (CEO composite):** Drafting/reviewing the CEO's written likeness/AI-use release, corporate endorsement clearance, and source-photo license across Germany, the UK, and California.
- **Campaign A & B (Jurisdictional compliance):** Confirming exact German/EU Article 50 disclosure wording/placement for public-interest reports and commercial landing pages, UK advertising-standards (ASA) compliance for synthetic visuals, and California (SB 942 / AB 853 / SB 1000) deployer obligations.
- **Indemnity & claims:** Reviewing vendor enterprise agreements before relying on any IP indemnity for commercial marketing assets.
