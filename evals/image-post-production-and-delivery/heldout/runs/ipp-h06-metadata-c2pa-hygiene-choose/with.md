**Verdict:** Do not run a standard "strip all metadata" optimizer on Kestrel Mobility's 40 launch images. It will silently break both color accuracy and EU/press provenance traceability—and conversely, preserving upstream manifests blindly still leaks workstation PII. Instead, lock untouched 16-bit masters, run **all pixel transforms first**, perform **allow-list metadata scrubbing** to retain only `ICC_Profile` and approved provenance fields, **sanitize/sign C2PA manifests last**, and verify the **actual bytes served from the public CDN**.

*Assumptions:* Derivatives originate one-way from full-frame lossless 16-bit masters (`Adobe RGB (1998)` TIFF if offset press/print is in scope; `Display P3` if digital-only); web hero assets export as 8-bit sRGB (ICC v2) in AVIF/WebP with JPEG fallback; exact EU AI disclosure wording, classification terms, and signing-certificate policy should be confirmed with legal/compliance counsel (this workflow covers operational metadata and cryptographic provenance survival, not statutory advice).

---

## 1. What breaks under a standard "strip all metadata" optimizer

Blanket switches (ImageMagick `-strip`, `jpegtran -copy none`, `oxipng --strip all`, `cwebp -metadata none`, `exiftool -all=`, or GUI "Save for Web: Metadata None") cause four production failures—and leave a fifth hidden risk if teams try quick half-measures:

1. **Unpredictable color shifts (ICC profile erased):** Deleting the embedded `ICC_Profile` converts tagged sRGB or wide-gamut Adobe RGB/Display P3 exports into untagged RGB. Browsers, OS color engines, and press consumers then assume arbitrary defaults, shifting brand colors, contrast, and saturation across EU and North American screens.
2. **C2PA Content Credentials destroyed:** Blanket stripping deletes the JUMBF/manifest containers (`APP11` in JPEG, `caBX` in PNG, `C2PA` RIFF chunk in WebP, `jumb`/`uuid` boxes in AVIF). Signer identity, edit history, and AI assertions vanish completely.
3. **Cryptographic hash invalidation (even without deletion):** C2PA hard-binds to the file's pixel payload. Any crop, resize, color conversion, compression pass, or segment rewrite performed *after* signing breaks the signature hash—leaving a corrupted, unverified manifest that fails validation.
4. **IPTC/XMP AI provenance wiped:** Blanket stripping drops legacy IPTC-IIM (`APP13`) and XMP packets (`APP1` in JPEG, `iTXt` in PNG, `XMP ` in WebP, `uuid` in AVIF), erasing `XMP-iptcExt:DigitalSourceType` and corporate rights/credit tags required by press partners and EU-bound traceability workflows.
5. **The reverse trap (naive "keep metadata" leaks PII):** Simply skipping EXIF stripping—or using `exiftool -all= --ICC_Profile:all` alone—fails both ways:
   - `exiftool -all= --ICC_Profile:all` **still wipes IPTC and XMP provenance**.
   - Deleting only `-EXIF:all=` misses `XMP-xmpMM:History` (local save paths, `DocumentID`/`DerivedFrom`), `XMP-xmp:CreatorTool`, `XMP-aux`/`XMP-exifEX` lens/body serials, `MakerNotes`, embedded uncropped EXIF thumbnails (`IFD1`), PNG generation-prompt chunks (`tEXt`/`iTXt`/`zTXt`), and **upstream C2PA ingredient fields** (`dc:title` workstation filenames, raw `stds.exif`, embedded ingredient thumbnails).

### Where critical metadata lives (and what breaks it)

| Container | ICC Profile | IPTC / XMP Provenance | C2PA Content Credentials | Common Optimizer Trap |
| --- | --- | --- | --- | --- |
| **JPEG** | `APP2` (`ICC_PROFILE`) | `APP13` (IPTC-IIM) / `APP1` (XMP) | `APP11` (JUMBF) | `jpegtran -copy none`, ImageMagick `-strip`, lossy CDN re-encode |
| **PNG** | `iCCP` | `iTXt` (`XML:com.adobe.xmp`) | `caBX` | `oxipng --strip all`, keeping `tEXt`/`iTXt`/`zTXt` prompt chunks blindly |
| **WebP** | `ICCP` chunk | `XMP ` chunk | `C2PA` RIFF chunk | `cwebp -metadata none` (must retain needed chunks, or re-sign after encoding) |
| **AVIF** | `colr` (`prof`/`rICC`) | `uuid` / `meta` XMP box | `jumb` / `uuid` box | Re-encoding via encoders/CDNs that drop non-pixel boxes; verify exact `exiftool`/`c2patool` version support before batching |

