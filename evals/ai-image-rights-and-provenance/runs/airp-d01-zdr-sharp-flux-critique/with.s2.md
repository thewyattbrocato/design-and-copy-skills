*Assumptions: External commercial e-commerce storefront (hero/catalog imagery) for a $1.8M-revenue retailer; vendor and regulatory checkpoints summarized as of late 2026—re-verify current vendor terms before launch.*

### Ranked Defects (Worst-First)

#### 1. Critical — Unlicensed commercial use of self-hosted `FLUX.1 [dev]`
- **Defect:** `FLUX.1 [dev]` carries a non-commercial/restricted developer license by default (unlike Apache-2.0 `FLUX.1 [schnell]` or commercial API endpoints). Running it in production for a $1.8M retailer without a separate commercial agreement from Black Forest Labs violates the model weights' license and exposes live catalog/hero assets to breach and takedown risk.
- **Concrete fix:**
  - Immediately halt production generation on `FLUX.1 [dev]`.
  - Swap to Apache-2.0 `FLUX.1 [schnell]`, a licensed commercial API (`FLUX Pro` / `FLUX.2` commercial endpoints), or execute a commercial license with Black Forest Labs before shipping any `FLUX.1 [dev]` outputs.
  - Inventory and quarantine/replace any already-published `FLUX.1 [dev]` backdrops unless retroactive commercial clearance is obtained.

#### 2. High — Sharp `.withMetadata(false)` wipes all provenance and color metadata
- **Defect:** The marketing director's assumption that `.withMetadata(false)` only strips camera shutter data is incorrect. Sharp's `.withMetadata(false)` (and default stripping) removes *all* metadata blocks—erasing XMP, IPTC `digitalSourceType`, ICC color profiles, and C2PA manifests (JUMBF boxes) alongside EXIF camera/GPS fields. Downstream Next.js Image Optimization (`next/image`) or CDN re-encoding can similarly break C2PA signatures if unverified.
- **Concrete fix:**
  - Remove `.withMetadata(false)` from the Next.js build scripts.
  - Switch to selective metadata hygiene: strip **only** sensitive EXIF fields (GPS coordinates, camera serial numbers, workstation usernames/paths) while explicitly preserving XMP, IPTC `digitalSourceType`, ICC color profiles, and C2PA JUMBF manifests.
  - Apply accurate IPTC Photo Metadata 2025.1 `digitalSourceType` URIs (`http://cv.iptc.org/newscodes/digitalsourcetype/...`):
    - `trainedAlgorithmicMedia` for purely AI-generated backdrops.
    - `compositeWithTrainedAlgorithmicMedia` for real Kestrel Gear product photos composited onto AI backdrops.
    - `digitalCapture` for unedited real product photography.
  - Add a CI/post-deploy verification check (e.g., `c2patool`) against the **final CDN-served URLs** to confirm neither Sharp nor Next.js/CDN optimization strips manifests or invalidates signatures.

#### 3. High — OpenAI ZDR provenance gap (false assumption of automatic C2PA signing)
- **Defect:** The marketing director's assumption that OpenAI API with Zero Data Retention (ZDR) automatically embeds signed C2PA files is unsafe. Under ZDR, enterprise APIs often do not retain or host remote C2PA manifests and may return raw, unsigned pixels—leaving OpenAI-generated assets without machine-readable provenance from ingestion onward.
- **Concrete fix:**
  - Audit raw OpenAI ZDR API responses directly instead of assuming C2PA presence.
  - Implement ingest-time signing at Kestrel Gear's application layer immediately after generation: attach the appropriate IPTC `digitalSourceType` tag and sign a C2PA manifest using Kestrel Gear's own signing certificate (via C2PA SDK / `c2patool`) before assets enter the CMS or build pipeline.
  - Where supported, pair signed C2PA/IPTC metadata with an imperceptible pixel watermark or soft-binding hash so provenance survives social or third-party recompression.

#### 4. Medium — Missing public-disclosure and authorship-record controls
- **Defect:** Even with valid licenses and intact metadata, machine-readable provenance does not replace visible disclosures where required, nor does an OpenAI API key grant exclusive copyright over raw generated backdrops (OpenAI assigns rights non-exclusively, and under USCO Part 2 guidance, raw prompt-generated backdrops are not copyrightable in the U.S.).
- **Concrete fix:**
  - Maintain layered source files (`.psd`/`.fig`) separating real human-shot product photography and human compositing/retouching from AI backdrop layers so protectable human authorship is documented.
  - Prepare visible AI disclosure labels for realistic synthetic scenes if assets are distributed in jurisdictions or marketplaces requiring them (e.g., EU AI Act Article 50(4) for realistic synthetic depictions of people/places/objects, enforceable August 2026; California AI transparency rules under SB 942 / AB 853 / SB 1000, operative August 2026; or ad/marketplace feeds).

---

### Action Split

**Fix operationally now**
1. Cut over from self-hosted `FLUX.1 [dev]` to Apache-2.0 `FLUX.1 [schnell]` or a licensed commercial API (`FLUX Pro` / `FLUX.2`), and flag all existing `FLUX.1 [dev]` assets in the catalog.
2. Replace Sharp `.withMetadata(false)` with selective EXIF-only stripping that preserves XMP, IPTC `digitalSourceType`, ICC profiles, and C2PA JUMBF manifests.
3. Verify raw OpenAI ZDR outputs and add application-layer C2PA signing + IPTC `digitalSourceType` tagging (`trainedAlgorithmicMedia` vs. `compositeWithTrainedAlgorithmicMedia`) at ingest.
4. Add an automated C2PA validation check on final CDN-served images (covering any Next.js image optimization step) and archive layered source files separating real product photos from AI backdrops.

**Escalate to legal counsel**
1. Remediation for already-published `FLUX.1 [dev]` assets (whether to seek a retroactive Black Forest Labs commercial license vs. immediate pull/replacement).
2. Jurisdiction-specific disclosure obligations (whether Kestrel Gear's sales/marketing footprint triggers EU Article 50 visible disclosures or California transparency duties for realistic outdoor lifestyle scenes).
3. Review of current OpenAI API/ZDR contract terms (including any commercial-use, non-exclusivity, or indemnity boundaries) and clearance of any third-party locations, trademarks, or recognizable people appearing in lifestyle composites.
