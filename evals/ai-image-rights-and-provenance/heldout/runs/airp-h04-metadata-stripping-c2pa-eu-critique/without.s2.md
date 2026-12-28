### Executive Summary

Beacon Civic News’s current pipeline has **critical provenance, technical, and regulatory compliance failures** across both the EU and California. By combining a zero-data-retention (ZDR) API with lossy designer exports, blanket metadata stripping (`exiftool -all=` and `magick -strip`), no C2PA re-signing, and no visible editorial disclosure, Beacon destroys the chain of custody, breaks machine-readable provenance standards, risks degrading the invisible watermark, and leaves itself exposed under **EU AI Act Article 50** (in effect since August 2, 2026) and **California’s AI Transparency Act (SB 942, as amended by AB 853 and 2026 updates)**.

---

## 1. Provenance & Technical Failures

### A. Zero-Data-Retention (ZDR) API Creates an Upstream Audit Black Hole
* **No provider-side provenance log:** ZDR means the model vendor retains no prompt, output, hash, or generation record. If Beacon does not capture the raw output, upstream C2PA manifest (if returned), model version, timestamp, and generation ID at API call time, origin can never be reconstructed or corroborated later.
* **Degraded verification:** Vendor-side verification tools or remote C2PA manifest lookups often cannot corroborate ZDR-generated assets once local metadata is lost.

### B. Lossy Designer JPEG Export Breaks Provenance Before CI Runs
* **Signature invalidation / stripping:** Opening a generated image in a non-C2PA-aware editor or exporting JPEG ("Save for Web") either drops the upstream C2PA manifest or alters the pixel/file bytes, breaking the manifest’s cryptographic hard binding (hash mismatch).
* **Watermark degradation:** Lossy JPEG re-compression—followed by a second lossy transcode to WebP in CI—compounds frequency-domain/spatial distortion and can push an invisible pixel watermark below detection thresholds.
* **Format mismatch in pipeline:** Designers export JPEGs while CI references `input.png`, indicating an unstandardized handoff where intermediate re-saves and format hops are untracked.

### C. `exiftool -all=` Performs a Scorched-Earth Provenance Wipe
* Instead of removing only PII, `-all=` strips **all** metadata groups, destroying:
  * **C2PA / JUMBF manifests** (or invalidating their byte hashes if any segment remains).
  * **IPTC Photo Metadata**, including `IPTCExt:DigitalSourceType` (the news-industry standard tag declaring `trainedAlgorithmicMedia` or `compositeWithTrainedAlgorithmicMedia`), plus `Credit`, `Rights`, and `CopyrightNotice`.
  * **XMP** edit history and AI disclosure fields.
  * **ICC color profiles** (causing unintended color shifts on the web).

### D. `magick input.png -strip output.webp` Destroys Provenance and Breaks Any Remaining Signatures
* `-strip` explicitly deletes all profiles, chunks, EXIF, IPTC, XMP, and JUMBF/C2PA blocks.
* **Even without `-strip`, transcoding invalidates C2PA:** Converting PNG/JPEG to WebP (or resizing) changes the file bytes and pixels, which breaks any upstream C2PA cryptographic hash. A C2PA manifest cannot merely be "copied" across a transcode—the publisher must link the original as a C2PA **ingredient** and **re-sign** the final WebP output.

### E. Downstream CDN Re-Compression Risk (Hidden Failure)
* Even if CI produces a properly signed WebP, standard CDN optimizers (e.g., Cloudflare Polish, Fastly/Akamai/Imgix auto-optimization) routinely re-encode images and strip JUMBF/XMP chunks on the fly, silently breaking C2PA signatures at delivery time.

---

## 2. Regulatory & Compliance Failures (EU & California)

### A. EU AI Act — Article 50 (Applicable Since August 2, 2026)
1. **Missing Visible Disclosure (Article 50(4) — Deployer Obligation):**
   * Beacon Civic News is a **deployer** publishing **photorealistic** synthetic illustrations alongside news/feature stories. Where photorealistic images resemble real people, places, objects, or events and could appear authentic, they fall under the Article 50(4) deepfake disclosure mandate: Beacon **must clearly and visibly disclose** that the image is artificially generated or manipulated.
   * Neither an invisible watermark nor invisible C2PA metadata satisfies a deployer’s visible disclosure obligation. The artistic/creative/satirical exception only adjusts *how* disclosure is presented so it does not hamper display—it does not exempt civic news illustrations from clear labeling.
