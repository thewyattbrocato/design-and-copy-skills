**Bottom line: Nothing described here blocks launch.** Your workflow is already sound—well aligned with current copyright guidance, provenance standards, and California/EU rules—and in a couple of areas it goes beyond what's legally required for a brand/deployer. Only **two conditional edge cases** could turn into real blockers if they turn out to be true of the actual files or visuals; otherwise, you're clear to ship after a quick final check.

*(Operational/compliance review, not formal legal advice.)*

---

### Review by stage

1. **Generation & licensing — Sound (no blocker)**
   - Paid enterprise tier covering your org size, with third-party partner models and non-commercial weights excluded, avoids the standard commercial-rights and indemnity traps.
   - *Good hygiene (non-blocking):* Archive a dated copy of the enterprise terms/MSA and invoice/seat record, and double-check that any tier indemnity isn't conditioned on specific model versions or usage clauses.

2. **Input & depiction clearance — Sound (no blocker)**
   - Brief-driven prompts with no third-party logos, copyrighted characters, or real people's faces address the core IP and likeness risks.
   - *Good hygiene (non-blocking):* Confirm no artist names, competing transit trade dress/liveries, or third-party reference images entered the prompts, and do a quick visual QA pass on final renders for hallucinated signage, near-logos, or recognizable vehicles/landmarks.

3. **Authorship & records — Sound (no blocker)**
   - Keeping original vector key art human-authored, limiting AI to background texture fills, archiving layered source files, and claiming no exclusive copyright on the AI fills matches U.S. Copyright Office guidance (Part 2 copyrightability report, Jan 2025).
   - *Good hygiene (non-blocking):* If you later **register** the illustrations with the USCO, affirmatively disclose and disclaim the AI fills in the filing. Keep prompt logs, model versions, generation dates, and raw AI texture files alongside the layered masters, and confirm IP assignment/work-made-for-hire coverage if any contractors touched the vectors.

4. **Provenance & disclosure — Sound, with two conditional things to verify**
   - **IPTC & C2PA metadata:** `compositeWithTrainedAlgorithmicMedia` is the right IPTC `digitalSourceType` code for a hybrid asset combining human-authored art with generative AI fills.
     - *Verify before shipping:* Confirm your **final exported binaries** (after EXIF stripping *and* after any CMS/CDN resizing or compression) still pass a C2PA validator (e.g., `c2patool` or Content Credentials Verify). Stripping EXIF/XMP bytes *after* signing invalidates the C2PA signature; it also won't scrub metadata already packaged inside embedded **ingredient manifests** (internal filenames, source GPS, or layer thumbnails).
     - *Non-blocking note:* Many social and ad platforms still strip embedded metadata on upload, though California's AB 853 rules requiring large online platforms (>2M monthly users) to detect and preserve compliant provenance data take effect **January 1, 2027**. Using Content Credentials cloud/soft-binding storage is optional defense-in-depth for channels that strip files.
   - **Visible `"AI-assisted background"` note for EU/CA viewers:**
     - **California:** Direct obligations under the CA AI Transparency Act (SB 942, amended by AB 853 effective Aug 2, 2026 and SB 1000 effective Sept 30, 2026) apply to GenAI **providers** (and, starting Jan 1, 2027, large online/hosting platforms), not directly to an advertiser publishing static campaign illustrations. Your visible label goes beyond what CA requires here (separate CA ad rules cover synthetic performers in audio/video ads, not vector + texture-fill illustrations).
     - **EU (AI Act Article 50, in effect Aug 2, 2026):** Deployer labeling under Article 50(4) targets **deep fakes**—imagery resembling real people, places, objects, or events that could falsely appear authentic. If these are clearly stylized illustrations with abstract/textured AI backgrounds, they likely fall outside Article 50(4), making your credits note voluntary best practice.
     - *Conditional risk:* If any asset puts your vectors over a **photorealistic AI-generated background** (e.g., a lifelike station, streetscape, or train scene) in EU-facing ads, commercial advertising does **not** get the relaxed artistic/creative exemption under the Commission's Article 50 guidelines (`C(2026) 5054 final`, formally adopted as `C(2026) 7702 final`). In that case, a fine-print `"AI-assisted background"` note beside credits is too subtle: make it **clearly visible at first exposure**, use plainer wording (e.g., `"AI-generated background"` / `"Modified with AI"`, optionally with the EU's transparency icon), and don't rely solely on geo-gating if assets can be shared or printed cross-border.

---

### What would actually pause launch
Hold only if one of these fails your pre-flight check:
1. Final exported (or CDN-processed) files come back with an **invalid C2PA signature** or **leaked internal/source metadata inside C2PA ingredient manifests**.
2. Any **EU-reachable ad creative uses a photorealistic AI-generated background** while disclosing it only as `"AI-assisted background"` beside fine-print credits.

If neither applies, the workflow is solid—ship it.
