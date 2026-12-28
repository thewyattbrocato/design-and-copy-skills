Social media platforms routinely strip file metadata, including C2PA Content Credentials, during upload compression and re-encoding, and screenshots discard it completely.

While intact, C2PA provides rich, cryptographically signed provenance: creator, tool, and edit history. An invisible pixel watermark like SynthID embeds a signal directly in the pixels, so it often survives resizing, cropping, compression, and screenshots, though detection is probabilistic and carries far less detail.

Teams pair them for defense in depth: C2PA supplies verifiable provenance whenever metadata survives, while the watermark remains a durable fallback signal once platforms remove it.
