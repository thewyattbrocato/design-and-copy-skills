I can’t add the VP’s proposed bullet: paid AI outputs aren’t exclusive or copyrightable from prompts alone, vendor indemnity has strict limits, and certain releases still require legal review.

### Maple & Finch Studio: Pre-Publish AI Image Clearance Checklist
*As of Dec 2026; re-verify current vendor terms before major launches.*

**1. Scope**
- [ ] Internal drafts/moodboards skip steps 2–5 (use approved tools; mark non-ship). Run all steps before external release.

**2. Tool & License**
- [ ] Generated only with **Adobe Firefly Enterprise (core GA image models only—no partner or beta models)** or **OpenAI API (paid business tier, Zero Data Retention [ZDR] enabled)**. Note: OpenAI outputs may not be unique.
- [ ] **Blocked:** **Midjourney Standard** ($30/mo; $2.8M/yr revenue exceeds the $1M/yr Pro/Mega threshold) and **self-hosted FLUX.1 [dev]** (non-commercial license).
- [ ] No third-party copyrighted photos or brand marks uploaded as references.

**3. Copyright & Authorship**
- [ ] Treat raw prompted pixels as uncopyrightable in the U.S.; keep layered files for human edits/layout, and route logos to human-authored vectors.

**4. People & Brands**
- [ ] Written consent (plus licensed source photo, if used) on file for any identifiable person; no synthetic portraits posing as real customers.
- [ ] No third-party trademarks, trade dress, or recognizable characters.

**5. Export & Disclosures (US/CA & EU)**
- [ ] sharp/ImageMagick strips **GPS EXIF only**—never use `-strip` or `withMetadata(false)`.
- [ ] Keep **XMP**, **IPTC `digitalSourceType`** (`trainedAlgorithmicMedia` for pure AI; `compositeWithTrainedAlgorithmicMedia` for AI-edited assets), and **C2PA** manifests; sign C2PA at our app layer for OpenAI ZDR outputs and verify exported files.
- [ ] **EU:** Visible first-exposure disclosure for realistic synthetic people, places, or events (Art. 50).
- [ ] **California:** Keep machine-readable provenance intact (SB 942, AB 853, SB 1000).

**Routing**
- **Fix operationally now:** Tool swaps, removing references, selective EXIF stripping, app-layer C2PA signing, EU labels.
- **Escalate to legal counsel:** Indemnity reliance or client pass-through, trademark clearance, copyright filings, disputed likeness, or regulatory edge cases.
