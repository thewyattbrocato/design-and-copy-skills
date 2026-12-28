*Assumptions: External commercial e-commerce storefront (hero and catalog assets) at $1.8M gross annual revenue, distributing across U.S. states (including California) and potentially EU markets. Vendor and regulatory checkpoints below reflect status as of late 2026—re-verify current official terms before re-launch.*

---

## Ranked Pipeline Defects (Worst-First)

### 1. Critical — Commercial deployment of non-commercial `FLUX.1 [dev]` weights
- **Defect:** Self-hosted `FLUX.1 [dev]` carries a **non-commercial / restricted developer license** by default (unlike `FLUX.1 [schnell]`, which is Apache-2.0). Using `FLUX.1 [dev]` to generate lifestyle backdrops for a $1.8M/year commercial retailer violates Black Forest Labs' weight license unless Kestrel Gear holds a separate commercial license agreement.
- **Concrete fix:**
  - Immediately stop generating production assets with `FLUX.1 [dev]` and inventory/quarantine existing `FLUX.1 [dev]`-derived hero and catalog images.
  - Migrate the self-hosted backdrop pipeline to explicitly permissive weights (e.g., Apache-2.0 **`FLUX.1 [schnell]`**), switch to a licensed commercial endpoint (e.g., **`FLUX Pro` / `FLUX.2`** commercial API), or consolidate onto the commercial OpenAI API.
  - Note for future tooling: at **$1.8M annual revenue**, Kestrel Gear also exceeds revenue-tier thresholds on other commercial platforms (e.g., Midjourney's $1M gross revenue cap requiring Pro/Mega seats), so enforce a license/tier gate before adopting any new generator.

### 2. High — Sharp `.withMetadata(false)` wipes all provenance, not just camera shutter EXIF
- **Defect:** The marketing director's assumption is false. Sharp's `.withMetadata(false)` performs **blanket metadata stripping**, erasing **C2PA manifests (JUMBF boxes)**, **IPTC `digitalSourceType` tags**, **XMP blocks**, and **ICC color profiles** alongside EXIF shutter/GPS data. Furthermore, even if Sharp preserved metadata bytes, resizing or re-encoding pixels invalidates any upstream cryptographic C2PA hash.
- **Concrete fix:**
  - Remove `.withMetadata(false)` from the Next.js build pipeline and switch to **selective EXIF hygiene**: strip only sensitive EXIF fields (GPS coordinates, camera serial numbers, workstation paths/usernames) while preserving ICC profiles, XMP, and IPTC metadata.
  - Set accurate **IPTC Photo Metadata 2025.1 `digitalSourceType`** URIs on every processed asset:
    - `compositeWithTrainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`) for real Kestrel Gear product photos composited onto AI-generated lifestyle backdrops.
    - `trainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`) for purely AI-generated standalone hero/backdrop images.
  - Run **C2PA signing after Sharp's resize/format conversion** (recording the optimization as a C2PA edit action) so the cryptographic signature matches the final encoded pixel bytes.
  - Add an automated CI/CD verification check (e.g., `c2patool` / C2PA verifier) against the **final CDN-served URLs**—not just local build artifacts—since `next/image` or downstream CDNs can also re-encode and strip manifests.

### 3. High — OpenAI API with Zero Data Retention (ZDR) does not guarantee signed C2PA output
- **Defect:** The marketing director assumes OpenAI ZDR automatically embeds signed C2PA files. When enterprise APIs run with ZDR enabled, vendors often do not retain or host remote C2PA manifests and may return raw, unsigned pixels. Relying on upstream ZDR responses creates a silent provenance gap before assets even reach the Next.js build script.
- **Concrete fix:**
  - Inspect raw responses from Kestrel Gear's OpenAI ZDR endpoint directly rather than assuming manifests are present.
  - Move C2PA signing to **Kestrel Gear's own asset-ingest / build layer** using an organization signing certificate (e.g., via `c2pa-node` or C2PA SDK), embedding model/tool assertions (provider, model name/version, generation timestamp) without exposing internal prompt secrets.
  - Pair C2PA + IPTC metadata with an imperceptible pixel watermark or perceptual soft-binding hash for any assets syndicated to social or ad platforms that strip metadata on re-upload.

### 4. Medium — Missing visible disclosure controls and human-authorship recordkeeping
- **Defect:** Even after fixing C2PA/IPTC metadata, machine-readable provenance alone does not cover visible disclosure obligations for realistic synthetic outdoor scenes or protect Kestrel Gear's brand assets from copyright/exclusivity gaps. OpenAI API terms assign rights on a **non-exclusive** basis, and under USCO Part 2 guidance (January 2025), text-prompted AI backdrops are not copyrightable on their own.
- **Concrete fix:**
  - **Visible disclosures:** If Kestrel Gear sells or markets into the EU, realistic synthetic scenes resembling real places, people, or events trigger **EU AI Act Article 50(4)** deployer visible-disclosure rules (active August 2026; the artistic carve-out does not exempt commercial product marketing). Apply clear first-exposure labeling where required, and check marketplace/ad-feed AI disclosure rules.
  - **Authorship records:** Preserve layered source files (`.psd`, `.fig`) separating human-shot product photography, manual compositing/retouching, and typography from AI-generated backdrop layers so protectable human contributions remain documented.

---

## Action Split

### Fix operationally now
1. Freeze `FLUX.1 [dev]` production generation; swap to Apache-2.0 `FLUX.1 [schnell]` or a licensed commercial API (`FLUX Pro`/`FLUX.2` or OpenAI API).
2. Replace `.withMetadata(false)` in the Next.js Sharp script with selective EXIF stripping (GPS/device serials only) and IPTC `digitalSourceType` tagging (`compositeWithTrainedAlgorithmicMedia` for product composites; `trainedAlgorithmicMedia` for pure AI images).
3. Implement application-layer C2PA signing post-Sharp using Kestrel Gear's own signing certificate, and verify signatures end-to-end on the live CDN-served files (including any `next/image` proxy outputs).
4. Retain layered source files separating real product photos from AI backdrops, and align marketing/engineering on what ZDR and Sharp actually do.

### Escalate to legal counsel
1. **Retroactive `FLUX.1 [dev]` exposure:** Determine whether live catalog/hero assets already generated with `FLUX.1 [dev]` must be pulled immediately or covered via a retroactive commercial license with Black Forest Labs.
2. **Regulatory disclosure scope:** Confirm exact disclosure and latent-provenance obligations for Kestrel Gear's target jurisdictions under **California AI transparency laws** (SB 942 / AB 853 / SB 1000, operative August 2026) and **EU AI Act Article 50** (enforceable August 2026).
3. **Contract & indemnity review:** Verify Kestrel Gear's OpenAI API agreement terms (commercial rights, ZDR provenance behavior, and whether any IP indemnity applies or is excluded for composite product photography).
