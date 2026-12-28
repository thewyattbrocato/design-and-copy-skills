A standard **"strip all metadata" optimizer will break both compliance and, in some cases, visual fidelity**—and surprisingly, it still misses privacy leaks already baked inside signed C2PA manifests.

The core rule is ordering: **never scrub metadata *after* signing.** Instead, split the pipeline into **quarantine → render final derivatives → allowlist metadata hygiene (with IPTC AI tags) → C2PA redaction or fresh org signing → metadata-passthrough CDN delivery → live post-CDN dual verification.**

---

### 1. What Breaks With a Standard "Strip All Metadata" Optimizer

#### A. Silent deletion of provenance containers
Tools like `magick -strip`, Sharp/`libvips` defaults, `exiftool -all=`, `jpegtran -copy none`, TinyPNG, Squoosh, and most CDN auto-optimizers discard non-pixel segments/chunks where both C2PA and IPTC live:

| Format | C2PA Manifest Container (Deleted) | XMP / IPTC Container (Deleted) |
| :--- | :--- | :--- |
| **JPEG** | `APP11` (`0xFFEB`, JUMBF) | `APP1` (XMP) / `APP13` (IPTC IIM) |
| **PNG** | `caBX` private ancillary chunk | `iTXt` / `tEXt` (XMP) |
| **WebP** | `C2PA` RIFF chunk (end of file) | `XMP ` RIFF chunk |
| **AVIF / HEIF** | Top-level `uuid` box (`d8fec3d6-1b0e-483c-9297-5828877ec481`) | XMP metadata item |
| **TIFF / DNG** | Dedicated private IFD tag | XMP / IPTC IFD tags |

**Impact:** Content Credentials appear **absent**, and `XMP-iptcExt:DigitalSourceType` disappears. Newsroom DAMs, search/social platforms, and EU compliance checks receive unlabeled assets.

