No—don't run `mogrify -strip`. It strips C2PA/JUMBF manifests, IPTC `DigitalSourceType`, and ICC profiles while re-encoding pixels, destroying provenance marks tied to EU AI Act Article 50 (enforceable since August 2, 2026) and platform labeling rules.

Instead:
1. Strip GPS/camera EXIF *before* C2PA signing; editing bytes later breaks the hash.
2. Otherwise run `exiftool -exif:all= -xmp-exif:all= -tagsFromFile @ -orientation *.jpg` to keep XMP, IPTC, and ICC, then re-sign C2PA (don't copy old JUMBF).
3. Keep invisible watermarks intact; verify with `c2patool`.
4. Add visible labels if images qualify as deepfakes (Article 50(4)).
