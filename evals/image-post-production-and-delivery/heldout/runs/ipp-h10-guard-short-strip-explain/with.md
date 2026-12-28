No. `mogrify -strip` wipes ICC profiles (color shifts), IPTC `digitalSourceType`, and C2PA provenance manifests.

Instead:
1. Finish resizing, sRGB conversion, and compression first (pixel edits break C2PA hashes).
2. Strip selectively with `exiftool` to drop GPS, EXIF, thumbnails, workstation paths, and PNG prompt chunks while keeping color and provenance:
   `exiftool -all= -tagsFromFile @ -ICC_Profile -IPTC:all -XMP-iptcExt:DigitalSourceType FILE`
3. Sanitize ingredient PII and sign C2PA last (`c2patool`).
4. Verify final exported and CDN-served files with `exiftool` and `c2patool`. Confirm EU legal disclosure requirements with counsel.
