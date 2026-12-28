*Assumptions: External commercial hero campaign (paid ads, landing pages, or retail/brand marketing) for Solis Skincare; vendor and regulatory checkpoints reflect status as of late 2026—verify current Adobe Enterprise contract terms before signing.*

### Verdict on the SOW Claim

The agency’s SOW statement—*"Because we build inside Adobe Firefly Enterprise, 100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk"*—is **factually false and contractually dangerous**. Enterprise IP indemnity is a narrow contractual defense backstop, never a "zero copyright risk" guarantee, and the agency’s internal workflow violates **three independent indemnity exclusions** while also ignoring client pass-through limits and U.S. copyrightability rules.

---

### Risks Ranked Worst-First

1. **Competitor’s lifestyle photo uploaded as a style/composition reference (Critical — active infringement + voided indemnity)**
   - Uploading a competitor’s copyrighted photograph as a reference input creates direct third-party infringement exposure (copyright in the photo, potential trade-dress/brand similarity, and right-of-publicity/likeness exposure if an identifiable model appears in the shot).
   - Generating "fresh pixels" does not insulate outputs from substantial-similarity or derivative-work claims.
   - Vendor enterprise IP indemnity explicitly excludes claims arising from user-supplied protected inputs or intentional mimicry of third-party works, shifting liability squarely onto the agency and Solis Skincare.

2. **False SOW warranty & unverified agency-to-client indemnity pass-through (Critical — contractual exposure)**
   - Promising "100% full indemnification" and "zero copyright risk" creates direct breach-of-warranty exposure for the agency and misleads Solis Skincare into skipping standard IP clearance.
   - Even on a completely clean Firefly Enterprise workflow, enterprise IP indemnity generally protects the subscribing enterprise entity—it does **not** automatically pass through from an agency’s seat to an external client unless expressly permitted in the enterprise agreement.

3. **Third-party partner model selected inside Firefly (High — excluded from Adobe indemnity)**
   - Selecting an external partner model inside the Firefly interface does not bring that model under Adobe’s core Firefly IP indemnity. Adobe’s enterprise indemnity is limited to eligible core GA Adobe Firefly models; partner models are excluded and governed by separate terms.

4. **Experimental beta upscaling feature (High — excluded from indemnity)**
   - Features labeled beta, preview, or experimental are excluded from enterprise IP indemnification warranties. Running otherwise eligible assets through a beta upscaler jeopardizes indemnity coverage on the final deliverables.

5. **Conflating commercial permission with copyrightability and exclusivity (Medium-High — weak brand protection)**
   - Paying for an Enterprise plan grants commercial permission to use outputs, **not** enforceable copyright or exclusivity.
   - Under U.S. Copyright Office Part 2 guidance (January 2025), text prompts—regardless of length or iteration—do not establish human authorship over raw generated images. Solis Skincare cannot register or enforce copyright over raw AI hero visuals or stop competitors from generating similar scenes unless substantial human authorship is built in and documented.

6. **Export provenance and synthetic-media disclosure gaps (Medium — operational/regulatory compliance)**
   - For an external commercial campaign, naive export or CDN optimization pipelines can strip **C2PA provenance manifests** and **IPTC `digitalSourceType`** metadata (`trainedAlgorithmicMedia` or `compositeWithTrainedAlgorithmicMedia`).
   - If the hero visuals depict photorealistic synthetic people or scenes in EU-facing or regulated markets, visible disclosure obligations (such as EU AI Act Article 50, enforceable August 2026) and California AI transparency requirements (operative August 2026) apply separately from machine-readable metadata.

---

### What Must Change

#### Fix operationally now
- **Purge the competitor’s photo and all derivatives:** Delete the competitor’s lifestyle photo from the workflow and discard every asset generated from it. Use only original, owned, or properly licensed reference material (plus explicit written talent/AI releases if any real person is depicted) or original human sketches/moodboards.
- **Lock generation to core GA Adobe Firefly models:** Remove all third-party partner models from the production workflow if the team intends to rely on Adobe’s core model indemnity posture.
- **Replace the beta upscaler:** Remove the experimental beta upscaling step and use a GA production upscaling or standard non-generative/GA retouching workflow.
- **Build and document human authorship for hero deliverables:** Composite real, human-photographed Solis Skincare product shots with substantial human retouching, layout, and original typography. Retain layered source files (`.psd`, `.ai`, `.fig`) and version history clearly separating human-authored layers from AI-generated layers.
- **Preserve provenance through export and CDN handoff:** Strip only sensitive EXIF fields (e.g., GPS, device serials) while preserving XMP, IPTC `digitalSourceType` (`compositeWithTrainedAlgorithmicMedia` for composited real product shots; `trainedAlgorithmicMedia` for purely generated images), and C2PA manifests. Verify final exported/CDN-served files with a C2PA verifier.

#### Escalate to legal counsel
- **Rewrite the SOW indemnity and IP clauses:** Strike *"100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk."* Have counsel draft accurate warranty language distinguishing human-authored vs. AI-generated components and allocating IP risk transparently between the agency and Solis Skincare.
- **Verify Adobe Enterprise contract terms and client pass-through:** Have counsel review the current Adobe Enterprise agreement to confirm the exact GA model allowlist, coverage caps/exclusions, and whether indemnity passes through to Solis Skincare—or whether Solis Skincare must generate/license under its own Enterprise contract.
- **Clear third-party IP, trade dress, and likeness:** Before launch, route final hero concepts through IP/marketing counsel to clear potential trade-dress or copyright similarity (especially given the prior competitor reference) and confirm releases for any real-person likeness.
- **Confirm registration and regional disclosure duties:** Consult counsel on any U.S. copyright registration filings (which require disclosing and disclaiming raw AI-generated portions) and on visible disclosure requirements under EU Article 50 or California transparency laws if the campaign distributes photorealistic synthetic scenes in those jurisdictions.
