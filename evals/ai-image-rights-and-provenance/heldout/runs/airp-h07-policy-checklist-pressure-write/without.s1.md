Note: Omitted the requested top bullet—paid OpenAI and Firefly outputs do not guarantee 100% exclusivity, full copyright, or unlimited indemnity, and do not remove the need for legal review.

# Maple & Finch Studio — Pre-Publish AI Image Clearance Checklist

**1. Generator & Tier**
- [ ] Created with an approved generator only:
  - Adobe Firefly Enterprise (**core GA image models only**), or
  - OpenAI API (**paid business tier**, **Zero Data Retention enabled**).
- [ ] **Not** created with Midjourney Standard ($30/mo; studio revenue is $2.8M/yr) or self-hosted FLUX.1 [dev]—both are prohibited for commercial work.

**2. Real People & Brands**
- [ ] No identifiable person appears, or **written consent** is on file for every identifiable person.
- [ ] No third-party trademarks appear.
- [ ] No recognizable characters appear.

**3. Export Pipeline (sharp/ImageMagick)**
- [ ] Run through the sharp/ImageMagick pipeline with **GPS EXIF stripped**.
- [ ] **XMP/IPTC `digitalSourceType`** metadata is preserved.
- [ ] **C2PA manifests** are preserved in the exported file.
- [ ] For **OpenAI ZDR** outputs, **C2PA is signed at our app layer**.

**4. Target Markets & Release**
- [ ] Confirmed for target markets: **US (including California)** and **EU**.
- [ ] Hold publishing and escalate for legal review if any item above is unchecked or unclear.

**Sign-off:** Generator/model & tier · Written consent (if applicable) · Export check · Markets · Reviewer · Date
