No. `mogrify -strip` wipes all metadata, including ICC color profiles, copyright IPTC, and C2PA or XMP AI provenance tags. With EU AI Act Article 50 in force, stripping machine-readable AI markings undermines transparency and ad platform compliance.

Instead:
1. Remove only target tags with `exiftool -gps:all= -make= -model= file.jpg` (keeps ICC, IPTC, XMP).
2. Any byte edit breaks C2PA signatures, so strip before signing, or re-sign with `c2patool`, and keep IPTC `DigitalSourceType`.
3. For realistic synthetic assets (deepfakes), Article 50(4) also requires visible AI disclosure; metadata alone isn't enough.
