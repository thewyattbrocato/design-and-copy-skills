**Short verdict:** Do not run a standard "strip all metadata" optimizer (or naive `-all= --ICC_Profile:all`) on these 40 assets, and do not sign C2PA manifests before final export. Instead, execute a strict four-stage sequence one-way from each lossless 16-bit master: **transform pixels first → scrub PII with an allow-list `exiftool` pass → sanitize ingredients and sign C2PA last → verify both the exported file and the live CDN URL.**

*(Assumptions: full-frame lossless 16-bit `Adobe RGB (1998)` masters for shared web + press output, with 8-bit `sRGB` web/CDN derivatives. Legal sufficiency of specific EU AI transparency disclosures or `DigitalSourceType` values stays with compliance/legal counsel; this covers operational metadata hygiene and provenance survival.)*

---

### 1. What breaks with a standard "strip all metadata" optimizer

| Failure mode | What gets erased or corrupted | Production / launch impact |
| --- | --- | --- |
| **Broken C2PA provenance** | Blanket strip flags (e.g., generic `--strip-all`, `magick -strip`, Save-for-Web dialogs, or `cwebp` defaults) drop **JUMBF** containers (JPEG `APP11`, PNG `caBX`, WebP/AVIF JUMBF boxes). | Eliminates Content Credentials completely, breaking traceability for EU-bound press and web assets. |
| **Broken IPTC AI assertions** | Stripping **XMP/IPTC blocks** (JPEG `APP1`/`APP13`, PNG `iTXt` XMP) deletes `XMP-iptcExt:DigitalSourceType` and approved press provenance fields. | Press partners and platforms lose machine-readable AI-assisted origin signals. Note: `exiftool -all= --ICC_Profile:all` protects color but **still wipes IPTC, XMP, and JUMBF/C2PA**. |
| **Silent hash invalidation (even without stripping)** | Any crop, resize, color conversion, compression, or CDN re-encode performed *after* signing alters pixel bytes or container structure. | The manifest may still look present, but its cryptographic hash fails validation and renders as broken/tampered. |
| **Unpredictable color shifts** | Dropping the embedded **ICC profile** converts tagged `sRGB`, `Display P3`, or `Adobe RGB` files into untagged RGB. | Browsers and OS color engines guess the color space, causing washed-out, oversaturated, or hue-shifted hero images. |
| **Incomplete PII cleanup (the opposite failure)** | Leaving raw metadata or embedding unredacted upstream C2PA manifests keeps `GPS`, device serials, `MakerNotes`, embedded EXIF thumbnails (which can expose uncropped pre-edit frames), PNG prompt chunks (`tEXt`/`iTXt`/`zTXt`), workstation paths, `dc:title`, and `stds.exif`. | Fails Security/Privacy's CDN hygiene requirement even when visual pixels look clean. |
| **CDN edge-transform stripping** | CDNs configured with auto-format (`AVIF`/`WebP`), auto-resize, or lossless edge optimization strip JUMBF/XMP/ICC headers or re-encode bytes in flight. | Clean local files pass preflight yet ship broken or unverified credentials to end users and press. |

---

### 2. Exact metadata-hygiene and export workflow (40-image batch)

Run every step **one-way from the uncropped, lossless 16-bit master** (never from a prior lossy JPEG). Keep a dedicated copy of each derivative in a staging folder; never overwrite masters.

#### Stage 1 — Transform pixels first (before any metadata/signing step)
1. Finish all crops, aspect ratios, and resizing to final delivery pixel dimensions (e.g., separate hero breakpoints and press asset sizes; verify press pixel targets `inches × target DPI` against master resolution rather than silently stretching, and hold CMYK conversion until a printer supplies its exact press/stock ICC profile).
2. Bake image orientation into the pixels (so removing the EXIF `Orientation` tag cannot rotate assets later).
3. Convert web/CDN derivatives from the 16-bit master to **8-bit `sRGB`** with an embedded **ICC v2 profile** using **Relative Colorimetric + Black Point Compensation**, dithered down to 8-bit.
4. Encode final derivatives in their delivery format (e.g., AVIF/WebP primary + JPEG fallback for web; approved hi-res RGB format for press kits). If any asset is a transparent UI cutout, keep true **32-bit RGBA** (PNG color type 6 or lossless WebP-alpha) with straight alpha and `alpha = 0` RGB edge-bleed—never PNG-8 quantization.
5. **Do not** run a downstream image optimizer after this stage.

#### Stage 2 — Selective PII scrubbing (allow-list over deny-list)
Prefer an **allow-list copy-back** with `exiftool` rather than a deny-list so unexpected vendor, XMP, or custom prompt tags cannot slip through to the CDN.

First, run a one-file dry run per format (`JPEG`, `PNG`, `WebP`, `AVIF`) to verify your installed `exiftool` version preserves ICC and XMP cleanly in that container (AVIF write support varies by version).

