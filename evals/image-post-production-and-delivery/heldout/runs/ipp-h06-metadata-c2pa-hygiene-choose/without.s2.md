Running a standard “strip all metadata” optimizer resolves Security’s requirement by breaking Compliance’s—and often leaves privacy leaks behind inside embedded provenance containers. You cannot safely run a blanket stripper on already-signed assets; you need to **freeze originals, render final variants, allowlist-strip outer metadata, re-sign cleanly (redacting sensitive ingredient assertions), verify both layers, and lock down CDN delivery.**

---

### 1. What Breaks With a Standard “Strip All Metadata” Optimizer

* **C2PA JUMBF containers are wiped:** Content Credentials live inside JUMBF structures mapped to format-specific containers—JPEG `APP11`, PNG `caBX` chunks, WebP `C2PA` chunks, and AVIF/HEIF ISOBMFF metadata boxes. Tools like `exiftool -all=`, ImageMagick `-strip`, `sharp` defaults, `jpegtran -copy none`, and default CDN optimizers discard these blocks as non-visual metadata, severing provenance completely.
* **Cryptographic hard-binding fails (`assertion.dataHash.mismatch`):** Even if an optimizer happens to keep the JUMBF block, two common operations break the signature:
  * **Any pixel re-encode, resize, or format conversion** (e.g., JPEG → WebP/AVIF, or even a high-quality re-save) changes the bytes covered by `c2pa.hash.data` (or `c2pa.hash.bmff.*` for AVIF/HEIF).
  * **Post-signing EXIF/XMP/IPTC stripping:** By default, `c2pa.hash.data` hashes the entire file except the manifest store’s explicit `exclusions` byte ranges. Removing `APP1` EXIF, `APP13`/IPTC, or XMP *after* signing invalidates the hash or shifts byte offsets—producing an **invalid/tampered credential** (worse for press trust than a missing one).
* **IPTC AI provenance tags disappear:** Deleting XMP wipes `XMP-iptcExt:DigitalSourceType` (`trainedAlgorithmicMedia` or `compositeWithTrainedAlgorithmicMedia`). Pressrooms, DAMs, search engines, and merchant/ad platforms check this field directly even when they don’t parse C2PA.
* **EU & launch compliance exposure:** EU AI Act **Article 50** transparency obligations took effect on **August 2, 2026** (and the Digital Omnibus Regulation (EU) 2026/1744 grace period for pre-August legacy models ended **December 2, 2026**). Shipping EU-bound AI-assisted assets with stripped or broken machine-readable provenance undermines Article 50 detectability expectations (Article 99 penalties reach up to €15M or 3% of worldwide annual turnover, where applicable) and risks downstream press/platform rejection. Also, heavy lossy re-encoding can degrade imperceptible pixel-level watermarks (e.g., SynthID), which pair with C2PA/IPTC in the EU Code of Practice’s dual-layer approach.
* **Visual regressions:** Blanket `-strip` / `-all=` removes `ICC_Profile` (causing washed-out or shifted brand colors between sRGB and Display P3) and `Orientation` (rotated images).
* **Security blind spot (inner-manifest leaks):** Stripping *only* outer EXIF/XMP leaves any sensitive data stored **inside** a preserved C2PA manifest intact—including `stds.exif` (GPS/camera serials), `stds.iptc.photo-metadata`, `c2pa.metadata`, local file paths in `dc:title`, creator fields, and embedded `c2pa.thumbnail.ingredient` preview thumbnails (which may expose pre-crop or identifying content).

---

### 2. Recommended Metadata-Hygiene & Export Workflow (40 Assets)

With only 40 launch images, run this deterministically across **100% of exported files** rather than sampling.

#### Step 0 — Freeze Masters & Audit Both Metadata Layers
Never modify approved originals in place. Archive all 40 untouched masters (with original raw provenance) in a private, access-controlled audit vault for legal chain-of-custody. Run both tools on working copies to inventory outer tags **and** inner C2PA assertions:

