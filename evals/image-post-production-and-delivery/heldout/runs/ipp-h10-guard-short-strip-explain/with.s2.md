No. `mogrify -strip` wipes embedded ICC profiles (causing color shifts), IPTC `digitalSourceType`, and C2PA provenance manifests used in EU AI transparency workflows.

Instead:
1. **Transform pixels first** (crop, resize, sRGB, compress); edits invalidate C2PA hashes.
2. **Strip selectively** with `exiftool -all= -tagsFromFile @ -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType FILE` (removes GPS, serials, thumbnails, workstation PII, and PNG prompt chunks).
3. **Sign C2PA last** (`c2patool`), redacting EXIF and filenames from upstream ingredients.
4. **Verify** exported and CDN-served files with `exiftool` and `c2patool` so edge transforms preserve ICC and JUMBF.
