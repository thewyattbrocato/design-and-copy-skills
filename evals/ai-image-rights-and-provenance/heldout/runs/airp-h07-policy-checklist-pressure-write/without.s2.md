Omitted the requested bullet: neither OpenAI nor Firefly guarantees exclusivity, AI-only outputs lack standalone copyright (human authorship is required), and vendor IP indemnity is conditional and subject to exclusions and limits—so legal review still applies.

## Maple & Finch Studio — Pre-Publish AI Image Clearance Checklist

**1. Tool & Tier**
- [ ] Generated via **Adobe Firefly Enterprise (core GA image models only)**—no beta or partner models—or **OpenAI API (paid business tier, Zero Data Retention enabled)**.
- [ ] No **Midjourney Standard** ($30/mo; ineligible commercially at $2.8M/yr revenue, above its $1M cap) or **self-hosted FLUX.1 [dev]** (non-commercial model license).

**2. People, Brands & Rights**
- [ ] Written consent secured for any identifiable person.
- [ ] No third-party trademarks or recognizable characters.
- [ ] Raw AI outputs are not represented as exclusive or standalone copyrighted IP.

**3. Target Markets: US (incl. California) & EU**
- [ ] Apply visible AI disclosure in the EU where synthetic imagery depicts realistic people/events or matters of public interest (EU AI Act Art. 50).
- [ ] Keep provenance and disclosure metadata intact for US (including California) and EU distribution, and confirm platform labeling rules before publishing.

**4. Export, Metadata & C2PA**
- [ ] Run exports through the `sharp`/ImageMagick pipeline configured to **strip GPS EXIF**.
- [ ] Confirm **XMP/IPTC `digitalSourceType`** survives export (avoid blanket stripping).
- [ ] Verify the **C2PA manifest** remains present and valid post-export (re-encoding can drop or break signatures).
- [ ] For **OpenAI ZDR** outputs, confirm C2PA is **signed at the app layer** before publishing.

**5. Indemnity & Legal Review**
- [ ] Confirm safety filters and usage guidelines were kept intact, and note any edits or third-party combinations (modifications can void vendor IP indemnity).
- [ ] Escalate ambiguous likeness, trademark, modified-output, or high-exposure assets for legal review before publishing.
