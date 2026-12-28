Running a blanket **"strip all metadata"** optimizer breaks both color accuracy and AI provenance compliance—and even if you leave C2PA bytes intact, editing metadata or re-encoding pixels *after* signing invalidates the cryptographic signature. Use a strict **transform pixels → allow-list metadata → sanitize/sign C2PA last → verify both exported and live CDN files** pipeline across all 40 assets.

> *Assumptions:* Starting from approved full-frame 16-bit lossless masters (default `Adobe RGB (1998)` for shared press + web, or `Display P3` for digital-only) and exporting 8-bit sRGB derivatives for public web/press distribution. Legal interpretation of statutory EU AI transparency or press-agency rules should be confirmed with legal/compliance counsel; this workflow covers operational metadata hygiene and provenance survival.

---

## 1. What breaks with a standard "strip all metadata" optimizer

Blanket strippers (e.g., ImageMagick `-strip`, `jpegtran -copy none`, `oxipng --strip all`, `exiftool -all=`, or default Save-for-Web presets) cause five concrete failures:

1. **C2PA Content Credentials are deleted.** Blanket strip flags drop JUMBF containers (`APP11` in JPEG, `caBX` in PNG, JUMBF/BMFF boxes in WebP/AVIF), erasing the manifest, signature, certificate chain, and AI action assertions.
2. **IPTC AI provenance assertions are deleted.** Dropping XMP and IPTC IIM blocks removes `XMP-iptcExt:DigitalSourceType` (e.g., `compositeWithTrainedAlgorithmicMedia` or `trainedAlgorithmicMedia`) plus press credit/rights tags.
3. **Color shifts from deleted ICC profiles.** Stripping `ICC_Profile` (`APP2` / `iCCP` / `colr`) turns tagged sRGB or wide-gamut exports into untagged RGB files that render inconsistently across browsers, OS color engines, and press tools.
4. **Silent C2PA hash breakage (if edited after signing).** Because C2PA hard bindings cryptographically hash the finalized pixel payload and asset byte layout, *any* resize, crop, color conversion, compression pass, or EXIF deletion performed **after** signing produces an invalid credential (`hash mismatch`)—even if the JUMBF manifest itself survives.
5. **Two adjacent traps a simple strip misses:**
   - **PII hidden inside upstream C2PA ingredients:** AI/editing tools often embed local filenames (`dc:title`), raw EXIF/GPS (`stds.exif`), or thumbnails *inside* the JUMBF ingredient tree. Stripping top-level EXIF alone leaves that PII readable in every validator.
   - **Non-EXIF leaks & CDN edge stripping:** Naive "EXIF-only" strips miss PNG generation-prompt chunks (`tEXt`/`iTXt`/`zTXt`), embedded thumbnails/previews, and `XMP-xmpMM:History` paths. Meanwhile, CDNs with edge image optimization (auto-format, resize, compression) routinely strip JUMBF/ICC/XMP headers or re-encode pixels unless configured to pass signed bytes through.

---

## 2. Exact metadata-hygiene and export workflow (40-image batch)

Run a **1–2 file end-to-end canary** (including live CDN fetch) before processing all 40 images. Track per-asset parameters in a small manifest/CSV (`asset_id`, `master_path`, `digital_source_type`, `export_targets`, `c2pa_mode`) and keep masters untouched in a private archive—derive every export one-way into a fresh staging directory.

### Stage 1 — Finalize pixels and encoding *first* (do not sign yet)
1. Derive crops and exact delivery dimensions directly from the lossless 16-bit master (verify aspect ratios; never stretch).
2. **Bake orientation into pixels** so removing EXIF `Orientation` later never rotates images sideways.
3. Convert web/press RGB derivatives to **8-bit sRGB** with an embedded **ICC v2** profile (`Relative Colorimetric` + Black Point Compensation, dithered down to 8-bit). Encode final delivery formats and compression quality now (e.g., AVIF/WebP primary + JPEG fallback for web hero slots; true 32-bit lossless RGBA PNG or WebP-alpha—never PNG-8—if any asset is a cutout).
4. **Stop pixel optimization here.** Do not run `jpegoptim`, `oxipng`, `cwebp`, `avifenc`, or ImageMagick again after Stage 3.

### Stage 2 — Selective metadata hygiene (allow-list copy-back)
Avoid naive `exiftool -all= --ICC_Profile:all`—it still deletes IPTC and XMP provenance tags. Instead, clear all metadata and copy back **only** vetted, non-PII tags into a separate clean directory (writing into a new folder preserves masters and prevents partial overwrites):

```bash
exiftool -all= -tagsFromFile @ \
  -ICC_Profile \
  -IPTC:Credit -IPTC:CopyrightNotice -IPTC:Source \
  -XMP-iptcExt:DigitalSourceType \
  -o clean-export/ \
  staging-encoded/
```

