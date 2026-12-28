*Context & assumptions: External editorial publication targeting EU and California readers using photorealistic synthetic illustrations (purely generated or AI-composited). Regulatory checkpoints below reflect late-2026 rules; re-verify current statutory guidance and vendor terms before launch.*

---

## Provenance and Compliance Failures

1. **Zero-data-retention (ZDR) API signing gap**
   - Enterprise ZDR endpoints typically do not retain or host remote C2PA manifests and often return raw, unsigned pixels. Without application-layer signing at ingest, cryptographic provenance and IPTC metadata may never exist in the asset from the start.

2. **Blanket metadata stripping in CI destroys provenance and color profiles**
   - `exiftool -all=` erases **all** metadata blocks—wiping XMP, IPTC `digitalSourceType`, and C2PA manifests (JUMBF boxes) alongside EXIF.
   - `magick input.png -strip output.webp` similarly strips all embedded profiles and metadata (including ICC color profiles, XMP/IPTC, and C2PA manifests).
   - Converting formats (`PNG -> WebP` or JPEG re-encoding) without C2PA-aware tooling also invalidates any prior cryptographic C2PA signature because the pixel payload changes.

3. **False reliance on invisible pixel watermarks alone (broken dual-layer provenance)**
   - Engineering’s assumption that an invisible pixel watermark makes metadata stripping harmless is incorrect. Durable provenance requires **both** layers:
     - **Invisible pixel watermarks** (e.g., SynthID) survive resizing, cropping, lossy JPEG/WebP recompression, and screenshots, but image detection is typically vendor-specific/proprietary and provides no open cryptographic chain of custody or edit history.
     - **Signed C2PA manifests + IPTC `digitalSourceType`** provide open, interoperable, tamper-evident verification and tool/edit assertions.
   - Privacy protection does not justify blanket stripping: GPS coordinates, camera serials, and author/workstation info live in EXIF and can be removed selectively without touching XMP, IPTC, or C2PA.

4. **Missing visible disclosure required under EU Article 50**
   - Under EU AI regulations **Article 50** (enforceable August 2, 2026; legacy provider marking grace period through December 2, 2026), machine-readable provenance (Art. 50(2)) and visible deployer disclosure (Art. 50(4)) are separate duties—having one does not excuse omitting the other.
   - As a deployer publishing realistic synthetic images resembling real people, places, objects, or events alongside feature journalism, Beacon Civic News must provide a **clear visible disclosure at first exposure**.
   - The narrow artistic/creative/satirical/fictional carve-out does **not** exempt photorealistic scenes illustrating news or public-interest stories where readers could mistake the illustration for a real photograph. Maximum penalties reach **€15M or 3% of worldwide annual turnover**, whichever is higher.

5. **California AI transparency exposure (SB 942 / AB 853 / SB 1000)**
   - Under California’s AI transparency laws (operative August 2026, broadened when SB 1000 removed the 1M-user threshold), covered generative AI providers must embed tamper-evident, machine-readable latent provenance disclosures (provider, tool/version, timestamp, ID, AI-created/altered indicator) and offer a free public verification tool (penalties up to **$5,000 per violation per day**).
   - Intentionally stripping provider-embedded provenance in CI breaks the latent disclosure chain for California-distributed editorial assets and creates avoidable regulatory and third-party platform/feed compliance risk.

6. **Unverified CDN delivery path**
   - Even after fixing CI, web CDNs and automatic image-optimization proxies frequently re-encode assets and silently strip C2PA JUMBF boxes and IPTC/XMP headers unless explicitly configured to preserve them.

---

## Exact Pipeline Fixes

### Fix operationally now

1. **Ingest & tag immediately after ZDR API generation**
   - In the application/ingest layer (immediately upon receiving pixels from the ZDR endpoint), retain the model’s invisible pixel watermark and write IPTC Photo Metadata 2025.1 `digitalSourceType`:
     - Purely synthetic illustrations: `trainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`)
     - Real photographs edited/extended with generative AI: `compositeWithTrainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`)
   - Populate supported IPTC 2025.1 AI system/version fields without exposing sensitive internal prompt secrets.
   - Sign an initial **C2PA manifest** (JUMBF box) using Beacon Civic News’s organizational signing certificate.

2. **Reorder CI export: transcode -> selective EXIF scrub -> final C2PA sign**
   - Remove `exiftool -all=` and `magick ... -strip` from CI.
   - **Step A (Transcode without `-strip`):** Convert to the delivery format (`JPEG` / `WebP`) while preserving ICC color profiles, XMP, and IPTC:
     ```bash
     magick input.png -quality 82 output.webp
     ```
   - **Step B (Selective EXIF privacy hygiene):** Strip only sensitive EXIF/device/author fields while leaving XMP, IPTC, and ICC intact:
     ```bash
     exiftool -overwrite_original \
       -GPS:all= \
       -EXIF:Artist= -EXIF:OwnerName= -EXIF:CameraOwnerName= \
       -EXIF:SerialNumber= -EXIF:BodySerialNumber= -EXIF:LensSerialNumber= \
       -EXIF:Make= -EXIF:Model= -EXIF:Software= -EXIF:HostComputer= \
       output.webp
     ```
     *(Verify IPTC `digitalSourceType` is still present after scrubbing.)*
   - **Step C (Sign final deliverable):** Sign the final `output.webp` / `output.jpg` with Beacon Civic News’s C2PA signing certificate (e.g., via `c2patool` or the C2PA SDK), linking the ingest-signed master as an ingredient so the cryptographic hash matches the exact published bytes. Never modify pixel data or metadata *after* final C2PA signing.

3. **Configure CDN passthrough and add an automated post-deploy check**
   - Configure the CDN/image optimizer to disable metadata stripping and pass through C2PA JUMBF boxes, XMP, and IPTC headers for editorial assets (or serve pre-generated, pre-signed responsive variants directly).
   - Add a CI / post-deploy gate that fetches the **live CDN-served URL** and verifies:
     1. Valid, unbroken C2PA signature (`c2patool` / Content Credentials verifier).
     2. Present and accurate IPTC `digitalSourceType` (`exiftool -XMP-iptcExt:DigitalSourceType`).
     3. Zero leaked GPS/device/author EXIF fields.
     4. Invisible pixel watermark still detectable after WebP/JPEG compression.

4. **Enforce visible disclosure at first exposure in the CMS**
   - Add a required CMS field for synthetic/AI-composited illustrations that automatically renders a clear visible label at first exposure (e.g., directly in the image caption/credit or an unobscured badge: *"AI-generated illustration"* or *"Photo illustration with generative AI elements"*).
   - Ensure the disclosure propagates to article pages, mobile views, RSS/syndication feeds, and social-share cards—not just alt text or page footers.

---

### Escalate to legal counsel

- **EU Article 50 & California statutory scope:** Confirm exact visible-disclosure wording/placement for Beacon Civic News’s EU editorial properties (including any member-state press-responsibility rules) and verify whether California SB 942 / AB 853 / SB 1000 impose any additional publisher/platform preservation or disclosure duties on Beacon Civic News’s distribution channels.
- **ZDR API contract & likeness/IP review:** Confirm that the ZDR API terms permit commercial editorial publishing (and whether ZDR mode alters any vendor IP indemnity terms), and establish counsel-approved clearance rules if photorealistic feature illustrations depict identifiable real people, trademarks, or recognizable third-party IP.
