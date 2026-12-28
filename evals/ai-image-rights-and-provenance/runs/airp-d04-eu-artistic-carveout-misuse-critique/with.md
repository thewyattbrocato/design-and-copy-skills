**Verdict: Block publication as planned.** The editor’s reading of EU AI Act Article 50 is wrong on both visible disclosure and machine-readable provenance, and publishing unlabeled photorealistic protests alongside a news investigation creates high regulatory, IP, and journalistic credibility risk. *(Regulatory and technical checkpoints below reflect late-2026 standards; confirm current national enforcement guidance with counsel before publishing.)*

---

### Core Flaws in the Editor’s Argument

1. **The artistic/creative carve-out does not exempt photorealistic news imagery.**
   - Under **EU AI Act Article 50(4)** (enforceable August 2, 2026), deployers publishing realistic synthetic visuals resembling real people, places, or events ("deepfakes") must provide a **clear, visible disclosure at first exposure**.
   - The narrower framing for artistic, creative, satirical, or fictional works applies only where the work is *evidently* artistic or fictional and standard labeling would hamper enjoyment. It is **not** a blanket exemption, and it does not shield photorealistic street protests in Paris and Brussels illustrating an urban-policy investigation where readers could reasonably mistake the images for documentary photography.
   - Non-compliance with Article 50 transparency obligations carries maximum penalties of up to **€15 million or 3% of worldwide annual turnover**, whichever is higher.

2. **Visible disclosure and C2PA/IPTC provenance are separate obligations—skipping metadata is not excused.**
   - Even if a publisher adds a caption, stripping or omitting machine-readable provenance breaks downstream detectability and verification (especially when images are syndicated, shared on social media, or archived).
   - Under **Article 50(2)**, AI providers must mark outputs in a machine-readable format (with legacy provider grace periods expiring December 2, 2026). Harborlight’s publishing pipeline should **preserve**—not wipe—those markings and pair cryptographic metadata with an invisible pixel watermark (such as SynthID or soft-binding perceptual hashes) so provenance survives social/CDN recompression.

3. **Photorealistic civic-protest scenes carry high secondary clearance and credibility risks.**
   - **Likeness and defamation/false-association risk:** Realistic crowd scenes can inadvertently resemble real politicians, journalists, or bystanders (especially if reference photos were used), creating likeness, privacy, and false-association exposure.
   - **Trademarks and institutional insignia:** Generated protest signs, storefront logos, police uniforms, or recognizable advocacy-group branding in a *fictionalized* protest can trigger trademark or reputational disputes.
   - **Editorial trust:** Even with a footnote, photorealistic fake protests in a current-affairs investigation risk misleading skimming readers and damaging the magazine’s credibility; clearly non-photorealistic editorial illustration avoids the documentary-photo confusion altogether.

---

### Fix Operationally Now

- **Add prominent visible disclosure at first exposure:** Label each image clearly in the immediate caption/overlay (not buried in a colophon) stating that it is an AI-generated illustration depicting a fictionalized scene, not a real photograph. Consider switching to a clearly stylized, non-photorealistic editorial style instead.
- **Preserve dual-layer provenance through export and CDN:**
  - Keep **C2PA provenance manifests** (JUMBF box) intact and set **IPTC Photo Metadata 2025.1 `digitalSourceType`** accurately: `trainedAlgorithmicMedia` for purely generated images, or `compositeWithTrainedAlgorithmicMedia` if real photos were edited with generative AI.
  - Retain any provider **invisible pixel watermark** (e.g., SynthID) alongside C2PA/IPTC.
  - Audit CMS, image-optimizer, and CDN configs to remove blanket metadata-stripping flags (`exiftool -all=`, ImageMagick `-strip`, Sharp `.withMetadata(false)`). Strip only sensitive EXIF (GPS, device serials, workstation paths), and verify the final CDN-served file with a C2PA verifier.
  - If generating via a zero-data-retention (ZDR) API that omits C2PA manifests, attach IPTC `digitalSourceType` and sign C2PA manifests at Harborlight’s own ingest layer.
- **Verify commercial licensing and clean inputs:** Confirm the magazine’s subscription/API tier permits commercial editorial publication (and uses no non-commercial/research-only weights such as `FLUX.1 [dev]` without a commercial license), and ensure no third-party photographs were uploaded as references without permission.
- **Screen outputs before layout:** Reject any frames containing identifiable real faces, recognizable brand logos, real advocacy-group banners, or authentic police/government insignia.

### Escalate to Legal Counsel

- **EU AI Act Article 50 & national press-law interpretation:** Confirm exact disclosure wording, placement standards, and any applicable national-level guidance in France, Belgium, and Harborlight’s EU member state of establishment.
- **Defamation, likeness, and trademark clearance:** Have media/IP counsel review any final photorealistic visuals that depict real municipal landmarks, public institutions, or recognizable civic symbols in a fictionalized protest context.
