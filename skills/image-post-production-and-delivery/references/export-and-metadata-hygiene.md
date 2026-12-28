# Export specifications and metadata hygiene

## Master archival versus channel derivatives

Always treat the full-frame lossless 16-bit master as the single source of truth and derive every channel file one-way from it:

- **Archive master:** 16-bit lossless TIFF (or lossless 16-bit PNG/PSD when layers/alpha are needed), committed working space (default `Adobe RGB (1998)` for print+web; `Display P3` for digital-only) with embedded ICC profile, full uncropped working resolution.
- **Web hero and editorial slots:** 8-bit sRGB with embedded ICC v2 profile (converted via Relative Colorimetric + BPC with dithering), cropped and resized cleanly to target pixel dimensions, delivered in modern lossy formats (AVIF or WebP primary) plus a JPEG fallback calibrated to stay within the slot's file-size budget without visible blocking or banding.
- **UI product cutouts:** true 32-bit lossless RGBA PNG (color type 6) or lossless WebP-alpha, straight alpha with `alpha = 0` RGB edge-bleed dilation, sRGB with embedded ICC profile, verified across dark, bright, and solo alpha views.
- **Print handoff:** verify required pixel dimensions (`physical inches × target DPI`, typically `300 DPI` for close-viewed offset print as a starting point) against the master before promising print readiness. If the master has fewer pixels than required—or a different aspect ratio—flag the exact fidelity upscale and aspect-ratio crop/recomposition step explicitly instead of silently stretching. Hold CMYK conversion until the printer sends its exact press/stock ICC profile.

## Selective EXIF cleanup versus C2PA and ICC preservation

Blanket "strip all metadata" flags in CLI optimizers (like generic strip-all switches) and default Save-for-Web dialogs cause two silent production failures:

1. **Color shifts:** deleting the embedded ICC profile turns tagged sRGB or Adobe RGB exports into untagged RGB files that shift unpredictably across browsers and OS color engines.
2. **Broken provenance compliance:** deleting XMP/JUMBF blocks erases **C2PA provenance manifests** and **IPTC `digitalSourceType`** AI provenance assertions required by press partners, platforms, or regional transparency rules (such as EU AI transparency obligations).

### Safe metadata and post-export C2PA workflow

1. **Transform pixels FIRST (crop, resize, convert to sRGB, compress).** Because a C2PA manifest cryptographically hashes the image's pixel payload, any pixel change after signing invalidates the signature.
2. **Strip sensitive metadata selectively using an allow-list copy-back or targeted group deletion.** Remove GPS coordinates, camera/device serial numbers, local file paths, creator workstation/software PII, embedded EXIF thumbnails, and PNG generation-prompt text chunks (`tEXt`/`iTXt`/`zTXt`) while explicitly preserving `ICC_Profile` and `IPTC` / `XMP-iptcExt:DigitalSourceType` provenance fields. In `exiftool`, avoid naive `-all= --ICC_Profile:all` alone (which still wipes IPTC/XMP provenance); instead use an explicit allow-list copy-back (`exiftool -all= -tagsFromFile @ -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType ...`) or targeted group deletion (`-GPS:all= -EXIF:all= -MakerNotes:all= -ThumbnailImage= -PNG:TextualData=` plus specific workstation XMP tags).
3. **Sanitize C2PA ingredients and sign/update C2PA LAST.** Before signing the final derivative (e.g., via `c2patool` or an equivalent C2PA signer), decide between clean re-signing on the scrubbed export versus parent-ingredient chaining with explicit `c2pa.redacted` assertions so workstation filenames (`dc:title`) and raw EXIF (`stds.exif`) never leak PII inside upstream manifest ingredients. Attach the updated C2PA manifest (with trusted signing certificate/TSA configuration where required) and IPTC `digitalSourceType` assertion to the final delivery file.
4. **Verify the actual exported (and CDN-served) files before handoff.** Run both a metadata inspection (`exiftool`) and C2PA validation (`c2patool`) on the final output—and spot-check the live CDN URL if the CDN performs edge image optimization, since many CDNs strip JUMBF/ICC headers unless configured to pass them through. Confirm:
   - GPS, serials, thumbnails, prompt chunks, and local workstation paths are absent.
   - The expected ICC color profile (e.g., sRGB) is embedded.
   - IPTC `digitalSourceType` / provenance fields (when required) are intact.
   - The C2PA manifest parses and validates cleanly with an unbroken signature hash.

## Pre-handoff checklist

Before delivering a finished batch, verify every target against four concrete checks:

- **Visual check at 100%:** no compression banding, edge ringing, or upscaling artifacts introduced at final export size.
- **Alpha check (for cutouts):** true 32-bit transparency confirmed on dark, bright, and solo alpha views.
- **Dimensions, aspect, and payload:** exact pixel dimensions, unstretched aspect ratio, and file size within budget.
- **Profile, metadata, and CDN check:** embedded ICC profile intact, sensitive EXIF/GPS/workstation/prompt PII removed, and C2PA/IPTC provenance validated post-export (and post-CDN if edge transforms run).
