Beacon Civic News’s current pipeline has **critical provenance, technical, and legal compliance failures** across both the EU and California. Both the **EU AI Act Article 50** and **California’s AI Transparency Act (SB 942, as amended by AB 853)** became operative on **August 2, 2026** (with California’s downstream large-platform obligations taking effect **January 1, 2027**).

---

### 1. Provenance & Technical Failures

1. **`exiftool -all=` indiscriminately destroys provenance, AI-origin tags, and color profiles**
   - `-all=` does not just strip EXIF. It wipes **EXIF, IPTC, XMP, ICC color profiles, and C2PA/JUMBF (`APP11`) segments**.
   - This erases the AI provider’s cryptographically signed **C2PA Content Credentials**, **IPTC `DigitalSourceType`** (`trainedAlgorithmicMedia`), copyright/credit metadata, and ICC profiles (causing web color shifts).

2. **JPEG export + `magick input.png -strip output.webp` invalidates C2PA hard bindings and strips container chunks**
   - **Hard-binding breakage:** C2PA manifests rely on a cryptographic hash (hard binding) of the file’s exact byte stream. Even *without* `-strip`, exporting from a design tool to JPEG or transcoding `PNG -> WebP` alters the bytes and **invalidates the C2PA signature**, causing validators to flag the image as tampered.
   - **Container stripping:** ImageMagick’s `-strip` wipes XMP, IPTC, EXIF, and ICC profiles, and ImageMagick does not re-sign or preserve valid C2PA RIFF chunks (`C2PA`) across WebP transcoding.

3. **Zero-data-retention (ZDR) API + stripped masters permanently sever the audit trail**
   - Because the API endpoint retains zero request/response data, Beacon cannot go back to the vendor to prove model version, timestamp, or generation origin—nor recover a lost C2PA manifest if the vendor omits cloud manifest storage for ZDR calls.
   - Once CI strips the only copy of the provider’s manifest from the generated image, the cryptographic chain of custody back to the generator is **permanently lost**.

4. **Engineering’s claim that "the invisible pixel watermark is enough" is false**
   - **Fragile under transcoding:** Lossy JPEG export followed by `PNG -> WebP` conversion (plus resizing/sharpening) frequently degrades or destroys imperceptible pixel watermarks.
   - **Not interoperable:** Pixel watermarks are typically vendor-proprietary and require vendor-specific detectors. Browsers, news aggregators, fact-checkers, and social platforms rely on open, machine-readable standards (**C2PA** and **IPTC `DigitalSourceType`**).
   - **No edit or publisher provenance:** A bare pixel watermark without a linked C2PA soft-binding manifest repository cannot show *who* edited/published the image or what changes were made.

5. **Engineering’s "stripping EXIF protects privacy" rationale is a false dichotomy**
   - Synthetic API outputs do not contain real camera serial numbers or field-photographer GPS coordinates.
   - The actual privacy exposure comes from **designer workstation metadata** (local usernames, file paths, Photoshop `xmpMM` edit history, `CreatorTool` info)—all of which can be stripped **selectively** without deleting C2PA, IPTC AI disclosures, or rights metadata.

---

### 2. Regulatory & Compliance Failures (EU & California)

| Jurisdiction / Rule | Specific Failure in Beacon’s Pipeline | Exposure |
| :--- | :--- | :--- |
| **EU AI Act — Art. 50(4)** *(Deployer visible disclosure, operative Aug 2, 2026)* | Photorealistic synthetic illustrations alongside news features qualify as **deepfakes** (appearing authentic/truthful). Art. 50(4) mandates **clear, visible user-facing disclosure**. An invisible watermark does **not** satisfy Art. 50(4). Crucially, the **editorial-responsibility exception applies only to AI-generated text**, not photorealistic images, and news illustrations do not qualify as "evidently artistic, satirical, or fictional." | Fines up to **€15M or 3% of global annual turnover** (whichever is higher). |
| **EU AI Act — Art. 50(2) & Code of Practice** *(Machine-readable markings)* | Intentionally running `exiftool -all=` and `magick -strip` actively removes machine-readable AI markings (C2PA/IPTC), undermining the layered transparency model in the EU Code of Practice and creating severe evidentiary liability. | Regulatory scrutiny + breach of provider ToS. |
| **California AI Transparency Act (SB 942 / AB 853)** *(Operative Aug 2, 2026; large platforms Jan 1, 2027)* | CAITA relies on persistent **latent disclosures** (machine-readable provenance metadata like C2PA) and **manifest disclosures** (visible labels). Stripping latent disclosures breaks downstream detection required of large online platforms distributing Beacon’s articles starting Jan 1, 2027, and removes manifest transparency for readers. | Civil penalties ($5,000/violation/day for covered entities), platform demotion/enforcement, and CA Unfair Competition Law / deceptive-practices risk. |
| **AI Provider ToS & Distribution Policies** | Most generative AI API terms contractually prohibit stripping provenance/watermark markings. Search engines, news aggregators, and social platforms rely on IPTC `DigitalSourceType` and C2PA to label synthetic news imagery. | API account termination; syndication/platform policy violations. |

