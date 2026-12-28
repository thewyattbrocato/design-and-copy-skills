Do **not** run a standard “strip all metadata” optimizer, and do **not** strip EXIF/GPS *after* C2PA signing. Both break traceability.

For Kestrel’s 40 launch assets, the safe architecture is: **render final sizes → audit/vault signed originals → allowlist-scrub metadata → sign C2PA *last* → disable lossy CDN mutations → gate every exported file with automated checks.**

---

### 1. What Breaks If You Run a Standard “Strip All Metadata” Optimizer

A blanket optimizer (`exiftool -all=`, ImageMagick `-strip`, `sharp` defaults, or typical CDN auto-optimization) causes five separate failures:

1. **Destroys the C2PA JUMBF container.** C2PA manifests live inside dedicated binary containers separate from EXIF—**`APP11`** segments in JPEG, **`caBX`** chunks in PNG, and **`uuid`** boxes in BMFF containers (HEIC/AVIF). A blanket strip deletes the entire Content Credential, so `c2patool` reports no manifest found.
2. **Wipes IPTC/XMP AI provenance assertions.** Fields like `XMP-iptcExt:DigitalSourceType` live inside the XMP packet and are deleted along with unwanted workstation tags, breaking pressroom, search-engine, and platform AI labeling.
3. **Breaks hard-binding verification *even if* the optimizer “spares” C2PA.** This is the most common trap: in a C2PA manifest, the `c2pa.hash.data` assertion computes a cryptographic hash over the file bytes while excluding **only** the manifest container itself (e.g., `APP11` / `caBX`), **not** `APP1`/EXIF/XMP. If a tool deletes GPS, camera EXIF, or `xmpMM:History` *after* signing, the byte stream and offsets change and validators fail with **`assertion.dataHash.mismatch`**.
4. **Shifts hero product colors.** Stripping `ICC_Profile` drops color-space info, leaving wide-gamut or tagged press assets washed out or shifted in browsers and print workflows.
5. **Breaks silently downstream on the CDN.** Auto-resizing, JPEG→WebP/AVIF transcoding, or recompression invalidates hard bindings—and heavy lossy recompression can degrade invisible pixel-level watermarks (e.g., SynthID) emitted by upstream AI tools.

**EU compliance note (as of December 2026):** EU AI Act **Article 50** entered into application on **August 2, 2026**, and the transition grace period for pre-existing generative AI systems’ machine-readable marking (Article 50(2)) closed on **December 2, 2026**. Stripping C2PA/IPTC destroys the machine-readable traceability layer Kestrel relies on. Also confirm with legal whether any EU-bound press images trigger **Article 50(4)** deployer disclosure duties—hidden metadata alone does not replace visible labeling where law requires human-perceptible disclosure.

---

### 2. The Privacy Trap Security Often Misses

Stripping camera EXIF and surface XMP is **not** sufficient to protect Kestrel’s privacy requirements. **C2PA manifests themselves can leak sensitive internal data:**

- **Local file paths & internal project names** inside `dc:title`, ingredient references, or `c2pa.actions` parameters (e.g., `/Users/jdoe/Kestrel-Launch-Confidential/...`).
- **Gathered legacy metadata (`stds.exif`)** copied into the manifest (GPS, camera/lens serial numbers, owner names).
- **Embedded thumbnails (`c2pa.thumbnail`)** showing earlier *uncropped, unblurred, or pre-retouch* versions of launch hardware.
- **Workstation / tool fingerprints** in `claim_generator` or `softwareAgent`.

Because C2PA is tamper-evident, you cannot delete fields inside an already-signed manifest. And under the C2PA spec, while a child claim can redact allowed prior assertions like `stds.exif`, it **cannot redact `c2pa.actions` or `c2pa.hash.*`** and cannot self-redact assertions created in the same manifest.

---

### 3. Metadata Policy Summary

| Metadata Category | Action | Where It Lives / Example |
| :--- | :--- | :--- |
| Camera EXIF, GPS, MakerNotes, serials | **Strip (pre-sign)** | `EXIF:*`, `GPS:*`, `MakerNotes:*`, `BodySerialNumber`, `LensSerialNumber`, `HostComputer` |
| Workstation & edit-history leaks | **Strip (pre-sign)** | `XMP-xmpMM:History`, `XMP-photoshop:DocumentAncestors`, `XMP-crs:RawFileName`, `XMP-xmp:CreatorTool`, `dc:title` if it holds a path |
| Internal paths / uncropped thumbnails in prior C2PA | **Audit; redact or vault + clean re-sign** | `stds.exif`, `c2pa.thumbnail`, ingredient `dc:title`, `c2pa.actions` parameters |
| Color profile | **Preserve** | `ICC_Profile` (convert to sRGB for web renditions prior to signing) |
| Public rights & attribution (approved only) | **Preserve / set cleanly** | `XMP-dc:Rights`, `XMP-dc:Creator` (org name, not personal login), `XMP-photoshop:Credit`, `XMP-xmpRights:WebStatement` |
| IPTC AI provenance | **Preserve / set full URI** | `XMP-iptcExt:DigitalSourceType` |
| C2PA Content Credentials | **Sign *last* (production X.509 + TSA)** | `APP11` (JPEG) / `caBX` (PNG) / `uuid` (BMFF) containing `c2pa.actions.v2` |