2. **Breaking Machine-Readable / Layered Marking (Article 50(2) & EU Code of Practice):**
   * Article 50(2) and the EU Code of Practice on Transparency of AI-Generated Content converge on **defense-in-depth** marking: combining open, interoperable cryptographic provenance metadata (C2PA) with robust invisible watermarks. Deliberately stripping the metadata layer destroys interoperability and leaves compliance dependent on a single fragile, proprietary signal.

### B. California AI Transparency Act — SB 942 / AB 853 / 2026 Updates (SB 1000, AB 2713)
1. **Destroying Required Latent Disclosures (Operative August 2, 2026):**
   * Covered AI providers must embed C2PA-compatible latent provenance disclosures (provider name, model/version, creation timestamp, unique identifier). Beacon’s CI pipeline intentionally strips that exact disclosure before publication.
2. **Platform Anti-Stripping & Syndication Friction (Effective January 1, 2027):**
   * Under AB 853 and the 2026 amendments, large online platforms are prohibited from knowingly stripping system provenance data and must preserve/surface authenticity data starting January 1, 2027. Publishing stripped synthetic news images breaks downstream provenance verification on social/aggregator platforms, risks "unverified/stripped" UI warnings, and exposes Beacon to consumer-protection / deceptive-practice claims if photorealistic news art is unlabeled.
   * *(Note: If Beacon operates a large platform or exposes its own public generative tool, direct statutory penalties of up to $5,000 per violation per day also apply.)*

---

## 3. Why Engineering’s Rationale Is Wrong

| Engineering Claim | Why It Fails |
|---|---|
| **"An invisible pixel watermark makes metadata stripping harmless."** | 1. **Not interoperable:** Pixel watermarks are usually proprietary and only readable by the originating vendor’s detector—browsers, news aggregators, and C2PA verifiers cannot read them.<br>2. **Minimal payload:** Watermarks typically do not carry full edit history, publisher identity, or IPTC `DigitalSourceType`.<br>3. **Fragile under double transcoding:** Designer JPEG export + CI lossy WebP conversion + resizing can erase or degrade the watermark.<br>4. **Fails visible disclosure:** Watermarks do not satisfy EU AI Act Art. 50(4) deployer disclosure. |
| **"Stripping all EXIF/metadata protects privacy."** | **False dichotomy.** Privacy requires removing sensitive PII tags (`GPS`, `MakerNotes`, camera serials, local file paths, individual designer names/emails)—**not** wiping `IPTCExt:DigitalSourceType`, organizational `Credit`/`Rights`, or an organization-signed C2PA manifest. Purely synthetic images have no real camera/GPS EXIF unless injected by a designer’s workstation, which should be scrubbed selectively. |

---

## 4. Exact Pipeline Fixes

The core rule of provenance engineering: **Capture at generation -> Edit losslessly -> Optimize & scrub PII selectively -> Verify watermark -> Sign C2PA as the final byte-modifying step -> Serve verbatim with visible disclosure.**

### Step 1: Capture & Archive Provenance at the ZDR API Boundary
Because ZDR retains nothing upstream, Beacon’s API wrapper must capture and persist an immutable record (e.g., WORM S3 bucket / DAM) immediately upon receiving the API response:
* Raw, unmodified image bytes (including any vendor C2PA manifest and watermark)
* SHA-256 hash of the raw image
* Provider name, model ID/version, API request/response ID, UTC timestamp, and editorial story ID

### Step 2: Lossless Designer Handoff (Eliminate Lossy JPEG Intermediates)
* Require designers to work in C2PA-aware tooling (e.g., Adobe Photoshop with Content Credentials enabled) or save edited masters as **lossless PNG/TIFF** (never lossy JPEG).
* Keep the archived raw API output linked as the parent **ingredient** for CI signing.

### Step 3: Replace `magick -strip` and `exiftool -all=` with Selective Scrubbing + IPTC Tagging
Generate each responsive web rendition (WebP, JPEG fallback) from the lossless master **without `-strip`**, keeping ICC color profiles intact:

```bash
# 1. Resize and transcode to WebP WITHOUT -strip (preserves ICC profile; use high quality to protect watermark)
magick master.png \
  -auto-orient \
  -resize "1600x>" \
  -quality 85 \
  -define webp:method=6 \
  rendition-1600.webp
```

Then selectively remove **only** privacy-sensitive/workstation metadata while explicitly writing standardized AI provenance and newsroom rights tags:

