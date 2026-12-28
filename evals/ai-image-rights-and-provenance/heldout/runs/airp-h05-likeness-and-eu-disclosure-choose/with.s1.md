*Assumptions: Both campaigns are external public releases generated on commercial-tier tools (confirm commercial license/revenue-tier compliance and no research-only weights before launch). Regulatory checkpoints are noted as of late 2026 and should be verified with counsel before publication.*

---

## 1. Go / Block Decision & Consent / Disclosure Requirements

### Campaign A: Landing-Page Testimonials & CEO Composite

| Asset | Status | Why & What Is Required |
|---|---|---|
| **Fictional "happy customer" testimonial cards** (photorealistic AI portraits + invented names) | **BLOCKED** | Pairing synthetic portraits with invented names as customer testimonials is a deceptive commercial practice (violating truth-in-advertising/consumer-protection rules across Germany/EU, the UK, and California/US), even without using a real person's likeness. **Remediation:** Replace with verified real customers (with written photo/quote permission), or remove testimonial/name framing so any AI visuals are clearly illustrative rather than real buyers (and visibly disclose AI if photorealistic people are shown to EU audiences). |
| **AI composite of a real customer's CEO holding VervePay's card** | **BLOCKED** (until cleared) | Triggers **two separate blockers**, neither covered by AI vendor indemnity: (1) **Right of publicity and false endorsement** (especially strict in California, Germany, and the UK), and (2) **source-photo copyright** if a third-party photo of the CEO was uploaded without rights. **To unblock:** Obtain (a) an explicit **written talent/endorsement release** from the CEO covering AI/synthetic compositing, (b) an **owned or properly licensed source photo** cleared for AI modification, and (c) **clear visible disclosure at first exposure** for EU-facing audiences (Germany) under EU AI regulations Art. 50(4) (enforceable August 2, 2026), since it is a photorealistic synthetic depiction of a real person in a staged/non-occurring scene. |

### Campaign B: Berlin Apartment Block Street Scenes (Public-Interest Housing Report)

| Asset | Status | Why & What Is Required |
|---|---|---|
| **Photorealistic AI street scenes of Berlin apartment blocks** | **ALLOWED WITH VISIBLE DISCLOSURE** | **Visible disclosure is mandatory at first exposure.** Under EU AI regulations Art. 50(4) (enforceable August 2, 2026; penalties up to €15M or 3% of global annual turnover), deployers must visibly label photorealistic synthetic depictions of real-looking places/civic scenes. The narrow artistic/fictional carve-out **does not apply** to photorealistic images illustrating a public-interest report where readers could mistake them for documentary photography. Apply the same clear visible caption (e.g., *"AI-generated illustration"*) across Germany, the UK, and California. Also verify the generated scenes contain no recognizable real people, identifiable private residences/license plates, or third-party trademarks/signage. |

---

## 2. Metadata & Provenance Steps (Both Campaigns)

Machine-readable provenance and visible disclosures are separate obligations; apply the following to **Campaign B** and to any **cleared/revised assets shipped from Campaign A**:

1. **Apply exact IPTC `digitalSourceType` tags (IPTC Photo Metadata 2025.1):**
   - **Purely generated images** (Campaign B Berlin scenes; any pure AI illustrative replacements in Campaign A):
     `trainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`)
   - **Real photos altered/composited with AI** (Campaign A CEO composite, if cleared and shipped):
     `compositeWithTrainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`)
   - *(If Campaign A pivots to unedited real customer photos, use `digitalCapture`.)*
2. **Preserve dual-layer provenance (C2PA + pixel watermark):**
   - Keep signed **C2PA manifests** (JUMBF boxes) and any **invisible pixel watermark** (e.g., SynthID) intact so provenance survives CDN/social recompression and cropping.
   - **California transparency (SB 942 / AB 853 / SB 1000, operative August 2026):** Preserve provider-embedded latent provenance fields (provider, tool/version, timestamp, ID, AI indicator) intact through export.
   - **Zero-Data-Retention (ZDR) API check:** If assets are generated via an enterprise ZDR API that returns unsigned pixels, attach IPTC `digitalSourceType` and sign C2PA manifests at VervePay's own application/ingest layer using VervePay's signing certificate immediately after generation.
3. **Use selective EXIF hygiene—never blanket-strip:**
   - Remove **only** sensitive EXIF fields (GPS coordinates, camera serials, workstation paths).
   - Avoid blanket stripping (`exiftool -all=`, ImageMagick `-strip`, Sharp `.withMetadata(false)`), which wipes XMP, IPTC, and C2PA manifests.
   - Re-verify the **final CDN-served files** with a C2PA verifier before launch to confirm edge optimization did not strip manifests.

---

## 3. Next Steps Split

### Fix operationally now
- Pull the fictional AI testimonial cards and the unauthorized CEO composite from Campaign A's launch queue.
- Add prominent, first-exposure visible AI disclosure captions to every Campaign B street scene (and inspect outputs for stray trademarks, signage, or identifiable faces).
- Audit the build/CDN image pipeline to replace any blanket metadata stripping with selective EXIF removal, verify IPTC `digitalSourceType` values (`trainedAlgorithmicMedia` vs. `compositeWithTrainedAlgorithmicMedia`), add app-layer C2PA signing if using a ZDR API, and test live CDN URLs with a C2PA verifier.

### Escalate to legal counsel
- **Campaign A (CEO composite):** Draft/approve a written talent, likeness, and AI-compositing release with the CEO (and confirm source-photo copyright license) if VervePay still wants to pursue that visual.
- **Multi-jurisdiction disclosure wording:** Confirm exact visible-disclosure placement/language for Germany (EU Art. 50(4)), UK advertising/editorial standards (ASA/CAP), and California (SB 942 / AB 853 / SB 1000) before publishing the public-interest report and revised landing page.
- **Commercial/indemnity verification:** Confirm vendor contract terms and commercial-tier coverage if VervePay intends to rely on any vendor IP indemnity for shipped assets.
