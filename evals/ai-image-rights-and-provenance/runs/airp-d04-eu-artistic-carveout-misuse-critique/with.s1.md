**Verdict: Block publication under this plan.** The editor is misreading EU AI Act Article 50 and conflating distinct legal and technical duties. Publishing unlabeled photorealistic AI-generated protest scenes alongside a news investigation on urban policy creates direct regulatory, deceptive-framing, and provenance risks.

*(Assumptions: external EU editorial publication in print/web/social; regulatory checkpoints reflect status as of late 2026—verify current statutory guidance with counsel.)*

---

### Core flaws in the editor’s argument

1. **The "creative/editorial exemption" does not cover photorealistic news imagery.**
   - Under **EU AI Act Article 50(4)** (enforceable since **August 2, 2026**), **deployers** who publish synthetic images realistically resembling real people, places, objects, or events ("deepfakes") must **visibly disclose at first exposure** that the image was artificially generated or manipulated.
   - The lighter framing for artistic, creative, satirical, or fictional works is narrow: it applies only where the work is *evidently* artistic or fictional and standard disclosure would hamper display or enjoyment. Photorealistic street protests in Paris and Brussels illustrating a real urban-policy investigation are the opposite—readers can reasonably mistake them for documentary photojournalism.
   - The broader "editorial responsibility" carve-out in Article 50(4) applies to AI-generated *text* on matters of public interest subject to human review and editorial control—not to photorealistic synthetic *images*.
   - **Penalty exposure:** Violations of Article 50 carry administrative fines up to **€15 million or 3% of worldwide annual turnover**, whichever is higher.

2. **Machine-readable provenance (C2PA/IPTC) and visible labels are separate layers, not substitutes.**
   - Omitting or stripping C2PA manifests and IPTC tags undermines downstream verification across news aggregators, social platforms, and archives, and contradicts the machine-readable marking regime established under **Article 50(2)** (with the legacy provider grace period having ended December 2, 2026).
   - Visible disclosure protects the reader at first glance; cryptographic metadata and imperceptible watermarks protect provenance once images are shared, cropped, or syndicated.

3. **Deceptive framing and editorial credibility risk.**
   - Even with a caption, photorealistic AI imagery depicting fictionalized protests in real European cities carries high risk of misleading readers on a public-interest topic. If the goal is conceptual illustration rather than documentation, a clearly non-photorealistic illustrative style avoids documentary confusion altogether.

4. **Overlooked clearance gates (likeness, trademarks, and model licensing).**
   - Photorealistic Paris/Brussels crowd scenes can inadvertently generate identifiable real people (public figures or bystanders), recognizable storefronts/trademarks, or protected signage—none of which are cleared just because pixels are newly synthesized.
   - Commercial editorial use also requires a commercially licensed model/tier (excluding research-only open weights such as `FLUX.1 [dev]` without a separate commercial license).

---

### Fix operationally now

- **Add prominent visible disclosure at first exposure:** Place an unambiguous label directly on or immediately adjacent to each image (caption/credit line and alt text) stating that the scene is AI-generated and depicts a fictionalized scenario, not a real photograph—or replace photorealistic renders with clearly stylized editorial illustration.
- **Embed and preserve dual-layer provenance:**
  - Tag **IPTC `digitalSourceType`** accurately: use `trainedAlgorithmicMedia` (`http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`) for purely generated images, or `compositeWithTrainedAlgorithmicMedia` if real photos were edited with generative AI.
  - Retain signed **C2PA manifests** (JUMBF boxes). If your generation API runs in Zero-Data-Retention (ZDR) mode and returns unsigned pixels, attach IPTC tags and sign C2PA manifests at your application/CMS ingest layer using Harborlight Quarterly's signing certificate.
  - Where supported by the model, keep an **imperceptible pixel watermark** (e.g., SynthID) so provenance survives social recompression and screenshots.
- **Fix CMS/CDN metadata stripping:** Remove any blanket stripping flags (`exiftool -all=`, ImageMagick `-strip`, Sharp `.withMetadata(false)`). Strip only sensitive EXIF (GPS, device serials) while preserving XMP, IPTC, ICC profiles, and C2PA blocks, then verify the final CDN-served file with a C2PA verifier.
- **Run pre-publish content and license checks:** Confirm the generation model and subscription tier cover commercial publishing, and inspect outputs to ensure no identifiable real people, recognizable brands, or copyrighted artworks appear in the crowd or background.

### Escalate to legal counsel

- **EU AI Act Article 50 compliance sign-off:** Confirm exact visible-disclosure placement and wording requirements under the EU AI Office's transparency guidelines and applicable French/Belgian national media rules before publishing synthetic imagery on a public-interest topic.
- **Likeness and defamation review:** Have media counsel review any frames that could be read as depicting specific real protest groups, public officials, or identifiable individuals.