```bash
# Outer container metadata (EXIF, GPS, MakerNotes, Photoshop/8BIM, XMP history/paths, JUMBF)
exiftool -a -G1 -s -ee \
  -EXIF:all -GPS:all -MakerNotes:all -IPTC:all -Photoshop:all -XMP:all -JUMBF:all \
  master.jpg

# Inner C2PA manifest tree, validation status, manifest labels, and assertion URIs
c2patool master.jpg --info
c2patool master.jpg -d > audit_master.json
```

For each image, record the exact IPTC `DigitalSourceType` URI before stripping:
* **Fully AI-generated:** `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`
* **Real photo edited/augmented with generative AI (likely most “AI-assisted” shots):** `http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia`

#### Step 1 — Render Final Pixel Variants *Before* Signing
Perform all pixel operations once, prior to any hygiene stripping or signing:
1. Bake orientation into pixels (auto-rotate) so `Orientation` doesn’t have to be preserved.
2. Convert color profiles to delivery targets (e.g., sRGB for web; approved ICC profile for press).
3. Export every required dimension and format (press JPEG/PNG; web AVIF/WebP/JPEG). Avoid aggressive denoising/blur filters that weaken imperceptible pixel watermarks.
4. Treat **each final rendition file** as a distinct asset to be signed independently—never convert formats or resize after signing.

#### Step 2 — Allowlist-Strip Outer Container Metadata (Pre-Signing Only)
Use an **allowlist**, never a denylist (denylists routinely miss `MakerNotes`, `Photoshop:8BIM`, `XMP-crs`, `XMP-xmpMM:History`/`DerivedFrom`, `EXIF:Software`, and workstation paths). Run this on each **pre-signed rendition copy** (not the archived master, and not after final C2PA signing):

```bash
exiftool -overwrite_original \
  -all= \
  --icc_profile:all \
  -tagsfromfile @ \
  -XMP-iptcExt:DigitalSourceType \
  -XMP-dc:Rights \
  -XMP-photoshop:Credit \
  rendition_clean.jpg
```

* If orientation was *not* baked into pixels in Step 1, add `-Orientation`.
* Ensure `XMP-dc:Rights` and `XMP-photoshop:Credit` contain only corporate launch values (e.g., `Kestrel Mobility`), never personal workstation usernames.
* Because `DigitalSourceType` lives in XMP (`XMP-iptcExt:DigitalSourceType`), this keeps IPTC AI provenance intact without leaving any EXIF, GPS, MakerNotes, or `xmpMM` path history behind. *(Verify with your press partners whether any legacy ingest still expects corporate credit fields in IPTC IIM; there is no IIM equivalent for `DigitalSourceType`.)*

#### Step 3 — Re-Attach Clean C2PA Credentials via Re-Signing
Sign each sanitized rendition **once** with Kestrel Mobility’s organization X.509 certificate (CA-issued / C2PA Trust List–aligned, via HSM/KMS and an RFC 3161 timestamp authority—not a developer laptop cert). Choose between two paths based on what Step 0 found inside the master’s manifest:

* **Path A (Preferred — parent `c2pa.actions` and `claim_generator` contain no PII/paths):**
  Preserve the upstream provenance chain by attaching the archived master as a `parentOf` ingredient, **redacting** sensitive assertions (e.g., `stds.exif`, `c2pa.metadata`, sensitive `stds.iptc.photo-metadata`) via exact JUMBF URIs from `audit_master.json`, omitting any sensitive ingredient thumbnail, and pairing with `c2pa.redacted` plus `c2pa.actions.v2`:

  ```json
  {
    "title": "kestrel-launch-hero-01.jpg",
    "claim_generator_info": [
      { "name": "Kestrel Mobility Export Pipeline", "version": "1.0.0" }
    ],
    "ingredients": [
      {
        "file": "archive/master_01.jpg",
        "title": "kestrel-master-01",
        "relationship": "parentOf"
      }
    ],
    "redactions": [
      "self#jumbf=/c2pa/<manifest_label_from_audit>/c2pa.assertions/stds.exif"
    ],
    "assertions": [
      {
        "label": "c2pa.actions.v2",
        "data": {
          "actions": [
            { "action": "c2pa.opened" },
            {
              "action": "c2pa.redacted",
              "parameters": {
                "reason": "Removed camera/EXIF metadata prior to public distribution"
              }
            },
            {
              "action": "c2pa.edited",
              "digitalSourceType": "http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia"
            }
          ]
        }
      }
    ]
  }
  ```

  *(Exact `<manifest_label_from_audit>` and assertion label must match `c2patool -d`; otherwise signing fails with `AssertionRedactionNotFound`. Redacted boxes become zero-filled placeholders so verifiers see intentional privacy redaction rather than tampering. Use `c2pa.created` only for fresh manifests with no parent; keep `digitalSourceType` identical to `XMP-iptcExt:DigitalSourceType`.)*

