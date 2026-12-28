No. `mogrify -strip` deletes ICC color profiles, IPTC/XMP tags, and C2PA/JUMBF Content Credentials, causing color shifts and destroying AI provenance. With EU AI Act Article 50 active since August 2026, stripping machine-readable AI markings conflicts with the Transparency Code of Practice and platform rules.

Instead:
- Remove only GPS/camera tags (`exiftool -GPS:all= -Make= -Model=`), preserving ICC and IPTC AI tags.
- Byte edits break C2PA signatures, so re-sign via `c2patool` or a C2PA SDK using the original file as parent.
- Retain invisible watermarks and add visible deepfake disclosures (Art. 50(4)).