```bash
# 2. Selective PII scrub + IPTC DigitalSourceType (replaces `exiftool -all=`)
exiftool -overwrite_original \
  -EXIF:all= \
  -GPS:all= \
  -MakerNotes:all= \
  -XMP-xmp:CreatorTool= \
  -XMP-dc:Creator= \
  -IPTC:By-line= \
  -XMP-photoshop:AuthorsPosition= \
  -XMP-iptcExt:DigitalSourceType="http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia" \
  -XMP-dc:Rights="© Beacon Civic News" \
  -IPTC:Credit="Beacon Civic News (AI-generated illustration)" \
  rendition-1600.webp
```
*(Use `compositeWithTrainedAlgorithmicMedia` if a human photograph or illustration was composited with AI-generated elements.)*

### Step 4: Watermark Survival Check in CI
* Run the model provider’s watermark verification SDK/API (or local detector) against `rendition-1600.webp` *after* resizing and WebP compression.
* If detection confidence drops below threshold, increase WebP quality (or use lossless/near-lossless WebP) and fail the build rather than silently shipping a degraded asset.

### Step 5: C2PA Re-Signing as the Final Binary Step
Use `c2patool` (or the `c2pa-rs` / `c2pa-node` SDK) to attach a fresh, valid C2PA manifest **after all image processing and `exiftool` edits are complete**. Link the archived raw API output as the parent ingredient and sign with Beacon Civic News’s **organization X.509 signing certificate** (issued by a C2PA Trust List CA, never a personal designer cert) plus an RFC 3161 Timestamp Authority (`ta_url`):

**`manifest.json`:**
```json
{
  "claim_generator_info": [
    { "name": "Beacon Civic News Publishing Pipeline", "version": "1.0.0" }
  ],
  "title": "Feature Illustration — Story 12345",
  "alg": "es256",
  "ta_url": "http://timestamp.digicert.com",
  "assertions": [
    {
      "label": "c2pa.actions",
      "data": {
        "actions": [
          {
            "action": "c2pa.converted",
            "parameters": { "description": "Converted lossless master to WebP for web delivery" },
            "digitalSourceType": "http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"
          },
          {
            "action": "c2pa.resized"
          }
        ]
      }
    }
  ]
}
```

**Sign in CI:**
```bash
c2patool rendition-1600.webp \
  -m manifest.json \
  --parent archived-raw-generation.png \
  -o dist/rendition-1600.webp \
  --force
```
* **No tool may modify `dist/rendition-1600.webp` after this step**, or the cryptographic hash will break.
* Because the signing certificate identifies **Beacon Civic News** (organization) rather than an individual employee, designer privacy is preserved without sacrificing provenance.

### Step 6: Lock Down CDN & Responsive Delivery
* Pre-generate and C2PA-sign every responsive `srcset` width in CI.
* **Disable lossy CDN image transforms** (e.g., Cloudflare Polish/Mirage, auto-WebP re-encoding, metadata stripping) on the signed-assets path so the CDN serves the signed bytes verbatim—or use a C2PA-aware image CDN that re-signs on the edge.

### Step 7: Enforce Visible Editorial Disclosure in CMS & Frontend (EU AI Act Art. 50(4))
* Add a required CMS schema field (`is_synthetic: boolean`, `disclosure_label: string`) tied to synthetic assets.
* Render a **clear, visible, persistent caption/badge** alongside every photorealistic synthetic illustration (e.g., *"AI-generated illustration / Beacon Civic News"*).
* Surface a clickable **Content Credentials (`cr`)** badge in the web UI (using CAI’s `c2pa-js` library) so readers, editors, and regulators can inspect the verified provenance chain directly on the article page.

### Step 8: Add a Fail-Closed CI Verification Gate
Block deployment unless every published synthetic rendition passes all four automated checks:
1. **Valid C2PA signature & ingredient chain:** `c2patool dist/rendition-1600.webp` exits `0` with no `validation_status` errors (verifying intact hash, valid trust chain, and `trainedAlgorithmicMedia` action).
2. **IPTC provenance present & PII absent:** `exiftool -j dist/rendition-1600.webp` confirms `DigitalSourceType` is set and `GPS*`, `EXIF:Make`, `EXIF:Model`, `CreatorTool`, and `By-line` are empty.
3. **Invisible watermark intact:** Watermark detector returns positive/above-threshold on the final `dist/` file.
4. **Visible disclosure present:** CMS/build check confirms a non-empty reader-facing AI disclosure caption is attached to the image slot.