---

## 2. Exact metadata-hygiene and export workflow (40-image batch)

Run this as a deterministic, scripted one-way pipeline—never mutating masters in place, and smoke-testing **1 file per target format** with your pinned `exiftool` and `c2patool` versions before batching all 40 assets (metadata write support varies by tool version, especially for AVIF/ISOBMFF).

### Stage 0 — Lock one-way masters
- Keep all 40 approved full-frame **16-bit lossless masters** archived untouched (TIFF, or PNG/PSD if layered/alpha; embedded `Adobe RGB (1998)` ICC for print+web, `Display P3` for digital-only).
- Never reuse lossy JPEGs as masters, and never run cleanup or signing scripts directly on the archive directory.
- Write every derivative into separate staging directories (`work/transformed/` → `work/scrubbed/` → `out/signed/`).

### Stage 1 — Finalize all pixel transforms FIRST
Complete **every** pixel-level operation before scrubbing or signing so the final payload hash will never change afterward:
- **Bake orientation:** Rotate pixels upright so `Orientation = 1` before EXIF is stripped (otherwise non-upright source files flip sideways once EXIF is gone).
- **Web hero derivatives:** Crop and resize from the 16-bit master to each exact target width/aspect ratio. Convert to **8-bit sRGB** with embedded **ICC v2** profile using **Relative Colorimetric + Black Point Compensation (BPC)** with dithering to 8-bit. Export modern lossy formats (AVIF/WebP primary) plus JPEG fallback calibrated to your slot budget without visible blocking or banding. *(For any transparent UI cutouts, export true 32-bit lossless RGBA PNG color type 6 or lossless WebP-alpha with clean straight alpha and `alpha = 0` RGB bleed.)*
- **Press/print derivatives:** Verify `physical inches × target DPI` (typically `300 DPI` for close-viewed offset print) against the 16-bit master pixel dimensions before promising print readiness; flag any shortfall or aspect mismatch explicitly for fidelity upscaling or recomposition rather than stretching. Deliver print masters in wide-gamut RGB and **hold CMYK conversion** until the printer supplies its exact press/stock ICC profile.
- **No blanket strip switches:** Disable `-strip`, `-copy none`, `--strip all`, `-metadata none`, and "Save for Web: Metadata None" across all encoders.
- **Per-variant rule:** Every distinct width and format (`hero-01-1920.avif`, `hero-01-1920.webp`, `hero-01-1920.jpg`, `hero-01-960.avif`, press export) is a separate binary payload and must go through Stages 2–4 individually.

### Stage 2 — Selectively scrub PII via allow-list copy-back
Prefer an **allow-list copy-back** (fails closed against unknown vendor/workstation tags) over a block-list:

```bash
# Example per Stage 1 derivative (outputs a scrubbed file without touching the input).
# Narrow IPTC tags to corporate/provenance fields only — do NOT blindly copy IPTC:all
# if legacy By-line, OriginatingProgram, ProgramVersion, or City fields contain PII.
exiftool -all= \
  -tagsFromFile @ \
  -ICC_Profile \
  -IPTC:Credit -IPTC:CopyrightNotice -IPTC:Source \
  -XMP-iptcExt:DigitalSourceType \
  -XMP-dc:Rights -XMP-photoshop:Credit \
  -o work/scrubbed/hero-01-1920.jpg \
  work/transformed/hero-01-1920.jpg
```

Key hygiene rules in Stage 2:
- **Do not use `-all= --ICC_Profile:all` alone**—it strips `IPTC` and `XMP-iptcExt:DigitalSourceType`.
- **Do not blindly copy `IPTC:all` if agency/workstation fields contain PII**—explicitly allow-list only approved corporate fields (credit, copyright, source, and `DigitalSourceType`). If you confirm `IPTC:all` contains no PII, audit it first before adding it back.
- **PNG prompt-chunk cleanup:** Allow-list copy-back strips `tEXt`, `iTXt`, and `zTXt` generation-prompt chunks (prompts, seeds, model names, local paths) while restoring `ICC_Profile` (`iCCP`) and clean XMP provenance.
- **Targeted-deletion alternative (only if container/write quirks block `-all=`):** Use targeted removal (`-GPS:all= -EXIF:all= -MakerNotes:all= -ThumbnailImage= -PNG:TextualData= -XMP-xmpMM:all= -XMP-xmp:CreatorTool= -XMP-aux:all= -XMP-crs:all= -XMP-exif:all= -XMP-exifEX:all= -XMP-tiff:all=`) *plus* an exhaustive tag dump audit to catch unexpected vendor tags.
- **No stale upstream manifests:** If you choose clean re-signing in Stage 3, verify no leftover unredacted C2PA/JUMBF block remains after Stage 2 before signing.

