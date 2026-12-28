# Provenance pipelines, metadata hygiene, and public disclosures

*Regulatory and technical checkpoints summarized as of late 2026. Verify current statutory guidance, platform ingestion rules, and local counsel advice before regulated launches.*

## 1. Dual-layer provenance architecture

No single signal solves every downstream failure. Durable pipelines combine **cryptographic metadata** with **imperceptible pixel marking**:

| Layer | Mechanism | What it gives you | Where it fails alone |
|---|---|---|---|
| **Signed metadata manifest** | **C2PA provenance manifests** (JUMBF box) + **IPTC Photo Metadata 2025.1** (`digitalSourceType`) | Open, verifiable cryptographic chain of custody, tool/model assertions, and edit history | Silently wiped by social media re-encoding, messaging apps, screenshots, or naive image optimizers |
| **Invisible pixel watermark** | **SynthID** (pixel perturbation) or soft-binding perceptual hashes | Survives cropping, resizing, lossy JPEG/WebP recompression, and screenshots; can recover off-chain C2PA manifests via soft bindings | Often vendor-specific detection (e.g., SynthID image detection is proprietary even though SynthID-Text is Apache-2.0) and lacks rich edit-history context on its own |

## 2. IPTC `digitalSourceType` values to apply accurately

Under the IPTC Photo Metadata Standard (2025.1 vocabulary, URI base `http://cv.iptc.org/newscodes/digitalsourcetype/`):

- **`trainedAlgorithmicMedia`** (`http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`): Use when the image was created entirely by a generative AI model (e.g., pure text-to-image output).
- **`compositeWithTrainedAlgorithmicMedia`** (`http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`): Use when a real camera photograph or human-authored artwork was partially generated, extended, or altered with generative AI (e.g., generative fill, outpainting, or AI background replacement).
- **`digitalCapture`** (`http://cv.iptc.org/newscodes/digitalsourcetype/digitalCapture`): Use for a photograph captured by a digital camera sensor without generative AI additions (non-AI exposure/color edits use traditional camera/digital capture rules).

Where supported, populate IPTC 2025.1 AI fields (system used, version) without exposing sensitive internal prompt secrets unless policy requires it.

## 3. Metadata-stripping bugs in build and export pipelines

Engineering teams routinely wipe provenance by accident when stripping EXIF for page speed or privacy:

- **Dangerous blanket flags:**
  - `exiftool -all=` (erases XMP, IPTC, and C2PA blocks along with EXIF)
  - ImageMagick `magick input.png -strip output.webp` (removes all profiles/metadata)
  - Sharp `.withMetadata(false)` (default stripping drops XMP/IPTC/C2PA)
- **Correct selective hygiene:**
  - Remove **only** sensitive EXIF fields (GPS coordinates, camera serial numbers, private workstation usernames/paths).
  - Explicitly preserve XMP, IPTC `digitalSourceType`, ICC color profile, and C2PA manifests (JUMBF boxes), and re-verify the final CDN-served file with a C2PA verifier because downstream CDNs can re-encode and strip headers.
- **Zero-Data-Retention (ZDR) API gap:** When enterprise APIs run with ZDR enabled, the vendor often does not retain or host remote C2PA manifests and may return raw un-signed pixels. In that setup, your own application or asset-ingest layer must attach IPTC `digitalSourceType` and sign C2PA provenance manifests using your organization's signing certificate immediately after generation.

## 4. Regulatory transparency & disclosure rules

Machine-readable metadata (C2PA/IPTC) and visible user disclosures are separate obligations—satisfying one rarely excuses skipping the other.

- **EU AI regulations, Article 50 (enforceable August 2, 2026; legacy provider marking grace period through December 2, 2026):**
  - **Providers** must mark synthetic image/audio/video outputs in a machine-readable format so they are technically detectable (Art. 50(2)).
  - **Deployers** (companies publishing or using the media professionally) must **visibly disclose** at first exposure when an image is a "deepfake" (realistic synthetic image resembling real people, places, objects, or events) (Art. 50(4)).
  - **Artistic/satirical/fictional carve-out is narrow:** Lighter disclosure framing applies only where the work is evidently artistic, creative, satirical, or fictional and standard labeling would hamper enjoyment—it does **not** exempt photorealistic scenes illustrating news, public-interest reports, or commercial claims where viewers could mistake the image for a real photograph.
  - **Maximum penalties:** Up to €15 million or 3% of worldwide annual turnover, whichever is higher.
- **California AI transparency laws (SB 942, AB 853, and SB 1000 updates, operative August 2026):**
  - Requires covered generative AI providers (broadened when SB 1000 removed the 1M-user threshold) to embed tamper-evident, machine-readable latent provenance disclosures (provider, tool/version, timestamp, ID, AI-created/altered indicator) and offer a free public verification/detection tool.
  - Penalties reach $5,000 per violation per day. Deployers publishing in California should preserve provider latent provenance and verify platform/capture-device rules with counsel.
- **Platform-specific rules:** Marketplaces and storefronts (e.g., Steam, e-commerce feeds, ad networks) increasingly enforce mandatory store-page or feed-level AI asset disclosures regardless of statutory exemptions.