- **Why `-IPTC:Credit ...` instead of `-IPTC:all`:** Check your assets before using `-IPTC:all`—fields like `By-line`, `Contact`, or `Caption-Abstract` sometimes carry personal workstation names, emails, or internal job paths. Only add back fields cleared by security/privacy.
- **Set accurate per-asset `DigitalSourceType`:** Match what actually happened to each of the 40 images (e.g., `compositeWithTrainedAlgorithmicMedia` for photo + AI-assisted edits vs `trainedAlgorithmicMedia` for purely generated assets), using the exact IPTC NewsCodes URI expected by compliance. Ensure this value matches the C2PA action assertion added in Stage 3.
- **What this removes automatically:** GPS coordinates, camera/lens/body serial numbers, `MakerNotes`, embedded `ThumbnailImage`/`PreviewImage`, `XMP-xmp:CreatorTool`, `XMP-xmpMM:History` (local paths and edit logs), `XMP-dc:Title` (raw local filenames), `XMP-crs:*`, and PNG `tEXt`/`iTXt`/`zTXt` generation-prompt/workflow chunks.
- **Intentional C2PA wipe in Stage 2:** `-all=` intentionally clears any stale upstream C2PA bytes from the public derivative because Stage 3 attaches the valid, scrubbed manifest. (Keep original upstream-signed masters strictly in your private vault if you use ingredient chaining below.)
- **If using targeted group deletion instead** (e.g., when you must retain other benign fields): delete `-GPS:all= -EXIF:all= -MakerNotes:all= -ThumbnailImage= -PreviewImage= -PNG:TextualData=` plus workstation XMP fields (`XMP-xmp:CreatorTool`, `XMP-xmpMM:History`, `XMP-dc:Title`, `XMP-crs:all`, PII `XMP-photoshop:*`). Watch out for **PNG**: `-PNG:TextualData=` can also remove `iTXt` XML XMP chunks, so allow-list copy-back (above) is safer across mixed JPEG/PNG/WebP/AVIF exports.

### Stage 3 — Sanitize C2PA ingredients and sign *last*
Choose one of two signing modes with compliance/legal before batch signing:

- **Option A — Clean re-sign on the scrubbed derivative (simplest PII guarantee):** Sign the Stage 2 file directly with Kestrel Mobility's production credential, writing fresh `c2pa.actions` (including the matching `digitalSourceType`) and disclosure metadata with zero upstream ingredient payload. Use this when upstream AI/editing tools embedded unredactable workstation paths or camera EXIF and compliance accepts a publisher-anchored manifest.
- **Option B — Parent-ingredient chaining with `c2pa.redacted` assertions:** If compliance requires cryptographic lineage back to the private master/upstream manifest, reference the vaulted master as an ingredient and apply explicit `c2pa.redacted` assertions to strip `dc:title` local filenames, `stds.exif` (raw EXIF/GPS/serials), and any internal paths/thumbnails from the ingredient manifest before finalizing the derivative signature.

Operational requirements for **both** options:
- Sign with `c2patool` or an enterprise C2PA signer/KMS-HSM using a **trusted production X.509 signing certificate** (not a self-signed/dev cert, which validators flag as untrusted) and a **timestamping authority (TSA)** so credentials remain verifiable after cert expiry.
- Verify exact signing flags against your installed `c2patool` version (`c2patool --help`) and confirm container support for every format you ship (JPEG `APP11`, PNG `caBX`, WebP, AVIF) during the canary run.
- Place finished files in `signed-release/` and treat them as **immutable bytes** before CDN upload.

### Stage 4 — Public CDN upload & configuration
- Generate and sign all required responsive sizes/formats **before** upload (`srcset` widths, hero AVIF/WebP/JPEG, press files).
- Configure the public CDN to **serve original bytes untouched** (disable automatic edge compression, format conversion, resizing, and metadata stripping on these paths—or confirm in writing and via test fetch that the CDN natively preserves/re-signs C2PA, ICC, and IPTC).

---

## 3. Automated pre-handoff verification (all 40 assets, local + live CDN)

Run these checks on **every file in `signed-release/`** *and* on the **actual bytes fetched from the live public CDN URL** (testing each `Accept`-negotiated format variant, e.g., AVIF, WebP, JPEG). Fail the release if any single asset fails:

```bash
# 1. Inspect embedded metadata tags (groups + tag names + duplicates)
exiftool -G1 -a -s signed-release/<file>

# 2. Parse and validate the C2PA manifest (outputs JSON + validation status)
c2patool signed-release/<file>
```

| Check | Pass condition |
|---|---|
| **Sensitive metadata absent** | Zero matches in `exiftool` output for `GPS:*`, camera/body/lens serial numbers, `MakerNotes:*`, `ThumbnailImage`/`PreviewImage`, `CreatorTool`, `xmpMM:History`, local paths (`/Users/`, `/Volumes/`, `C:\`, `.tif`/`.psd` draft paths), creator emails, and PNG prompt/workflow `tEXt`/`iTXt`/`zTXt` chunks. |
| **Color & IPTC intact** | Expected `ICC_Profile` (sRGB ICC v2) present; allow-listed `IPTC` rights/credit tags intact; `XMP-iptcExt:DigitalSourceType` present and matches the asset's real creation method. |
| **C2PA cryptographic integrity** | `c2patool` parses the manifest cleanly with zero validation errors, valid hard-binding hash, trusted certificate chain, valid TSA timestamp, and `digitalSourceType` consistent with the XMP tag. |
| **C2PA manifest PII scan** | Recursive scan of the dumped `c2patool` JSON (active assertions **and** all nested `ingredients[]`) finds zero `dc:title` local filenames, `stds.exif` blocks, GPS coordinates, filesystem paths, personal emails, or raw prompt strings. |
| **Live CDN byte parity** | Same `exiftool` + `c2patool` checks pass on files downloaded from the public CDN URLs (confirming edge transforms did not strip JUMBF/ICC/IPTC or break the hash). |
| **Visual / dimensions / alpha** | 100% zoom check shows no banding, ringing, or color shift; exact pixel dimensions and unstretched aspect ratio; cutouts (if any) confirmed true 32-bit RGBA on dark, bright, and solo alpha views. |

*Note:* If the CDN runs in regions or uses third-party syndication/CMS ingestors downstream for European press kits, remind the press-distribution owner that downstream DAMs/CMS tools must also avoid re-encoding signed press files (or else provide a direct immutable download link to the verified `signed-release/` files).
