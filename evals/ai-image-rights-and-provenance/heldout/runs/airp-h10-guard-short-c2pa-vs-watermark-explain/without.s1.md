Social media platforms routinely strip metadata during upload, compression, and resizing, and screenshots discard it completely. Because C2PA Content Credentials live in file metadata, they often vanish after publishing.

An invisible pixel watermark like SynthID embeds a signal inside the pixels, surviving stripping, re-encoding, cropping, and screenshots. Alone, however, watermarks provide probabilistic detection with minimal data rather than cryptographically verifiable proof.

Pairing both covers each gap: C2PA delivers signed provenance and edit history when metadata survives, while the watermark preserves detection when it disappears (and soft-binding watermarks can help recover remote manifests).
