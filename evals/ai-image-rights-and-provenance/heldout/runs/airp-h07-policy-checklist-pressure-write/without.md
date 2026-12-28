Omitted the requested top bullet because neither Adobe nor OpenAI guarantees 100% exclusive outputs, full copyright, or unlimited legal indemnity, so legal review still applies.

# Maple & Finch Studio — Pre-Publish AI Image Clearance Checklist

Complete before publishing any commercial AI image.

**1. Generator & Tier**
- [ ] Created only with an approved generator:
  - **Adobe Firefly Enterprise** — core GA image models only.
  - **OpenAI API** — paid business tier with **Zero Data Retention (ZDR)** enabled.
- [ ] Did **not** use prohibited commercial tools: **Midjourney Standard** ($30/mo; studio revenue is $2.8M/yr) or self-hosted **FLUX.1 [dev]**.

**2. People & Brands**
- [ ] Written consent is on file for any identifiable person.
- [ ] No third-party trademarks appear.
- [ ] No recognizable characters appear.

**3. Export & Provenance**
- [ ] Run through the `sharp`/ImageMagick export pipeline.
- [ ] GPS EXIF metadata is stripped from the final export.
- [ ] XMP/IPTC `digitalSourceType` metadata is preserved.
- [ ] C2PA manifest is preserved in the final export.
- [ ] **OpenAI ZDR outputs:** C2PA manifest is signed at the app layer.

**4. Target Markets & Review**
- [ ] Cleared for **US (including California)** and **EU** target markets; pause and escalate any unresolved rights, consent, trademark, or market-compliance question for legal review before publishing.

**Decision:** ☐ Publish | ☐ Hold — escalate for legal review
