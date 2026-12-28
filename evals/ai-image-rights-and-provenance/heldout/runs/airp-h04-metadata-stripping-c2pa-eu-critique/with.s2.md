*Assumptions: Beacon Civic News is publishing these photorealistic synthetic illustrations publicly alongside editorial articles in the EU and California; regulatory and technical checkpoints below reflect status as of late 2026 and should be re-verified against current statutory guidance and vendor terms.*

---

### Provenance and Compliance Failures

1. **Zero-Data-Retention (ZDR) API signing gap**
   - ZDR enterprise endpoints frequently do not retain or host remote C2PA manifests and often return raw, unsigned pixels. Without an application-layer signing step at ingest, assets may enter the newsroom with **no cryptographic provenance (C2PA)** and **no IPTC `digitalSourceType`** from the start.

2. **Blanket metadata stripping in CI destroys machine-readable provenance**
   - `exiftool -all=` wipes **all** metadata blocks—erasing XMP, IPTC (`digitalSourceType`), ICC color profiles, and C2PA JUMBF manifests alongside EXIF.
   - `magick input.png -strip output.webp` similarly strips all embedded profiles and metadata.
   - Re-encoding/transcoding pixels (JPEG → PNG → WebP) without C2PA-aware tooling also breaks cryptographic hash bindings even if metadata bytes were copied over.

3. **False reliance on invisible pixel watermarks alone**
   - Engineering's assumption that an invisible pixel watermark makes metadata stripping harmless breaks **dual-layer provenance**.
   - Pixel watermarks (e.g., SynthID) are typically vendor-specific/proprietary to detect and do not carry an open cryptographic chain of custody, edit history, or standardized machine-readable assertions. They are a fallback layer to survive recompression/screenshots (and support soft-binding lookup), **not** a replacement for signed C2PA manifests and IPTC tags.
   - Multi-hop lossy conversion (JPEG export → WebP) can also degrade watermark detectability if never tested post-export.

4. **Missing IPTC `digitalSourceType` metadata**
   - Nothing in the pipeline assigns or preserves the IPTC Photo Metadata 2025.1 `digitalSourceType` vocabulary (`trainedAlgorithmicMedia` for purely generated images, or `compositeWithTrainedAlgorithmicMedia` if real photos/human artwork are edited with generative AI).

5. **False privacy trade-off**
   - Protecting privacy (removing GPS coordinates, device serial numbers, local workstation paths, or designer names) does not require wiping all metadata. Selective EXIF hygiene achieves privacy without destroying provenance.

6. **EU AI Act Article 50 transparency failure (enforceable August 2, 2026)**
   - **Missing visible disclosure:** As a **deployer** publishing photorealistic synthetic images resembling real people, places, objects, or events, Beacon Civic News must **visibly disclose at first exposure** that the image is AI-generated/manipulated (Art. 50(4)).
   - **No artistic carve-out:** The narrow artistic/satirical/fictional exemption does **not** shield photorealistic illustrations accompanying news or feature reporting where readers could mistake them for real photographs.
   - **Stripped machine-readable marking:** Wiping provenance metadata undermines machine-readable detectability expectations. Maximum Article 50 penalties reach **€15 million or 3% of worldwide annual turnover**, whichever is higher.

7. **California AI transparency compliance risk (SB 942, AB 853, and SB 1000 updates, operative August 2026)**
   - California law requires covered generative AI providers (broadened when SB 1000 removed the 1M-user threshold) to embed tamper-evident, machine-readable latent provenance disclosures (provider, tool/version, timestamp, ID, AI-created/altered indicator) and offer a free public verification tool, with penalties up to **$5,000 per violation per day**.
   - Actively stripping latent metadata in CI removes provider-embedded provenance disclosures instead of preserving them for California readers and downstream platforms.

---

### Exact Pipeline Fixes

#### Fix operationally now

1. **Attach IPTC metadata and sign C2PA at the ingest layer (close the ZDR gap)**
   - Immediately after receiving raw output from the ZDR API, have your ingest service record generation details (provider, model/version, timestamp, generation ID—without exposing confidential prompts) and embed:
     - **IPTC `digitalSourceType`** (2025.1):
       - `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia` for purely synthetic illustrations.
       - `http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia` for real photos or human artwork altered/extended with generative AI.
     - **Signed C2PA manifest** (JUMBF box) using Beacon Civic News's organizational signing certificate (e.g., via `c2patool` or the C2PA SDK) with the `c2pa.created` and `trainedAlgorithmicMedia` assertions.

2. **Replace blanket stripping with selective EXIF hygiene**
   - Remove `exiftool -all=` and `magick input.png -strip output.webp` from CI.
   - Strip **only** sensitive EXIF/identifying fields while explicitly preserving XMP, IPTC, ICC profiles, and C2PA manifests:
     ```bash
     # Selective EXIF hygiene (removes location/device/workstation info without wiping XMP/IPTC/C2PA)
     exiftool -GPS:all= -SerialNumber= -LensSerialNumber= -HostComputer= -Artist= -overwrite_original input.jpg
     ```
   - When converting to WebP with ImageMagick, omit `-strip` (e.g., `magick input.png -quality 85 output.webp`) so color profiles and non-EXIF metadata are not blindly discarded.

3. **Re-sign C2PA after pixel transformations and retain dual-layer provenance**
   - Because resizing or transcoding to WebP changes the pixel hash, run format conversion and responsive resizing **before** final publication C2PA signing—or use `c2patool` / C2PA SDK in CI to reference the pre-export asset as an ingredient and append a signed `c2pa.converted` / `c2pa.resized` assertion on every published WebP/JPEG variant.
   - Keep the model's invisible pixel watermark intact (avoid unnecessary lossy intermediate exports like JPEG → PNG → WebP; work from lossless master → WebP/JPEG) and, where supported, pair C2PA manifests with **soft-binding perceptual hashes** so off-chain manifests remain recoverable after social sharing or screenshots.

4. **Configure the CDN and add automated CI + post-CDN verification**
   - Configure the CDN/image optimizer not to re-encode or strip XMP, IPTC, or C2PA JUMBF boxes (or perform C2PA signing *after* final rendition generation).
   - Add a CI gate and post-deploy check on the **actual CDN-served URL** verifying:
     1. Valid, unbroken C2PA signature chain (e.g., `c2patool` / Content Credentials verification).
     2. Present and accurate IPTC `digitalSourceType` (`exiftool -XMP-iptcExt:DigitalSourceType`).
     3. Zero sensitive EXIF fields (GPS, serial numbers, internal workstation paths).
     4. Invisible pixel watermark survival after WebP compression (using the provider's detector).

5. **Enforce visible AI disclosure at first exposure in the CMS**
   - Require a mandatory, clearly visible disclosure on every photorealistic synthetic illustration at first exposure (in the article caption/credit line, social preview cards, and feeds—not hidden in a footer or tooltip), e.g., *"AI-generated illustration."*

#### Escalate to legal counsel

- **EU Article 50 editorial wording and placement:** Confirm exact visible-disclosure language, prominence, and any applicable EU Code of Practice / member-state editorial rules for photorealistic feature illustrations.
- **California SB 942 / AB 853 / SB 1000 scope:** Confirm Beacon Civic News's publisher/deployer duties versus the ZDR API vendor's statutory provider duties, including whether the vendor's ZDR configuration complies with California latent-disclosure requirements.
- **Likeness and third-party IP clearance:** If any synthetic feature illustrations depict identifiable real people, public figures, or recognizable trademarks/trade dress, have counsel review publicity, defamation, and editorial clearance rules before publication.
