*Assumptions: External commercial hero campaign (paid ads, web, and/or retail display, potentially reaching US/EU audiences); vendor and regulatory checkpoints reflect late 2026 guidance and must be re-verified against current agreements.*

### Verdict on the Agency’s Claim

The SOW statement—*"100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk"*—is **false on both counts**.

1. **Zero deliverables are indemnified under this workflow:** Every single step the agency described internally (third-party partner model, beta upscaler, and uploaded competitor photo) triggers a standard exclusion that voids Adobe’s enterprise IP indemnity.
2. **Indemnity is not "zero copyright risk" or exclusive ownership:** Even on a clean, eligible workflow, vendor IP indemnity is a narrow contractual defense backstop—not a guarantee against infringement claims, not enforceable copyright over AI outputs, and not automatically transferable from an agency to its client.

---

### Risks, Ranked Worst-First

1. **Competitor’s lifestyle photo as a style/composition reference (Critical — direct infringement, likeness, and indemnity voidance)**
   - **Voids vendor indemnity:** Enterprise IP indemnity requires clean, authorized user inputs. Uploading a competitor’s copyrighted photo shifts infringement liability directly onto the agency and Solis.
   - **"Fresh pixels" do not clear third-party IP:** Generating new pixels from a competitor's photo does not shield against **substantial similarity** (copyright infringement) or **trade dress / brand confusion** (distinctive skincare styling, bottle silhouettes, or visual identity).
   - **Hidden likeness/publicity risk:** If an identifiable model appears in the competitor’s lifestyle photo, using it creates two separate blockers—the photographer/competitor’s copyright *and* the model’s right of publicity / false-endorsement claim.

2. **False SOW warranty & unverified agency-to-client indemnity pass-through (High — contractual & financial exposure)**
   - **No automatic pass-through:** Adobe’s enterprise IP indemnity applies to the contracting enterprise entity under its specific agreement. Agencies cannot assume coverage passes through to downstream clients like Solis Skincare unless expressly permitted in the enterprise contract.
   - **Unbacked warranty:** Promising "full Adobe IP indemnification and zero copyright risk" exposes the agency to breach-of-warranty liability and leaves Solis relying on third-party protection it does not actually hold.

3. **Third-party partner model selected inside Firefly (High — excluded from Adobe indemnity)**
   - Running a model inside the Firefly interface does **not** extend Adobe’s IP indemnification to it. Enterprise IP indemnity covers only **Adobe’s core, generally available (GA) Firefly models** under a qualifying enterprise plan—never third-party partner models hosted in the same UI.

4. **Experimental beta upscaling feature (Medium-High — excluded from indemnity)**
   - Features labeled beta, preview, or experimental are routinely carved out of enterprise IP indemnity warranties. Running the hero image through a beta upscaler can disqualify the final deliverable even if the base generation were clean.

5. **No enforceable copyright or exclusivity on raw AI visuals (Medium — brand/hero asset vulnerability)**
   - Under USCO *Part 2: Copyrightability* guidance (January 2025), text prompts alone—regardless of complexity or iteration—do not establish human copyright over raw AI outputs.
   - Paying for an enterprise plan grants commercial use permission, not exclusivity. Solis cannot stop competitors from using visually similar AI-generated scenes unless protectable human authorship (owned photography, substantial manual retouching/overpainting, original layout/typography) is built into the asset.

6. **Provenance stripping & commercial disclosure gaps (Medium — regulatory & pipeline compliance)**
   - Exporting hero visuals through standard web optimizers or blanket EXIF strippers (`exiftool -all=`, ImageMagick `-strip`, Sharp `.withMetadata(false)`) silently wipes **C2PA manifests** and **IPTC `digitalSourceType`** metadata.
   - Realistic synthetic depictions of people or scenes in external campaigns face transparency rules in EU markets (**EU AI Act Article 50**, enforceable August 2026, requiring visible disclosure at first exposure for realistic synthetic depictions) and California provenance rules (**SB 942 / AB 853 / SB 1000**, operative August 2026).

---

### What Must Change

#### Fix operationally now
- **Purge the competitor reference and all derived assets:** Stop using the competitor’s photo immediately and discard any outputs influenced by it. Use only Solis-owned product photography, original human sketches/art direction, or properly licensed reference assets (with explicit written talent releases covering AI/synthetic use if any identifiable person is depicted).
- **Lock generation to core GA Firefly models only:** Disable or prohibit third-party partner models inside Firefly for any deliverable expected to qualify for Adobe indemnity.
- **Remove the beta upscaler:** Replace the experimental upscaler with a GA production tool or standard human retouching/compositing in Photoshop.
- **Anchor hero visuals in human authorship and preserve source layers:** Composite Solis’s real product photography with substantial human retouching, overpainting, and original typography/layout. Require the agency to deliver layered source files (`.psd`/`.ai`) documenting human-authored layers vs. AI-generated elements.
- **Preserve dual-layer provenance through export:** Strip only sensitive EXIF (GPS, device serials, local paths) while retaining XMP, **IPTC `digitalSourceType`** (`compositeWithTrainedAlgorithmicMedia` for real product photos with AI backgrounds, or `trainedAlgorithmicMedia` for purely generated visuals), and **C2PA manifests**. Verify C2PA signature integrity on the final CDN-served hero files, and plan visible AI disclosures for realistic synthetic depictions in EU-facing or regulated ad channels.

#### Escalate to legal counsel
- **Rewrite the SOW indemnity and risk clauses:** Strike *"100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk."* Replace with accurate covenants covering approved GA models, clean/owned inputs, disclosed AI usage, and explicit agency vs. client liability allocation.
- **Audit the Adobe Enterprise contract for pass-through coverage:** Have counsel verify the agency’s current Adobe Enterprise terms (model allowlists, exclusions, liability caps) and confirm whether indemnity covers Solis as a downstream client—or whether Solis must generate/license assets under its own enterprise seat.
- **Clear final hero assets and registration/disclosure obligations:** Have IP and advertising counsel review final hero compositions for trademark/trade-dress similarity, advise on EU/California ad-disclosure wording, and handle any U.S. copyright registration filings (which require disclosing and disclaiming unprotectable AI-generated portions).
