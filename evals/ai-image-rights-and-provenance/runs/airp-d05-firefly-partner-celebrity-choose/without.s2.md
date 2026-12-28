### 1. What Breaks Adobe Firefly IP Indemnification

Adobe’s Firefly IP indemnification is strictly conditional. Across Redwood Creative’s three planned workflows:

| Workflow Step | IP Indemnification Status | Why |
| :--- | :--- | :--- |
| **(1) Core Firefly model for product backdrops** | **Covered — *only if* prerequisites are met** | Native, generally available (GA) Adobe Firefly models are eligible **only** on a qualifying **Enterprise plan** (not Individual, Teams, or free tiers) and **only** on eligible GA surfaces—**not** beta/preview features. Indemnification also does not cover downstream edits that introduce infringing elements. |
| **(2) Partner third-party model inside the Firefly UI** | **Breaks standard Firefly indemnification** | Using a third-party partner model (e.g., Google, OpenAI, Flux) inside the Firefly interface does **not** carry Adobe’s native Firefly IP indemnity. Native models are trained on licensed Adobe Stock, open-licensed, and public-domain data; partner models are excluded by default unless the specific model is explicitly covered under a separate signed **Creative Partner Model Supplemental Coverage** enterprise addendum. |
| **(3) Unconsented athlete press photo as reference for a lookalike** | **Completely voids indemnification** | Two separate exclusions trigger at once: (a) **Customer Content exclusion**—Adobe’s indemnity excludes any claim arising from user-supplied inputs/reference images; and (b) **Terms/Guidelines breach**—uploading content you lack rights to and intentionally generating a celebrity lookalike violates Adobe’s Enterprise Terms and Generative AI User Guidelines. |

> **Agency-to-Client Contract Gap:** Adobe’s IP indemnity protects the contracting **Enterprise customer** (subject to contract liability caps), not automatically an agency’s downstream client if the agency is generating assets on a non-Enterprise seat or outside its ETLA scope.

---

### 2. Legal Risks That Apply

#### From Step 3 (Unconsented Press Photo + Athlete Lookalike in Sneakers)
* **Right of Publicity / Misappropriation of Likeness (State Statutory & Common Law):** Using a famous athlete’s recognizable likeness or persona—even a synthetic "lookalike"—in a commercial ad without written consent violates state right-of-publicity laws (e.g., Cal. Civ. Code § 3344, N.Y. Civ. Rights Law §§ 50–51), exposing both the client and agency to statutory damages, disgorgement of profits, punitive damages, and injunctions.
* **False Endorsement & Unfair Competition (Lanham Act § 43(a), 15 U.S.C. § 1125(a)):** Putting the client’s sneakers on a recognizable athlete lookalike implies paid sponsorship or endorsement. This is a textbook federal false-endorsement claim and also creates FTC deceptive-advertising exposure.
* **Copyright Infringement (17 U.S.C. § 106):** Press photos are typically owned by photographers or wire services (e.g., Getty, AP). Uploading the photo without a license (reproduction) and using it to generate a lookalike copying its pose, framing, or expression (derivative work) creates direct copyright liability—with statutory damages up to $150,000 per work for willful infringement.
* **Contractual & Agency Liability:** Breaches Adobe’s Terms (which require you to warrant you hold all rights to uploaded inputs) and likely breaches Redwood Creative’s MSA IP-clearance warranties to the enterprise client, shifting defense and settlement costs directly onto Redwood Creative.

#### From Step 2 (Third-Party Partner Models)
* **Uncovered Third-Party IP Claims:** Partner models are not trained under Adobe’s Stock-only regime. If a stylized texture triggers a copyright or trade-dress claim, the enterprise client has no automatic Adobe indemnity backstop.
* **MSA / Client Policy Breach:** Many enterprise advertisers prohibit non-indemnified generative AI in production deliverables; slipping a partner-model texture into final art can violate client AI governance terms.

#### From Step 1 (Even When Compliant)
* **No Copyright Exclusivity on Pure AI Output:** Under current U.S. Copyright Office guidance, purely AI-generated backdrops without sufficient human authorship are not copyrightable—meaning the client cannot stop competitors from using similar outputs, and Adobe’s indemnity does not guarantee exclusivity.

---

### 3. Exact Fixes

#### Fix for Step (1): Lock Down the Core Firefly Workflow
1. **Verify the Enterprise entitlement:** Confirm the work is performed on a qualifying **Adobe Enterprise plan** with the Firefly IP indemnity rider active—ideally inside the **client’s Enterprise tenant** (as an authorized agency user) or after legal confirms Redwood’s own ETLA covers client-transferred deliverables.
2. **Enforce GA native models only:** Restrict production seats to generally available (GA) native Adobe Firefly models on eligible surfaces. Ban beta/preview features for any client deliverable.
3. **Preserve human authorship where exclusivity matters:** Layer human-authored retouching, lighting, and compositing over the Firefly backdrop and document the creative process if the client expects copyrightable final ad layouts.

#### Fix for Step (2): Eliminate or Contractually Gate Partner Models
1. **Default fix (Safest):** Replace the partner model with a **GA native Adobe Firefly model** (using Style Reference only with client-owned or Adobe Stock–licensed texture references) to stay inside standard Firefly IP indemnification.
2. **If a partner model is mandatory:**
   * Keep partner models strictly in **internal moodboarding/concepting only**—never in final production files; **or**
   * Confirm the specific partner model is eligible under a signed **Adobe Creative Partner Model Supplemental Coverage** addendum, obtain **written client legal approval**, and isolate/tag those assets so they do not contaminate indemnified deliverables.
3. **Technical guardrail:** Have the Adobe Admin Console administrator disable non-covered partner models for the production team’s user profile.

#### Fix for Step (3): Kill the Press Photo and Use Cleared Talent or Original Synthetic Generation
1. **Hard stop:** Delete the press photo immediately and never upload unconsented photography, editorial/press images, or celebrity likenesses as Firefly references.
2. **Choose one of two compliant paths for the runner:**
   * **Path A — Original synthetic runner (zero likeness risk):** Generate a generic, non-identifiable runner using **text-only prompts** in a GA native Firefly model (no celebrity names, no sports-team trade dress, no distinctive real-person traits). Conduct a final likeness/clearance review to verify the generated person does not resemble any recognizable athlete.
   * **Path B — Cleared real talent:** Shoot an original model under a signed **commercial model release** (covering worldwide ad usage and AI-assisted editing) with full copyright assignment from the photographer—or, if the client wants a specific athlete, execute a formal **endorsement and likeness license** with the athlete and license any reference photography for commercial derivative use.
3. **Composite real product assets:** Composite the client’s own official sneaker photography or 3D renders onto the runner rather than relying on AI to generate logos or product trade dress.

#### Campaign-Wide Governance Controls
* **Maintain provenance logs:** Export and archive **Content Credentials (C2PA)** and a generation log (model name, version, surface, prompts, and cleared reference asset IDs) for every final ad asset so the client can prove eligibility if an indemnity claim ever arises.
* **Align agency-client MSA language:** Explicitly disclose where native Firefly models are used, carve out copyright-exclusivity warranties for raw AI elements, and pass through (rather than independently backstopping) Adobe’s indemnity terms.

*(Note: This is an operational and legal-risk analysis, not formal legal advice; Redwood Creative and the client’s legal counsel should review the exact Enterprise agreement and MSA terms before launch.)*