#### B. Cryptographic invalidation (even with "surgical" stripping)
C2PA relies on **hard bindings** (e.g., `c2pa.hash.data` SHA-256 hashes over the asset's byte stream with specific exclusion ranges).
* **Even if you leave `APP11`/`caBX`/`uuid` untouched**, removing EXIF/GPS/XMP bytes or re-encoding/resizing pixels alters the hashed byte stream and invalidates the manifest.
* Validators then report **`Invalid` / hash mismatch (tampered)**—which is worse for press trust than an absent manifest.
* **ExifTool cannot edit, redact, or re-sign C2PA JUMBF manifests.** It can only read them or delete the entire block (`-jumbf:all=`).

#### C. Leaks *inside* C2PA & unintended collateral stripping
* **Hidden privacy leak:** Outer metadata scrubbers do not touch data that upstream apps copied *inside* the signed JUMBF store—such as `stds.exif` (camera serials, GPS), `c2pa.ingredient(.v3)` (`title` filenames, embedded thumbnails), `claim_generator_info`, or `softwareAgent` fields. Security audits that only check outer EXIF will miss these.
* **Color & rotation regressions:** Blind `-strip`/`-all=` drops the **ICC color profile** (Display P3 renders washed out in browsers) and **EXIF `Orientation`** (images render sideways).
* **Regulatory exposure (as of December 2026):** Under the EU AI Act, **Article 50** transparency obligations took effect on **August 2, 2026**, and the transitional grace period under **Regulation (EU) 2026/1744** for Article 50(2) machine-readable marking on pre-August-2 generative AI systems expired **December 2, 2026**. The EU's finalized *Code of Practice on Transparency of AI-Generated Content* (June 2026) and Guidelines (July 20, 2026) center on dual-layer marking—digitally signed, tamper-evident metadata (C2PA) plus imperceptible watermarking. Actively stripping signed provenance markers creates avoidable audit and compliance risk. *(Have Legal confirm whether any of the 40 images also trigger **visible** disclosure obligations, e.g., realistic synthetic/deepfake depictions or public-interest text.)*

---

### 2. Key Architecture Decision: Public Inline Chain vs. Vaulted Chain

Before processing the 40 assets, decide how to handle **upstream** C2PA manifests if any contain sensitive tags:

| Approach | When to Use | Privacy Guarantee | Provenance Trade-Off |
| :--- | :--- | :--- | :--- |
| **Option A: Fresh Kestrel-Signed Export + Private Vault** *(recommended default for strict privacy)* | Upstream manifests contain unredactable workstation paths, PII, `stds.exif`, or tool metadata inside **protected** fields (`c2pa.actions(.v2)` or `ingredient.title`). | **Highest** — zero upstream EXIF, paths, or thumbnails enter the public file. | Public validators show Kestrel Mobility's verified signature + AI `digitalSourceType`, not the raw upstream generator certificate inline. Original untouched masters + manifest JSONs stay hash-linked in an immutable private compliance vault. |
| **Option B: C2PA Redaction + Re-Sign with Parent Ingredient** | Upstream manifests contain sensitive fields **only** in redactable assertions (e.g., `stds.exif`, ingredient thumbnails, custom metadata) and nothing sensitive in protected fields. | **High** — *only* if every sensitive field is verified redacted inside the output binary. | Preserves the inline parent-to-child provenance chain in public validators. Note: C2PA forbids redacting `c2pa.hash.*` and `c2pa.actions(.v2)` itself. |

---

### 3. Exact Metadata-Hygiene & Export Workflow (40 Assets)

#### Step 1 — Quarantine & Dual-Layer Baseline Audit
Archive all 40 approved masters **untouched** in an access-restricted compliance bucket (with SHA-256 checksums) so you always retain the original signed chain of custody. Then inspect **both** layers to see where leaks actually sit:

```bash
# Outer EXIF / GPS / XMP / MakerNotes / Photoshop paths / PNG text chunks
exiftool -G1 -a -s -u master_01.png > audit_outer_01.txt

# Inner C2PA JUMBF manifest, assertions, ingredients, and thumbnails
c2patool master_01.png --detailed > audit_c2pa_01.json
```

Flag hits across:
* **Outer tags:** `GPS:*`, `MakerNotes:*`, camera/lens serial numbers, `XMP-xmp:CreatorTool`, `XMP-xmpMM:DocumentID`/`OriginalDocumentID`/`History`, `XMP-photoshop:DocumentAncestors`, `Photoshop:*` (IRB path/print blocks), `IPTC:OriginatingProgram`, PNG `tEXt`/`iTXt`/`zTXt`, local paths (`/Users/...`, `C:\...`), usernames.
* **Inner C2PA:** `stds.exif`, `c2pa.ingredient*` (`title`, `thumbnail`), `claim_generator_info`, `c2pa.actions(.v2)` `softwareAgent`/parameters.
* **Invisible watermarks:** Note whether the AI vendor embedded pixel-level watermarks (e.g., SynthID); avoid aggressive denoising or excessive recompression in Step 2 so they survive as a secondary detection layer.

#### Step 2 — Render Final Delivery Derivatives *First*
Generate **every** final format and responsive breakpoint now (zero resizing, cropping, or transcoding is allowed after Step 4):
* Press kit masters (e.g., high-res JPEG/PNG/TIFF) and web hero variants (e.g., AVIF/WebP/JPEG at exact `srcset` widths).
* **Bake in orientation and convert color space before stripping** (do not run `-strip` before converting Display P3 to sRGB):
  ```bash
  # Example: rotate pixels per EXIF Orientation, convert to sRGB, save derivative
  magick master_01.png -auto-orient -profile sRGB_v4.icc -quality 90 kestrel-hero-01-1600w.jpg
  ```
* **Sanitize filenames** so slugs contain no ticket IDs, draft numbers, or employee initials (e.g., `kestrel-launch-hero-01-1600w.jpg`).

#### Step 3 — Allowlist-Based Metadata Hygiene + IPTC Provenance Injection
Use an **allowlist** (strip everything, restore only ICC color profile, and write clean org-level + IPTC AI provenance tags). Run this **before** C2PA signing:

```bash
exiftool -overwrite_original -all= \
  -tagsfromfile @ -icc_profile:all \
  -XMP-iptcExt:DigitalSourceType="http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia" \
  -XMP-dc:Creator="Kestrel Mobility" \
  -XMP-dc:Rights="© 2026 Kestrel Mobility. All rights reserved." \
  -XMP-photoshop:Credit="Kestrel Mobility" \
  -IPTC:Credit="Kestrel Mobility" \
  -IPTC:CopyrightNotice="© 2026 Kestrel Mobility" \
  -XMP-xmpRights:Marked=True \
  kestrel-hero-01-1600w.jpg
```

* **Set the exact IPTC `DigitalSourceType` URI per asset** (do *not* use informal labels like `DigitalArt`):
  * **Fully AI-generated:** `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`
  * **Real photo edited/composited with generative AI** (inpainting, outpainting, AI cleanup/background swap): `http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`
  * *(If real capture mixed with non-trained CGI/3D only: `http://cv.iptc.org/newscodes/digitalsourcetype/compositeSynthetic`.)*
* **Container note:** For **PNG, WebP, and AVIF**, `XMP-iptcExt:DigitalSourceType` is the canonical carrier; legacy `-IPTC:*` (IIM) applies mainly to JPEG/TIFF and is skipped or ignored in modern containers.
* Add press captions (`-XMP-dc:Description`) if required by PR, using reviewed org copy only.

#### Step 4 — Apply C2PA Signature as the Final Byte-Level Operation
Sign every sanitized derivative using an **HSM/KMS-backed X.509 certificate** chaining to a CA recognized on the C2PA Trust List, plus an RFC 3161 timestamp authority (`ta_url`). Self-signed certs will render as unrecognized/untrusted in validators.

Example `manifest.json` (Option A — fresh org-signed export, zero private keys stored on disk in production):

```json
{
  "alg": "es256",
  "ta_url": "http://timestamp.digicert.com",
  "claim_generator_info": [
    {
      "name": "Kestrel Mobility Publishing Pipeline",
      "version": "1.0.0"
    }
  ],
  "assertions": [
    {
      "label": "c2pa.actions.v2",
      "data": {
        "actions": [
          {
            "action": "c2pa.created",
            "digitalSourceType": "http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia"
          }
        ]
      }
    }
  ]
}
```

```bash
# Option A: sign sanitized derivative fresh (no raw upstream manifest embedded)
# In production, wire c2patool/c2pa-rs to your HSM/KMS remote signer instead of local key files
c2patool kestrel-hero-01-1600w.jpg -m manifest.json -o signed/kestrel-hero-01-1600w.jpg

# Option B (only if keeping an upstream parent after verifying redactable assertions):
# Include "redactions": ["self#jumbf=.../stds.exif"] and c2pa.redacted / c2pa.edited in manifest.json
c2patool kestrel-hero-01-1600w.jpg -m manifest_redact.json -p master_01.png -o signed/kestrel-hero-01-1600w.jpg
```

* Match `digitalSourceType` **identically** between outer `XMP-iptcExt:DigitalSourceType` and inner `c2pa.actions.v2`.
* Put **no** internal usernames, local paths, or workstation names in `claim_generator_info`, `title`, or custom assertions.
* Store the resulting `sha256sum` of every signed output alongside the vaulted master checksum and the asset's IPTC classification in your compliance ledger.

#### Step 5 — Configure CDN & Press Distribution as Metadata-Passthrough
* **Disable on-the-fly image optimization, resizing, format auto-conversion, and metadata stripping** on the CDN paths serving these 40 launch assets (e.g., Cloudflare Polish/Images, Fastly Image Optimizer, Imgix, Cloudinary, Akamai Image Manager, Netlify Image CDN). Edge re-encoding silently strips `APP11`/`caBX`/`C2PA`/`uuid` boxes and invalidates hard bindings.
* Serve the **pre-signed responsive variants** as static, immutable objects (`Cache-Control: public, max-age=31536000, immutable`).
* For **press kits**, provide direct downloads of the signed files (or an uncompressed/lossless ZIP) with clean `Content-Disposition` filenames, and include a one-line note advising journalists/CMS teams not to strip Content Credentials or rely on screenshots if retaining provenance matters.

#### Step 6 — Automated Dual-Gate Verification (Pre-Upload *and* Live CDN Fetch)
Run validation on **every signed variant** twice—once before upload and once on bytes **fetched back from the live public CDN URL**:

```bash
curl -sSL https://cdn.kestrelmobility.example/launch/kestrel-hero-01-1600w.jpg -o /tmp/live.jpg

# 1. Byte-identity check (proves CDN did not re-encode or drop chunks)
sha256sum signed/kestrel-hero-01-1600w.jpg /tmp/live.jpg

# 2. Privacy gate — must return ZERO matches in outer tags AND decoded C2PA JSON
exiftool -G1 -a -s /tmp/live.jpg | grep -iE 'GPS|Serial|MakerNote|CreatorTool|DocumentAncestor|DocumentID|/Users/|C:\\|workstation|@kestrel'
c2patool /tmp/live.jpg --detailed > /tmp/live_c2pa.json
grep -iE 'GPS|Serial|MakerNote|CreatorTool|DocumentAncestor|/Users/|C:\\|workstation|@kestrel' /tmp/live_c2pa.json

# 3. Provenance gate — inspect validation_status (must have no errors), trust chain, timestamp, and matching DigitalSourceType
c2patool /tmp/live.jpg --detailed
```

Also spot-check one file per export format (JPEG, PNG, WebP, AVIF) in a public Content Credentials validator (e.g., Content Credentials Verify) to confirm the trust chain and timestamp validate cleanly, and visually check orientation and color accuracy across desktop and mobile browsers before green-lighting launch.

---

### Bottom-Line Checklist
1. **Archive first:** Raw signed masters + hashes stay in a private compliance vault.
2. **One-way order:** Render final pixels & sRGB → allowlist `exiftool -all=` + ICC + exact IPTC `DigitalSourceType` URI → final `c2patool` sign (HSM cert + TSA).
3. **Zero post-signing mutation:** CDN passes signed bytes through untouched (`sha256sum` matches live URL).
4. **Dual gate passes:** Privacy regex returns zero hits in *both* outer EXIF/XMP and decoded C2PA JSON; `c2patool` shows valid signature, trusted CA, valid timestamp, and matching AI assertions.
5. **Legal sign-off:** Confirm whether any launch visuals also require **visible** on-page/caption AI labels under EU AI Act Article 50 alongside the machine-readable metadata.