---

### 4. Exact Metadata-Hygiene & Export Workflow (40 Images)

#### Step 1: Classify each asset’s exact IPTC `DigitalSourceType` URI
Don’t use short strings or a one-size-fits-all label. Map each of the 40 images to its true **full IPTC URI**:

| Asset Type | Full `DigitalSourceType` URI |
| :--- | :--- |
| Fully generated by generative AI | `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia` |
| Real photo + generative AI edits (inpainting, outpainting, gen-fill) | `http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia` |
| Real photo + non-generative ML only (denoising, sharpening, upscaling) | `http://cv.iptc.org/newscodes/digitalsourcetype/algorithmicallyEnhanced` |

#### Step 2: Inspect existing manifests & archive untouched originals
Run an inspection pass across all 40 source masters before modifying anything:

```bash
# Inspect C2PA manifests (paths, thumbnails, stds.exif, validation errors)
for f in ./masters/*; do
  c2patool "$f" --detailed > "./audit/$(basename "$f").c2pa.json"
done

# Inspect JUMBF boxes and surface metadata groups
exiftool -a -G3 -s -jumbf:all ./masters/ > ./audit/jumbf_inventory.txt
```

Store the **untouched, original masters** (including any upstream AI provider’s signed C2PA manifest) in a **private, access-controlled audit vault** retained for legal/regulatory inquiries.

#### Step 3: Export final delivery renditions *before* sanitizing and signing
Generate every exact size and format Kestrel needs for web and press **upfront** (e.g., `hero-2400.jpg`, `hero-1200.webp`, `press-print.jpg`, `press-master.png`), converting web variants to sRGB and keeping lossless or high-quality encoding so any upstream invisible watermark isn’t needlessly degraded.

- Because hard bindings break on resize or transcode, **every derivative gets sanitized and signed individually**.

#### Step 4: Run an allowlist-based metadata scrub (pre-signing only)
Write to a new directory so originals remain intact. Using `-all=` with `-tagsfromfile @` is safer than denylisting individual tags because it wipes unknown vendor, MakerNote, XMP history, and path fields by default:

```bash
mkdir -p ./sanitized ./signed

# First: wipe everything except ICC profile and approved public XMP/IPTC tags.
# Note: -all= intentionally removes any prior JUMBF box here, so this command
# prepares clean bytes for Step 5 (never run it after signing).
exiftool -all= \
  -tagsfromfile @ \
  -icc_profile:all \
  -XMP-iptcExt:DigitalSourceType \
  -XMP-dc:Rights \
  -XMP-dc:Creator \
  -XMP-photoshop:Credit \
  -XMP-xmpRights:Marked \
  -XMP-xmpRights:WebStatement \
  -o ./sanitized/ \
  ./renditions/
```

For any file whose `DigitalSourceType` wasn’t already populated (or was written as a short token instead of the full URI), set it explicitly **before** Step 5:

```bash
exiftool -overwrite_original \
  -XMP-iptcExt:DigitalSourceType="http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia" \
  ./sanitized/hero-01-2400.jpg
```

#### Step 5: Apply C2PA Content Credentials *last* (choose the right path per asset)

Use a production X.509 signing certificate (Kestrel’s organization identity, not a dev cert) and an RFC 3161 Time Stamp Authority (`ta_url`) so signatures remain verifiable after certificate expiration. Keep keys in `settings.toml` or HSM/KMS tooling—not inside manifest JSON files:

```toml
# settings.toml
[signer]
alg = "es256"
sign_cert = "/secure/certs/kestrel-c2pa-chain.pem"
private_key = "/secure/keys/kestrel-c2pa.key"
ta_url = "http://timestamp.digicert.com"
```

Create a sanitized manifest template per `DigitalSourceType` (no local paths, generic org `claim_generator_info`, accurate `c2pa.actions.v2`):