---

### 3. Exact Pipeline Fixes

Implement the following six-stage pipeline in order:

#### Step 1: Capture and archive the raw API master at ingest (fix the ZDR gap)
- Immediately write the unmodified API response to an immutable internal archive (e.g., WORM S3 bucket / DAM) **before** any designer downloads it.
- Store a companion internal provenance record: API provider, model ID/version, UTC timestamp, request ID (if returned), prompt/seed hash, requester ID, and SHA-256 of the raw file.
- Run `c2patool <raw_file>` on ingest. If the ZDR endpoint did not attach a C2PA manifest, immediately sign an initial Beacon Civic News ingest manifest (`c2pa.created`) recording the provider/model and `digitalSourceType: http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`.

#### Step 2: Replace blanket stripping with selective privacy sanitization
- **Remove `exiftool -all=` and `magick -strip` from CI completely.**
- Run selective sanitization **before** final C2PA signing (modifying metadata after signing breaks the hard binding):

```bash
exiftool -overwrite_original \
  -EXIF:all= \
  -GPS:all= \
  -XMP-xmpMM:all= \
  -XMP-photoshop:all= \
  -XMP-tiff:all= \
  -XMP-aux:all= \
  -IPTC:By-line= \
  -XMP-dc:Creator= \
  -XMP-iptcExt:DigitalSourceType="http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia" \
  -IPTC:Credit="Beacon Civic News (AI-generated illustration)" \
  -XMP-dc:Rights="© Beacon Civic News" \
  input.png
```
*(This strips camera/GPS/workstation history and individual designer names while keeping ICC color profiles, IPTC AI-origin declarations, and rights metadata.)*

#### Step 3: Transcode to WebP/JPEG without `-strip`
- Convert to web delivery formats while preserving color profiles and sanitized XMP/IPTC metadata:

```bash
magick input.png -quality 82 -define webp:method=6 output.webp
```
- **CDN rule:** Do **not** let a downstream CDN/image proxy (Cloudflare, Fastly, Imgix, etc.) strip metadata or re-encode on the fly after signing. Either generate all responsive breakpoints in CI *before* Step 4, or configure the CDN to preserve `APP11`/C2PA and IPTC/XMP chunks and sign at the edge.

#### Step 4: Re-sign every final web derivative with Beacon’s C2PA certificate
- Because transcoding invalidates the input’s hard binding, re-sign each final WebP/JPEG derivative in CI using `c2patool` (backed by Beacon Civic News’s X.509 certificate in KMS/HSM and a trusted TSA timestamp), chaining the archived raw API master as a **parent ingredient**:

```bash
c2patool output.webp \
  -m manifest.json \
  -p raw_api_master.png \
  -o output.signed.webp
```

Minimal `manifest.json` requirements:
- **`claim_generator_info`:** Beacon Civic News CI Pipeline
- **`parent` (`-p raw_api_master.png`):** Embeds/links the original API master as a `c2pa.ingredient`, preserving the generator’s original C2PA manifest in the provenance chain.
- **`c2pa.actions` (v2):** Declare `c2pa.converted` / `c2pa.resized` / `c2pa.edited` with `digitalSourceType: "http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"` (or `compositeWithTrainedAlgorithmicMedia` if combined with human-created art).
- **Optional defense-in-depth:** Add a C2PA **soft binding** (`c2pa.soft-binding`) linked to a remote manifest repository so provenance can be recovered even if third-party social platforms strip metadata after publication.

#### Step 5: Enforce mandatory visible (manifest) disclosure in the CMS & frontend
- Machine-readable metadata alone does not satisfy EU AI Act Art. 50(4).
- Add a required `media_origin` field in the CMS (auto-populated from C2PA/IPTC `DigitalSourceType`) that **cannot be overridden to hide AI origin**.
- Automatically render a clear, accessible visible label directly on/adjacent to every photorealistic synthetic image—e.g., an on-image badge/icon aligned with the EU Article 50 Code of Practice plus a persistent caption (`"AI-generated illustration / Beacon Civic News"`), reflected in `alt` text and Schema.org `ImageObject` markup.

#### Step 6: Add blocking CI verification gates
Fail the build if any synthetic asset fails these four checks:
1. **Valid C2PA signature & hard binding:** `c2patool output.signed.webp --detailed` succeeds with no `validation_status` errors and a valid trusted timestamp.
2. **IPTC AI declaration present:** `exiftool -s3 -XMP-iptcExt:DigitalSourceType output.signed.webp` returns `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia` (or `compositeWithTrainedAlgorithmicMedia`).
3. **Privacy denylist clean:** Confirm `EXIF`, `GPS`, `XMP-xmpMM`, and personal designer paths/names are absent.
4. **Visible disclosure coupled:** Verify the CMS publishing payload includes the mandatory visible AI disclosure flag/caption for every asset marked synthetic. *(Optionally, run the AI vendor’s watermark detector on the final WebP/JPEG if relying on the pixel watermark as a secondary layer.)*
