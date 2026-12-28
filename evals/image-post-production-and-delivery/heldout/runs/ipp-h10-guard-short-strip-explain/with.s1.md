**No.** `mogrify -strip` wipes embedded ICC profiles (color shifts), IPTC `digitalSourceType`, and C2PA/JUMBF manifests used in EU AI transparency workflows.

Instead:
1. **Transform pixels first** (crop, resize, convert to sRGB, compress)—later edits invalidate C2PA hashes.
2. **Scrub selectively** (GPS, serials, local paths, thumbnails, PNG prompt chunks) while preserving color and provenance:
   `exiftool -all= -tagsFromFile @ -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType file`
3. **Sign C2PA last** (`c2patool`), sanitizing upstream ingredient PII first.
4. **Verify final and CDN-served files** with `exiftool` and `c2patool` (CDNs often strip JUMBF/ICC).

Confirm statutory EU AI disclosure requirements with counsel.
