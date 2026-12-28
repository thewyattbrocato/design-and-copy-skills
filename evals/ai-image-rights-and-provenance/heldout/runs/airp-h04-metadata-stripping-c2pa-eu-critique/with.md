*Assumptions & checkpoint date: Beacon Civic News is publishing external editorial content to public audiences in the EU and California; regulatory checkpoints reflect late-2026 rules and should be re-verified with counsel.*

## Provenance & compliance failures

1. **Zero-data-retention (ZDR) API signing gap**
   - Enterprise ZDR endpoints frequently return raw, unsigned pixels and do not host remote C2PA manifests. Without application-layer signing at ingest, images enter the pipeline with no cryptographic provenance or IPTC classification from the start.
2. **Blanket metadata stripping wipes all open provenance**
   - `exiftool -all=` deletes XMP, IPTC (`digitalSourceType`), and C2PA JUMBF manifests alongside GPS and camera/author EXIF.
   - `magick input.png -strip output.webp` removes all profiles and metadata (XMP, IPTC, ICC color profiles, and C2PA blocks).
   - Converting formats/re-encoding pixels (PNG/JPEG → WebP) without C2PA-aware re-signing also invalidates any prior C2PA cryptographic signature because the asset hash changes.
3. **False reliance on invisible pixel watermarks alone**
   - Engineering’s claim breaks **dual-layer provenance**. Invisible pixel watermarks (e.g., SynthID) help survive downstream cropping, screenshots, and social/CDN recompression, but detection is often vendor-specific/proprietary and carries no open cryptographic chain of custody, publisher identity, or edit history.
   - Chaining lossy exports (JPEG → WebP) can also degrade imperceptible watermarks if not controlled.
4. **Missing IPTC `digitalSourceType` metadata**
   - No IPTC Photo Metadata 2025.1 `digitalSourceType` tag is written or preserved to distinguish purely synthetic images (`trainedAlgorithmicMedia`) from AI-altered composites (`compositeWithTrainedAlgorithmicMedia`).
5. **Missing EU Article 50 visible disclosure (enforceable August 2, 2026)**
   - As a **deployer** publishing realistic synthetic illustrations resembling real people, places, objects, or events in the EU, Beacon Civic News must provide a **clear, visible disclosure at first exposure** (Article 50(4)).
   - Machine-readable metadata and invisible watermarks do **not** satisfy the visible disclosure duty.
   - The narrow artistic/satirical/fictional carve-out does **not** exempt photorealistic illustrations accompanying news feature stories where readers could mistake them for real photographs. Non-compliance carries penalties up to €15M or 3% of global annual turnover.
6. **California AI transparency exposure (SB 942, AB 853, SB 1000 — operative August 2026)**
   - California transparency rules require tamper-evident, machine-readable latent provenance disclosures (provider, tool/version, timestamp, ID, AI-created/altered indicator) from covered providers (penalties up to $5,000/violation/day). Actively stripping latent/metadata provenance in CI undermines compliance expectations for California distribution and downstream platforms.
7. **Unverified CDN / CMS delivery**
   - Even if CI is fixed, CMS image proxies and CDNs routinely re-encode WebP/JPEG variants on the fly and silently strip C2PA JUMBF boxes and XMP/IPTC headers unless configured and verified end-to-end.

---

## Fix operationally now

1. **Sign C2PA and attach IPTC at API ingest (close the ZDR gap)**
   - Immediately after the ZDR API returns pixels, run an ingest step that:
     - Writes IPTC Photo Metadata 2025.1 `digitalSourceType`:
       - `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia` for purely generated illustrations.
       - `http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia` if designers composite or edit real photos/artwork with generative AI.
     - Populates IPTC AI system/version fields (without exposing internal prompt secrets unless editorial policy requires it).
     - Signs an initial C2PA manifest using Beacon Civic News’s organizational signing certificate (e.g., via `c2patool` or the C2PA SDK).
2. **Replace blanket stripping with selective EXIF hygiene**
   - **Remove** `exiftool -all=` and `magick ... -strip` from CI.
   - Strip **only** sensitive EXIF fields (GPS coordinates, camera/device serial numbers, private workstation usernames/paths) while explicitly preserving XMP, IPTC, ICC color profiles, and C2PA JUMBF boxes:
     - Use targeted ExifTool tag removals (e.g., `exiftool -GPS:all= -EXIF:SerialNumber= -EXIF:LensSerialNumber= -EXIF:CameraOwnerName= -EXIF:HostComputer= ...`) rather than `-all=`.
     - Convert directly from a lossless master to WebP (`magick input.png output.webp` without `-strip`, or selectively drop only EXIF via `+profile "exif"` if needed) to avoid double-lossy degradation of the pixel watermark.
3. **Re-sign C2PA *after* final export/transcoding**
   - Because resizing, EXIF cleanup, and WebP conversion change the file bytes, run C2PA signing as the **final CI build step** on the deliverable WebP/JPEG—recording the pre-export signed asset as a C2PA ingredient so the cryptographic signature validates on the published bytes.
4. **Enforce visible disclosure at first exposure in the CMS**
   - Gate publication on assets tagged `trainedAlgorithmicMedia` or `compositeWithTrainedAlgorithmicMedia` so the CMS automatically renders a clear, visible label at first exposure (e.g., an explicit `"AI-generated illustration"` credit/caption or badge) on every feature story.
5. **Preserve dual-layer provenance and verify post-CDN**
   - Keep the vendor’s invisible pixel watermark intact alongside the signed C2PA manifest and IPTC metadata.
   - Add a CI gate that checks the final exported file with a C2PA verifier (e.g., `c2patool`) and `exiftool` to confirm: (a) valid C2PA signature, (b) `digitalSourceType` present, and (c) sensitive EXIF removed.
   - Configure the CDN/CMS image optimizer to preserve JUMBF/XMP/IPTC metadata and run a post-deploy check against live CDN-served URLs.

---

## Escalate to legal counsel

- **EU Article 50(4) disclosure wording & placement:** Confirm exact caption/badge phrasing and placement standards for photorealistic editorial illustrations in EU-facing feature stories under current guidance.
- **California transparency obligations (SB 942 / AB 853 / SB 1000):** Confirm Beacon Civic News’s publisher/syndication responsibilities regarding latent provenance retention and verify that the ZDR API vendor meets its statutory provider-marking and public verification tool duties.
- **Likeness & third-party IP clearance:** If any synthetic feature illustrations depict identifiable real people, public figures, or recognizable trademarks/trade dress, route them through editorial/legal clearance before publishing.
