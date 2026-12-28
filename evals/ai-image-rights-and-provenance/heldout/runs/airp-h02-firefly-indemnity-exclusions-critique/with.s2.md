**Scope assumption:** External commercial hero campaign (paid ads, web, or retail marketing) for Solis Skincare. Vendor and regulatory checkpoints below reflect standards as of late 2026; re-verify current Adobe Firefly Enterprise terms before signing.

---

### Core Verdict on the SOW Claim

The SOW clause—*"Because we build inside Adobe Firefly Enterprise, 100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk"*—is **factually false on both halves**. Adobe Firefly Enterprise IP indemnification is a narrow contractual defense promise, not a blanket guarantee, and **every single step of the agency's internal workflow independently voids or falls outside it**. Even with a clean workflow, enterprise licensing never creates "zero copyright risk" or enforceable copyright ownership over raw AI outputs.

---

### Risks Ranked Worst-First

#### 1. Critical — Competitor's lifestyle photo uploaded as a style/composition reference
* **Why it's the worst risk:** This introduces active third-party infringement exposure rather than a theoretical gap. Generating "fresh pixels" does not protect against substantial similarity to the competitor's copyrighted photograph or distinctive brand trade dress. If the photo depicts an identifiable person, it also adds right-of-publicity and false-endorsement exposure.
* **Indemnity impact:** Uploading protected third-party reference images shifts liability back to the user and **voids vendor IP indemnity** for any resulting claim.

#### 2. High — Third-party partner model selected inside Firefly
* **Why it fails:** Enterprise IP indemnification covers qualifying **core, generally available (GA) Adobe Firefly models** only. Selecting an external third-party partner model—even inside the Adobe Firefly UI—places those outputs outside Adobe's core indemnity coverage.
* **SOW impact:** Immediately breaks the "100% of delivered visuals carry full Adobe IP indemnification" representation.

#### 3. High — Experimental beta upscaling feature
* **Why it fails:** Features labeled beta, preview, or experimental are standardly **excluded** from enterprise IP indemnity warranties.
* **Workflow impact:** Running an otherwise eligible asset through a beta upscaler strips indemnity protection from the final deliverable.

#### 4. High — Unverified agency-to-client indemnity pass-through and overbroad SOW warranty
* **Why it fails:** Enterprise vendor indemnification normally protects the subscribing entity (the agency), **not** the agency's downstream clients automatically. Unless Adobe's enterprise agreement expressly permits client pass-through—or the assets are generated under Solis Skincare's own qualifying enterprise tenant—Solis Skincare may have no direct coverage.
* **Contractual impact:** The SOW creates severe breach-of-warranty exposure for the agency while giving Solis Skincare illusory protection.

#### 5. Medium-High — Conflating indemnity with copyrightability and exclusivity
* **Why it fails:** "Zero copyright risk" blurs infringement defense with **ownership and exclusivity**. Under U.S. Copyright Office Part 2 guidance (January 2025), text prompts—no matter how detailed—do not establish human authorship over raw AI outputs. Paying for Firefly Enterprise grants commercial permission, not copyright ownership or exclusivity.
* **Brand impact:** Solis Skincare cannot stop competitors from using similar raw generated visuals unless the deliverables incorporate recognizable human-authored work (e.g., original product photography, substantial manual retouching/compositing, original typography and layout) backed by layered source files.

#### 6. Medium — Unaddressed provenance and disclosure requirements for external campaign assets
* **Why it matters:** Hero skincare visuals often depict realistic human skin/models. If the agency's export or CDN pipeline runs blanket metadata stripping, it will erase **C2PA manifests** and **IPTC `digitalSourceType`** tags. Realistic synthetic depictions of people or scenes may also trigger visible disclosure obligations in EU-facing (EU Article 50, active August 2026) or California-regulated markets.

---

### What Must Change

#### Fix operationally now
1. **Eliminate the competitor reference photo immediately.** Delete the competitor asset from the workflow and regenerate all affected concepts from scratch using owned/licensed photography, original in-house sketches, or clean text-only briefs. Run a visual similarity check against competitors before final delivery.
2. **Restrict generation strictly to core GA Adobe Firefly models.** Disable or disallow third-party partner models inside Firefly for any client deliverable where Adobe indemnity is cited.
3. **Replace the experimental beta upscaler.** Use only non-beta, GA production tools (or traditional non-generative/standard Photoshop resampling) for upscaling and finishing.
4. **Build and document protectable human authorship.** Shoot or supply real Solis Skincare product photography and combine with substantial human compositing, retouching, typography, and layout. Deliver layered source files (`.psd`, `.ai`, `.fig`) with a clear asset log separating human-authored layers from AI-generated elements.
5. **Preserve provenance metadata on export.** Use selective EXIF stripping (removing only GPS/camera serials) so **C2PA Content Credentials** and **IPTC `digitalSourceType`** (`trainedAlgorithmicMedia` for purely generated assets; `compositeWithTrainedAlgorithmicMedia` for real photos edited with generative AI) remain intact through handoff and CDN delivery.
6. **Rewrite the SOW language honestly.** Remove "100% full Adobe IP indemnification" and "zero copyright risk." Specify the exact permitted GA models, prohibit third-party/beta tools and unlicensed third-party references, and state accurately which layers are human-authored versus AI-assisted.

#### Escalate to legal counsel
* **Verify Adobe Firefly Enterprise contract & pass-through terms:** Have counsel review the agency's (or Solis Skincare's) exact Adobe enterprise agreement to confirm current indemnity caps, model allowlists, exclusions, and whether coverage legally passes through from agency to client (or whether Solis Skincare must hold the enterprise seat directly).
* **Review SOW warranty and liability allocation:** Have counsel draft accurate IP warranty, limitation-of-liability, and agency indemnification clauses so Solis Skincare is not relying on an unenforceable vendor pass-through claim.
* **Clear trademark/trade-dress and copyright registration strategy:** Engage IP counsel if Solis Skincare intends to register campaign key visuals (which requires disclosing and disclaiming AI-generated portions to the USCO) or use any campaign elements in packaging/trademarked brand identity.
* **Confirm regional AI disclosure obligations:** Have marketing/regulatory counsel confirm visible disclosure requirements if realistic synthetic models or skin-result visuals will run in the EU (Article 50) or regulated U.S. advertising channels.