**Allow-list scrub (recommended for Security sign-off):**
```bash
# Example on a staged derivative directory (test on 1 copy per format first).
# -all= clears EXIF, GPS, MakerNotes, ThumbnailImage, JUMBF, PNG tEXt/iTXt/zTXt,
# and workstation XMP; -tagsFromFile @ restores ONLY explicitly listed safe tags.
exiftool -r -overwrite_original \
  -all= \
  -tagsFromFile @ \
  -ICC_Profile \
  -XMP-iptcExt:DigitalSourceType \
  -XMP-dc:Rights \
  -IPTC:CopyrightNotice \
  -IPTC:Credit \
  ./staged-exports/
```

*Why not blindly copy `-IPTC:all`?* Legacy IPTC IIM blocks can carry creator contact info, city/location, or workstation strings pasted into `Caption-Abstract` / `SpecialInstructions`. Inspect existing IPTC values on your 40 masters first; restore `-IPTC:all` **only** if you have verified zero PII lives inside those fields (otherwise restore only approved non-PII provenance fields as above).

*(Alternative targeted deny-list, only if you have a vetted manifest of internal tags you must keep: `exiftool -GPS:all= -EXIF:all= -MakerNotes:all= -ThumbnailImage= -PNG:TextualData= -XMP-xmp:CreatorTool= -XMP-xmpMM:all= -XMP-dc:Title= ...` — still verify no custom paths remain.)*

Note: `-all=` intentionally removes any stale upstream JUMBF/C2PA block here because pixel transforms in Stage 1 already invalidated its hash, and Stage 3 replaces it cleanly.

#### Stage 3 — Sanitize C2PA ingredients and sign **last**
Never run `exiftool` *after* C2PA signing, or you will break the signature.

1. **Choose the ingredient strategy with compliance:**
   - **Clean re-sign on the scrubbed export (simplest for PII safety):** create the final C2PA manifest directly on the scrubbed Stage 2 file, embedding the approved `c2pa.actions` / IPTC `digitalSourceType` assertion (e.g., `trainedAlgorithmicMedia` or `compositeWithTrainedAlgorithmicMedia`, confirmed by compliance/legal) and no unredacted upstream file ingredient.
   - **Parent-ingredient chaining (only if compliance requires linking back to the master):** redact sensitive upstream fields using C2PA **`c2pa.redacted`** assertions so workstation filenames (`dc:title`), local file paths, and raw camera metadata (`stds.exif`) are never exposed inside the public CDN file's embedded ingredient manifest.
2. **Sign using a production C2PA certificate + RFC 3161 TSA timestamp** (configured inside `manifest.json` so credentials stay verifiable after leaf-cert expiry):
   ```bash
   # Per derivative file (or loop over all 40 files in ./staged-exports/ into ./final-signed/)
   c2patool ./staged-exports/hero-01.jpg -m ./manifest-hero-01.json -o ./final-signed/hero-01.jpg
   ```
   *(Verify your `c2patool` version supports every target container—especially AVIF/WebP—before batching all 40 assets.)*

#### Stage 4 — Verify both local outputs and the live CDN before launch
Run a batch verification pass on `./final-signed/` and then **repeat on live CDN URLs** after upload.

```bash
# 1. Inspect every surviving metadata group (duplicates, unknown tags, group names)
exiftool -r -a -u -G1 -s ./final-signed/

# 2. Validate C2PA manifest parsing, hash integrity, and assertion contents
c2patool ./final-signed/hero-01.jpg
```

**CDN configuration rule:** Disable automatic edge transcoding, resizing, and metadata-stripping on the bucket/CDN path serving these 40 assets (or configure explicit ICC + XMP + JUMBF pass-through if your CDN supports it and verify the transformed output). Because edge transforms invalidate C2PA hashes, pre-generate and sign **every** responsive breakpoint and format (`AVIF`/`WebP`/`JPEG`) during Stage 1–3 as static files.

---

### 3. Pre-handoff gate (run on all 40 assets + spot-check live CDN URLs)

1. **PII absent:** zero `GPS`, `EXIF` camera/serials, `MakerNotes`, `ThumbnailImage`, `PNG:TextualData` prompt chunks, local paths, workstation usernames, `CreatorTool`, or leaked `dc:title` / `stds.exif` inside C2PA ingredients.
2. **Color intact:** `ICC_Profile` present and matches target (`sRGB` v2 for web/CDN), checked visually at 100% zoom for banding or shifts.
3. **Provenance intact:** `XMP-iptcExt:DigitalSourceType` survives with the compliance-approved value, and `c2patool` validates with no hash/mismatch errors (and check certificate/TSA chain).
4. **Dimensions & live CDN parity:** exact pixel sizes, unstretched aspect ratios, and `curl -sI` / downloaded live CDN asset bytes pass the exact same `exiftool` and `c2patool` checks as the local `./final-signed/` file. *(For any transparent cutout in the batch, also confirm true 32-bit alpha on dark, bright, and solo-alpha views.)*

If you share your exact output formats (JPEG/WebP/AVIF/PNG/TIFF), CDN provider, and whether compliance needs parent-ingredient chaining or clean re-signing, I can tailor the batch script and manifest template directly.