```json
{
  "claim_generator_info": [
    {
      "name": "Kestrel Mobility Asset Pipeline",
      "version": "1.0.0"
    }
  ],
  "title": "Kestrel Launch Asset 01",
  "assertions": [
    {
      "label": "c2pa.actions.v2",
      "data": {
        "actions": [
          {
            "action": "c2pa.created",
            "digitalSourceType": "http://cv.iptc.org/newscodes/digitalsourcetype/compositeWithTrainedAlgorithmicMedia"
          },
          {
            "action": "c2pa.published"
          }
        ]
      }
    }
  ]
}
```

Then follow the **two-path rule** based on your Step 2 audit:

- **Path A — Clean re-sign (when the upstream manifest contains unredactable leaks like local paths in `c2pa.actions` or sensitive uncropped `c2pa.thumbnail` images):**  
  Sign the sanitized derivative directly as a clean Kestrel-issued manifest (honestly declaring the exact AI `digitalSourceType`—never masking AI involvement), while keeping the original upstream-signed master in the private audit vault:
  ```bash
  c2patool ./sanitized/hero-01-2400.jpg \
    --settings ./settings.toml \
    -m ./manifests/composite-ai.json \
    -o ./signed/hero-01-2400.jpg
  ```
- **Path B — Ingredient-chained sign + redaction (when an upstream provider manifest must stay embedded in the public chain and is free of unredactable leaks):**  
  Chain the parent with `--parent` (`-p`) and use C2PA `redactions` to drop redactable prior assertions such as `stds.exif` (note: do **not** target `c2pa.actions` or `c2pa.hash.*`, and re-verify in Step 7 that no private thumbnail or path carried over from the parent):
  ```bash
  c2patool ./sanitized/hero-01-2400.jpg \
    --settings ./settings.toml \
    -m ./manifests/composite-ai-chained.json \
    -p ./masters/hero-01-master.jpg \
    -o ./signed/hero-01-2400.jpg
  ```
  *(Optional for press kits / heavy assets: add `-r "https://cdn.kestrelmobility.example/manifests/hero-01-2400.c2pa"` to publish a remote manifest alongside the asset, reducing embedded file bloat and allowing manifest lookup if a journalist’s CMS strips headers—though embedded manifests remain best for standalone press downloads.)*

#### Step 6: Make the CDN and CMS hands-off for signed assets
- **Disable** automatic metadata stripping, lossy recompression, and on-the-fly format conversion (`Accept`-header WebP/AVIF auto-swap) on the paths serving these 40 assets and press kit ZIPs.
- Serve the exact pre-signed renditions via `srcset` / `<picture>` instead—**or** switch to a C2PA-aware CDN/image optimizer that appends and re-signs a derivative manifest whenever it transforms an image.
- Keep press download kits intact (avoid CMS ingestion plugins that silently re-encode uploads via GD/ImageMagick).

#### Step 7: Automated release gate (run on every signed file before CDN upload)
Fail the release build if any of these checks fail on any of the 40 × *N* renditions:

```bash
# 1. Confirm ZERO sensitive surface tags remain (output should be empty)
exiftool -r -a -G1 -s \
  -GPS:all -MakerNotes:all -EXIF:BodySerialNumber -EXIF:LensSerialNumber \
  -EXIF:CameraOwnerName -EXIF:HostComputer -EXIF:Artist \
  -XMP-xmpMM:History -XMP-photoshop:DocumentAncestors -XMP-crs:RawFileName \
  ./signed/

# 2. Confirm ICC profile & full IPTC DigitalSourceType URI survived
exiftool -r -s -ICC_Profile:ProfileDescription -XMP-iptcExt:DigitalSourceType ./signed/

# 3. Validate every C2PA manifest (no hash mismatch, valid signature/timestamp)
#    and grep exported JSON for local paths, usernames, or unexpected thumbnails
for f in ./signed/*; do
  c2patool "$f" --detailed > "./qa/$(basename "$f").verify.json" || exit 1
done
grep -rnEi "assertion\.dataHash\.mismatch|/Users/|C:\\\\\\\\|stds\.exif|HostComputer" ./qa/
```

Add one manual spot-check per asset class (`trainedAlgorithmicMedia`, `compositeWithTrainedAlgorithmicMedia`, `algorithmicallyEnhanced`) by inspecting the extracted `c2pa.thumbnail` images (via `c2patool <file> --output ./qa_extract`) and opening the file in a public Content Credentials verifier to confirm the certificate identity, timestamp, and AI label display cleanly with no broken-hash warning.

*(Note: Because I didn’t have file-inspection access to the current workspace folder, this workflow assumes standard JPEG/PNG/WebP/AVIF launch deliverables—verify `c2patool` format support if you also export TIFF/PSD/HEIC press masters.)*