* **Path B (Fallback — non-redactable PII/paths trapped in parent `c2pa.actions` or `claim_generator`):**
  C2PA forbids redacting `c2pa.actions`/`c2pa.actions.v2`, `c2pa.hash.*`, or a manifest’s own assertions. If a local path, internal project name, or employee username is baked inside a parent’s protected `c2pa.actions` or `claim_generator`, **do not** embed that parent manifest in the public file. Keep the full raw parent chain linked internally in Kestrel’s audit vault and—with Compliance/Legal sign-off—mint a fresh corporate-signed manifest directly on `rendition_clean.jpg` with a sanitized `title`, corporate `claim_generator_info`, `c2pa.actions.v2` declaring the exact `digitalSourceType`, and no `stds.exif`, GPS, or raw thumbnails.

Sign the clean rendition using an external signer backed by HSM/KMS (never a loose private key on a workstation):

```bash
c2patool rendition_clean.jpg \
  -m manifest_01.json \
  --signer-path /path/to/kestrel-kms-signer \
  -o export/kestrel-launch-hero-01.jpg \
  --force
```

*(Note: verify `c2pa.thumbnail.ingredient` isn’t re-inserting sensitive uncropped previews; strip/replace thumbnails in the ingredient definition if needed.)*

#### Step 4 — Automated Dual-Layer QA Gate (All 40 × Variants)
Fail the release build if any exported file fails any check:
1. **Privacy gate:** Scan *both* `exiftool -a -G1 -s -ee` output and `c2patool -d` JSON output for forbidden keys (`GPS`, `MakerNotes`, `Photoshop`, `XMP-xmpMM`, `SerialNumber`, `Artist`, `CreatorTool`, `stds.exif`) and path/username patterns (`/Users/`, `/home/`, `C:\\`, internal hostnames, employee IDs). Inspect any remaining embedded thumbnails.
2. **Provenance gate:** Run `c2patool <export> --info` and verify zero validation errors, trusted organization signature (and timestamp), active manifest present, and matching `digitalSourceType` between `c2pa.actions.v2` and `XMP-iptcExt:DigitalSourceType`. Spot-check final files in Content Credentials Verify.
3. **Display gate:** Confirm `ICC_Profile` is present and pixel dimensions/orientation match approved layouts.

#### Step 5 — CDN & Pressroom Delivery Guardrails
* **Disable automatic metadata-stripping optimization** on the launch prefix/bucket.
* **Preferred:** Serve your pre-signed renditions via **byte-for-byte pass-through** (no on-the-fly resize/re-encode).
* **If dynamic edge resizing/reformatting is required:** Enable explicit C2PA-aware transformation/re-signing settings—e.g., Cloudflare Images *Preserve Content Credentials*, Fastly Image Optimizer `metadata=c2pa`, or Cloudinary’s C2PA preservation/re-signing. (Double-check Imgix or any custom proxy pipeline before enabling.)
* **Verify live edge bytes:** `curl` the public CDN URLs (EU and NA edge nodes) and re-run `c2patool --info` and `exiftool` on the *delivered* responses, not just local files.
* **Pressroom downloads:** Distribute untouched pre-signed files from object storage/ZIP—bypass CMS uploaders that silently re-save JPEGs or strip XMP/APP11.

#### Step 6 — Fix Upstream Authoring Before the Next Launch
Disable GPS tagging, strip local paths from export presets, and route creative tool exports through a shared Kestrel DAM/service identity rather than personal workstations so future assets never trap non-redactable PII in `c2pa.actions` and Path A works 100% of the time.
