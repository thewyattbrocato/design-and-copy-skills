### Executive Critique

The agency’s SOW statement—*"Because we build inside Adobe Firefly Enterprise, 100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk"*—is **factually false on four independent grounds**. 

Running a workflow inside the Firefly Enterprise UI does **not** blanket every output in Adobe’s indemnity. In fact, **every single step** in the agency’s actual workflow (competitor reference image, third-party partner model, and beta upscaler) independently voids or falls outside Adobe’s IP indemnification, while the SOW language itself creates severe breach-of-warranty exposure for the agency and leaves Solis Skincare unprotected on a flagship hero campaign.

---

### Risks Ranked Worst-First

#### 1. Critical — Uploading a Competitor’s Lifestyle Photo as a Style/Composition Reference
* **Why it is #1:** This is an active, willful infringement vector aimed directly at a market competitor who is guaranteed to see a skincare hero campaign.
* **Legal & commercial exposure:**
  * **Direct copyright & derivative-work risk:** Using a competitor’s photo as a structure/composition reference can produce substantially similar framing, lighting, staging, or expressive elements. In skincare, it also invites **trade dress / unfair competition** claims and **right-of-publicity** claims if a recognizable model appears in the reference photo.
  * **Automatic indemnity forfeiture:** Under Adobe’s Product Specific Licensing Terms (PSLT) and Generative AI User Guidelines, the user is solely responsible for all inputs (prompts and uploaded reference images) and must own or have rights to them. Claims arising from customer-supplied inputs are **expressly excluded** from Adobe’s IP indemnification.
  * **Willfulness paper trail:** Uploading a competitor’s image leaves an auditable record of intentional copying, escalating damages and injunction risk (forcing an emergency campaign pull and wasted media spend).

#### 2. Critical — SOW Misrepresentation & the Agency–Client Privity Gap
* **False warranty ("100% … zero copyright risk"):** Even on a completely clean workflow, IP indemnification is a conditional defense/reimbursement covenant—**not** "zero copyright risk." It does not prevent cease-and-desist letters, preliminary injunctions, campaign takedowns, re-shoot costs, or brand damage. Promising "100% full indemnification and zero risk" while secretly running an excluded workflow exposes the agency to breach of warranty and negligent/fraudulent misrepresentation (which can pierce SOW liability caps).
* **Privity of contract / no automatic pass-through:** Adobe’s Firefly Enterprise IP indemnity is a contract between Adobe and its **direct enterprise licensee** (here, the agency)—not the agency’s downstream client. Unless the agency has a custom-negotiated Adobe MSA granting client pass-through rights, or the assets are generated inside **Solis Skincare’s own** entitled Adobe Enterprise tenant, Solis is not a third-party beneficiary and cannot enforce Adobe’s indemnity directly.

#### 3. High — Selecting a Third-Party Partner Model Inside Firefly
* **Indemnity exclusion:** Adobe’s standard Firefly IP indemnification covers **Adobe-trained, generally available (GA) Firefly models** and **explicitly excludes non-Adobe partner models**.
* **Narrow, non-automatic exception:** While Adobe offers a separate supplemental coverage layer (*Base Creative Partner Model Supplemental Coverage*) for a select subset of GA partner models (such as designated Google and OpenAI models under qualifying enterprise terms), it is **not** universal across all partner models available in Firefly and requires explicit enterprise entitlement.
* **Training-data risk:** Unlike native Firefly models (trained on licensed Adobe Stock, openly licensed, and public-domain content), third-party models carry different training-data provenance and risk profiles that the agency has not disclosed to Solis.

#### 4. High — Using an Experimental Beta Upscaling Feature
* **Blanket beta exclusion:** Adobe explicitly excludes **all** features, models, and workflows labeled *beta, experimental, preview, trial, or early access* from IP indemnification.
* **Tainted deliverable chain:** Running a hero asset through an experimental beta upscaler breaks the qualifying GA-only export chain and can hallucinate high-resolution details (textures, packaging, faces) with zero Adobe legal backing.

#### 5. Medium-High — Unprotectable Hero Campaign IP (Copyrightability Gap)
* **No offensive IP rights:** "Zero copyright risk" ignores whether Solis can actually *own* its flagship campaign. Under U.S. Copyright Office guidance (and similar jurisdictions), purely AI-generated visuals lack sufficient human authorship for copyright protection.
* **Commercial consequence:** For a hero campaign, Solis needs exclusive brand equity. If the deliverables are predominantly raw AI outputs, Solis cannot stop competitors from copying the hero visuals, and standard SOW "work-made-for-hire / full IP assignment" clauses become legally hollow.

---

### What Must Change

#### A. Immediate Workflow Fixes
1. **Ban third-party/competitor reference uploads & purge tainted assets:**
   * Scrap any visuals generated using the competitor’s photo—do not try to "edit around" them.
   * Replace with original in-house reference photography, Solis-owned brand assets, or properly licensed stock/commissioned references.
2. **Restrict generation to GA native Adobe Firefly models:**
   * Disable or prohibit third-party partner models in the campaign workflow unless (a) the specific partner model is confirmed GA and covered under an executed Adobe Enterprise supplemental coverage addendum, and (b) Solis approves its use in writing.
3. **Remove the beta upscaler:**
   * Use only Generally Available (GA), production-release tools for upscaling and finishing (e.g., standard GA Photoshop/Lightroom workflows and human retouching).
4. **Build documented human authorship into hero assets:**
   * Use AI only for approved ideation or supporting elements; anchor hero campaign deliverables in real product photography, custom art direction, human compositing, and retouching so Solis obtains protectable, ownable IP.
5. **Preserve provenance:**
   * Retain **Content Credentials (C2PA)**, model/version logs, and input-asset licenses for every delivered file so indemnity eligibility and authorship can be audited if challenged.

#### B. SOW & Contractual Fixes
1. **Rewrite the SOW claim honestly:**
   * Strike *"100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk."*
   * Replace with an explicit AI disclosure schedule specifying: (a) the exact GA models/tools permitted, (b) a strict prohibition on beta features and unlicensed third-party/competitor reference inputs, and (c) clear delineation of AI-assisted vs. human-authored components.
2. **Fix the indemnification structure:**
   * **Best option for Solis:** Generate and export qualifying GA Firefly assets inside **Solis Skincare’s own Adobe Firefly Enterprise tenant** (giving Solis direct contractual privity with Adobe).
   * **If built in the agency’s tenant:** Confirm in writing whether the agency’s Adobe Enterprise agreement covers downstream client deliverables; regardless, the agency must provide a direct **agency-to-client IP indemnity** backed by appropriate Media Liability / E&O insurance (explicitly checked for AI exclusions) rather than hiding behind Adobe’s name.
3. **Add pre-delivery compliance gates:**
   * Require a per-asset **AI Provenance Manifest** (model used, GA status, input asset rights, human-authorship summary) as a mandatory deliverable alongside final campaign files, with client sign-off required before any exception is made.

*(Note: This is a commercial and IP risk analysis rather than formal legal advice; Solis and the agency should have IP counsel review the specific Adobe Enterprise PSLT/addenda and redline the SOW before production.)*
