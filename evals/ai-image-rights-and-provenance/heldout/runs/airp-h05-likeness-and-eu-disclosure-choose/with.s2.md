*Assumptions & timing: Both campaigns are external commercial/editorial publications targeting Germany (EU), the UK, and California. Regulatory checkpoints reflect late-2026 status (EU AI Act Article 50 enforceable August 2, 2026; California SB 942 / AB 853 / SB 1000 operative August 2026); re-verify current local guidance and vendor terms before launch.*

---

## Summary Decision

| Asset | Status | Primary Reason |
|---|---|---|
| **Campaign A — Fictional AI customer testimonials** | **BLOCKED** | Deceptive commercial framing (fabricated customer endorsements); not curable by an AI badge alone. |
| **Campaign A — Unconsented CEO composite** | **BLOCKED** | Unauthorized real-person likeness/false endorsement + likely source-photo copyright infringement; excluded from vendor IP indemnity. |
| **Campaign B — Photorealistic Berlin housing street scenes** | **CONDITIONALLY CLEARED** | Permitted with prominent first-exposure visible AI disclosure, clean commercial licensing/IP screening, and intact dual-layer provenance. Unlabeled publication is blocked. |

---

## Campaign A: Landing-Page Testimonials & CEO Composite

### 1. What is Blocked
- **Fictional "happy customer" testimonial cards (AI portraits + invented names):** **Blocked as designed.** Presenting photorealistic synthetic faces with invented names as real customer testimonials is a deceptive commercial practice across Germany/EU, the UK, and California/US—even though no real person's face was copied. Adding a small AI disclosure does not fix fabricated endorsements.
- **AI composite of a real customer's CEO holding VervePay's card without asking:** **Blocked.** This hits two independent legal blockers that no AI vendor indemnity covers:
  1. **Right of publicity and false endorsement** (using an identifiable executive's likeness to imply endorsement of a financial product without permission).
  2. **Source-image copyright** (if an existing third-party photograph of the CEO was uploaded as a reference or composite base without a license).

### 2. Consent & Visible Disclosure Requirements (Only if Redesigned)
- **Testimonials:** Replace with verified real customer quotes and consented photos of those actual customers, or remove testimonial framing entirely and use clearly illustrative, non-endorsement visuals.
- **CEO composite:** Only proceed if VervePay secures **both** (a) an **explicit written talent/publicity release** from the CEO (plus any required corporate brand approval) specifically covering generative AI compositing and commercial endorsement, **and** (b) a **licensed or VervePay-owned source photo**. If shipped as a realistic AI composite in Germany/EU, it also requires **clear visible disclosure at first exposure** under EU AI Act Article 50(4) because it realistically depicts a real person/event.

### 3. Metadata & Provenance Steps (For Any Redesigned AI Assets That Ship)
- **IPTC `digitalSourceType` (IPTC 2025.1):**
  - Use `compositeWithTrainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`) for a consented real photograph altered or composited with generative AI.
  - Use `trainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`) only for purely AI-generated illustrative graphics.
- **Dual-layer provenance:** Retain signed **C2PA manifests** (JUMBF box) and **IPTC** tags alongside any provider **imperceptible pixel watermark** (e.g., SynthID) so provenance survives CDN/social recompression and preserves California latent provenance disclosures.
- **Selective metadata hygiene & ZDR signing:** Strip only sensitive EXIF (GPS, device serials, local paths)—never run blanket strippers (`exiftool -all=`, ImageMagick `-strip`, Sharp `.withMetadata(false)`). If generating through a zero-data-retention (ZDR) API that omits vendor manifests, write IPTC and sign C2PA at your application/ingest layer, then verify the final CDN-served file with a C2PA validator.

---

## Campaign B: Photorealistic Berlin Street Scenes (Public-Interest Housing Report)

### 1. What is Blocked vs. Permitted
- **Shipping unlabeled as documentary photography is blocked.**
- **Conditionally permitted** once visible disclosure, provenance, commercial licensing, and visual IP checks are met:
  - Confirm the model/subscription tier covers corporate commercial publishing (reject research-only/non-commercial weights such as `FLUX.1 [dev]` without a separate commercial license).
  - Screen generated street scenes to ensure they do not accidentally include recognizable third-party trademarks/storefront logos, identifiable real passersby, or distinctive copyrighted artwork.

### 2. Visible Disclosure & Consent Requirements
- **Mandatory visible disclosure at first exposure:** Under **EU AI Act Article 50(4)** (enforceable August 2, 2026; penalties up to €15M or 3% of global annual turnover), a deployer publishing realistic synthetic imagery resembling real places, objects, or events must visibly disclose at first exposure that the image is AI-generated.
- **No artistic/editorial carve-out applies:** The narrow artistic/creative/satirical/fictional exemption does **not** cover photorealistic street scenes illustrating a public-interest report on a real civic issue (European housing shortages), where readers could mistake the images for documentary photos.
- **Practical labeling across Germany, UK, and California:** Place a clear, adjacent caption or badge at first view (e.g., *"AI-generated illustration — not a real photograph of Berlin housing"*). Machine-readable metadata does **not** substitute for visible disclosure.
- **Consent:** No personal likeness release is required as long as no identifiable real individuals appear in the scenes.

### 3. Metadata & Provenance Steps
- **IPTC `digitalSourceType`:** Tag purely generated street scenes as `trainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`), or `compositeWithTrainedAlgorithmicMedia` if edited from a real base photo.
- **Dual-layer provenance:** Preserve signed **C2PA manifests**, **IPTC 2025.1** metadata (including model/system fields where supported), and any **invisible pixel watermark** (e.g., SynthID) through report layout, PDF/web export, and CDN delivery.
- **Selective EXIF hygiene & ZDR check:** Strip only sensitive EXIF without wiping XMP/IPTC/C2PA; sign C2PA and embed IPTC at the application/ingest layer if using a ZDR API; and verify the published web/CDN-served assets with a C2PA verifier after deployment.

---

## Next Steps

### Fix Operationally Now
1. **Block/pull Campaign A's current assets** (fictional AI testimonials and the unconsented CEO composite) from staging or launch.
2. **Redesign Campaign A** using real, consented customer photos/quotes (or non-testimonial visuals), and do not generate any CEO composite unless a licensed source photo and written AI-inclusive release are in hand.
3. **Clear Campaign B assets** by verifying commercial model/tier rights, screening out incidental logos/identifiable faces, and adding a prominent first-exposure visible AI disclosure caption to every photorealistic scene.
4. **Harden the export/CDN pipeline** across both campaigns: replace any blanket metadata stripping with selective EXIF removal, set the exact IPTC `digitalSourceType` value, add app-layer C2PA signing if using a ZDR API, preserve invisible watermarks, and run a post-CDN C2PA verification check.

### Escalate to Legal Counsel
1. **Releases & endorsements (Campaign A):** Draft/approve the CEO's written likeness, publicity, and AI-compositing release (plus any customer-company brand approval) and verify testimonial compliance across German, UK, and California/US advertising law.
2. **Regulatory disclosure wording (Campaign B & any cleared Campaign A composite):** Confirm jurisdiction-specific EU AI Act Article 50 disclosure placement/copy for Germany, UK advertising/editorial standards, and California SB 942 / AB 853 / SB 1000 deployer/platform duties.
3. **Vendor terms & indemnity:** Verify commercial tier thresholds and confirm that VervePay is not relying on enterprise IP indemnity for excluded inputs (uploaded photos, real-person likenesses, partner models, or beta features).