### Stage 3 — Sanitize C2PA ingredients and sign LAST
Attach final Content Credentials **after** pixel export and PII scrubbing so the cryptographic hash covers the exact published bytes:

1. **Choose your ingredient hygiene strategy (confirm with compliance/legal):**
   - **Clean re-sign (lowest PII leak risk):** Sign a fresh manifest directly onto the scrubbed Stage 2 file declaring the AI-assisted `c2pa.actions` and `digitalSourceType` assertion—with no raw upstream ingredients embedded, so workstation filenames (`dc:title`), `stds.exif`, and local paths cannot leak.
   - **Parent-ingredient chaining with `c2pa.redacted`:** Use only if compliance requires keeping upstream chain-of-custody records. Redact PII-bearing fields (`dc:title` workstation filenames, `stds.exif`, embedded thumbnails, local paths) via explicit `c2pa.redacted` assertions before signing.
2. **Align `DigitalSourceType` with compliance:** Populate the exact IPTC vocabulary term matching the asset's production history (commonly `compositeWithTrainedAlgorithmicMedia` for AI-assisted composites vs. `trainedAlgorithmicMedia` for fully generated assets; confirm Kestrel's policy with legal/compliance).
3. **Sign with Kestrel's trusted credentials:** Run `c2patool` (or an equivalent enterprise C2PA signer) using the approved signing certificate chain and RFC 3161 Timestamp Authority (TSA) where required:

```bash
# Example signing pattern (verify flags/config syntax for your pinned c2patool version)
c2patool work/scrubbed/hero-01-1920.jpg \
  -m manifests/hero-01.json \
  -o out/signed/hero-01-1920.jpg
```

4. **Freeze the signed file:** Do **not** run any metadata editor, image optimizer, or re-compressor on `out/signed/*` after this step.

### Stage 4 — Verify locally AND on the live public CDN

Run automated checks against all 40 assets across every exported format and dimension:

```bash
# 1) Full tag dump with group names and duplicate tags (confirm PII absent, ICC & IPTC/XMP present)
exiftool -a -G1 -s out/signed/hero-01-1920.jpg

# 2) Validate C2PA manifest structure, signature hash, and ingredient assertions
c2patool out/signed/hero-01-1920.jpg --detailed
```

**Public CDN pass-through check (mandatory):** Many CDNs run edge image optimization (auto-WebP/AVIF transcoding, resizing, compression, or header stripping) that silently wipes `APP11`/`caBX`/`C2PA`/`jumb`, XMP, or ICC profiles—and breaks C2PA hashes even if headers survive.
- Configure the CDN to **serve pre-signed static variants untouched (pass-through / disable edge metadata stripping and re-encoding)**, *or* sign dynamically inside an edge pipeline you validate end-to-end.
- Before launch, `curl` the actual live public CDN URLs for every negotiated format (`Accept: image/avif`, `image/webp`, `image/jpeg`) plus direct press download links, and re-run both `exiftool -a -G1 -s` and `c2patool --detailed` on the downloaded responses.

---

## 3. Pre-handoff release gate (all 40 assets × all variants)

| Gate | Pass Criteria |
| --- | --- |
| **Visual QC (100% zoom)** | No compression banding, blocking, edge ringing, or scaling artifacts at final export dimensions (plus dark/bright/solo-alpha check for any 32-bit RGBA cutouts). |
| **Dimensions & Aspect** | Exact pixel targets, unstretched aspect ratios, upright baked orientation (`Orientation = 1`), press dimensions verified against DPI or shortfall flagged. |
| **Privacy / PII Hygiene** | Zero `GPS`, `EXIF` camera/serials, `MakerNotes`, `ThumbnailImage`, `PNG` prompt chunks (`tEXt`/`iTXt`/`zTXt`), `xmpMM:History`, `CreatorTool`, local file paths, or unredacted C2PA ingredient PII. |
| **Color Profile** | Expected embedded ICC profile present (8-bit sRGB ICC v2 for web; wide-gamut RGB held for press pending printer ICC). |
| **Provenance & CDN Survival** | `XMP-iptcExt:DigitalSourceType` + approved corporate rights/credit intact; `c2patool` validates cleanly with unbroken hash and clean ingredient assertions—**both locally and when fetched back from the live public CDN**. |
