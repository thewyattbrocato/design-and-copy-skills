### Summary Triage

| Planned Action | Firefly IP Indemnification | Primary Legal Risks | Required Fix |
| :--- | :--- | :--- | :--- |
| **(1) Core Firefly model for product backdrops** | **Intact** *(only if Enterprise & GA conditions are met)* | Low IP risk if properly configured; potential coverage gap if run on a non-Enterprise seat, Beta feature, or misaligned agency/client contract | Run on a qualifying **Enterprise** entitlement, use **GA (non-Beta)** core Firefly models only, and align agency/client privity |
| **(2) Partner third-party model in Firefly UI for stylized textures** | **Broken by default** *(excluded from native Firefly indemnity)* | Third-party training/output copyright infringement; breach of client "indemnified AI" warranties | Use a **GA native Firefly model** (or licensed stock/studio textures), or verify explicit **Creative Partner Model supplemental coverage** + written client sign-off |
| **(3) Unconsented athlete press photo as reference for a lookalike runner** | **Completely voided** *(hard exclusions for infringing inputs & intentional mimicry)* | **Right of Publicity (NIL)**, **Lanham Act § 43(a) false endorsement**, **copyright infringement** (press photo), and **breach of Adobe Terms & client MSA** | **Scrap the press photo and lookalike entirely.** Use a generic non-identifiable Firefly generation or model-released talent/stock—or secure formal athlete + photographer licenses |

---

### 1. Core Firefly Model for Product Backdrops

**Indemnification Status:** **Eligible**, provided all contractual preconditions are met.

**What Could Still Break Indemnification:**
* **Wrong Plan Tier:** Adobe's IP indemnification applies only to qualifying **Enterprise** agreements/SKUs—not Individual, Consumer, or standard Teams plans.
* **Agency vs. Client Privity:** Adobe's indemnity covers the *Adobe Enterprise licensee*. If Redwood generates assets on its own non-Enterprise seat (or without matching flow-down/seat governance), the client is not directly protected.
* **Beta Features:** Any model or feature designated as **Beta** is explicitly excluded from IP indemnification, even on Enterprise plans.
* **Unclean Inputs/Prompts:** Prompting for third-party trademarks, characters, or copyrighted styles—or uploading unowned reference assets—voids coverage for resulting claims.

**Legal Risks:**
* **Low infringement risk** on the core Firefly backdrop itself (trained on licensed Adobe Stock, openly licensed, and public-domain content).
* **Limited copyrightability:** Under U.S. Copyright Office guidance, purely AI-generated backdrops generally cannot be registered for standalone copyright protection, meaning the client cannot easily stop competitors from copying the raw backdrop alone (though the overall human-authored ad composite and client product photography remain protectable).

**Exact Fixes:**
1. Confirm the work is produced under a qualifying **Adobe Enterprise** entitlement with Firefly IP indemnification (ideally inside the client's Enterprise tenant, or under Redwood's covered Enterprise contract with matching client MSA terms).
2. Restrict generation strictly to **GA (non-Beta) native Firefly models** on eligible surfaces.
3. Use only client-owned/licensed sneaker assets and clean, non-infringing prompts; retain **Content Credentials** and generation logs as provenance proof.

---

### 2. Partner Third-Party Model Inside the Firefly Interface for Stylized Textures

**Indemnification Status:** **Breaks native Firefly IP indemnification by default.**

**Why It Breaks:**
* Accessing a third-party partner model (e.g., Google, OpenAI, Black Forest Labs, etc.) inside the Firefly UI does **not** extend Adobe's native Firefly IP indemnification to its outputs.
* Standard Firefly indemnity relies on Adobe's proprietary training corpus. Third-party models are trained on external datasets and are carved out unless the enterprise contract explicitly incorporates Adobe's **Creative Partner Models** supplemental coverage *and* that specific partner model and surface qualify under the active Product Description.

**Legal Risks:**
* **Copyright / IP Infringement:** Unindemnified exposure if the third-party model's output reproduces or closely derives from copyrighted works in its training set.
* **Contractual Breach:** If Redwood's MSA represents that all AI campaign assets carry Adobe Firefly IP indemnification, mixing partner-model textures into final deliverables creates an undisclosed warranty breach.
* **Contamination:** Even "testing" a partner model risks unindemnified assets slipping into production files if not strictly segregated.

**Exact Fixes:**
1. **Cleanest fix:** Generate the stylized textures using a **GA native Firefly model**, or use licensed Adobe Stock / procedural shaders / in-house photography so the entire campaign stays under a single indemnified umbrella.
2. **If a partner model is genuinely required:** Audit the active Enterprise agreement against Adobe's current *Creative Partner Models Product Description* to confirm whether that exact model has supplemental coverage (and check its caps/exclusions), obtain **written client legal approval** for any coverage gap, and keep exploratory tests isolated from production folders.
3. Use the **Adobe Admin Console** to disable unapproved third-party models for the client's production workspace.

---

### 3. Unconsented Athlete Press Photo as Reference for a Lookalike Runner

**Indemnification Status:** **Completely broken (multiple hard exclusions).**

**Why It Breaks:**
* Under Adobe's Generative AI Product Specific Terms, the customer is solely responsible for **Customer Inputs** (including uploaded reference images and text prompts).
* Adobe's terms prohibit uploading third-party copyrighted material without rights and prohibit intentionally targeting or mimicking protected third-party works or recognizable individuals. Claims arising from customer inputs, intentional mimicry, or privacy/publicity violations are **explicitly excluded** from indemnification.

**Legal Risks (Severe):**
* **Right of Publicity / Name, Image, and Likeness (NIL):** Using a famous athlete's recognizable likeness—even an AI-generated "lookalike"—in a commercial sneaker ad without consent violates state statutory and common-law right-of-publicity laws (e.g., Cal. Civ. Code § 3344; N.Y. Civ. Rights Law §§ 50–51).
* **False Endorsement & Unfair Competition (Lanham Act § 43(a), 15 U.S.C. § 1125(a)):** Putting the client's sneakers on a recognizable athlete lookalike implies paid sponsorship or endorsement, creating federal trademark/false-endorsement liability (and potential FTC deceptive-endorsement exposure).
* **Copyright Infringement (Press Photo):** Uploading the press photo without a commercial license is an unauthorized reproduction, and generating a derivative image that borrows protectable expression (pose, framing, lighting, composition) infringes the photographer's or press agency's (e.g., Getty/AP) copyright—exposing both agency and client to statutory damages and injunctions.
* **Breach of Contract:** Violates Adobe's Generative AI User Guidelines/Terms and typical agency MSA non-infringement representations, leaving Redwood exposed to full defense and indemnity claims from the enterprise client.

**Exact Fixes:**
1. **Hard stop:** Do **not** upload the press photo, and do **not** generate any lookalike of a real athlete (via image reference *or* text prompt).
2. **Path A — Non-celebrity runner (fastest & safest):**
   * Generate a completely generic, non-identifiable runner from scratch using a **GA native Firefly model** with descriptive, non-celebrity prompts (e.g., *"athletic runner mid-stride on a sunlit city track, shot from a low angle"*), **or**
   * Shoot hired talent with a signed commercial model release / license a model-released Adobe Stock image (verifying commercial + modification rights), then composite the client's real sneaker photography.
3. **Path B — If the client wants that specific athlete:** Execute a formal **talent/endorsement agreement** with the athlete (and a commercial license from the photographer/agency if any existing photo is referenced) before generating or publishing anything.
4. **Pre-publication clearance:** Conduct a likeness and trademark check on the final render to confirm the generated runner does not inadvertently resemble the athlete (or any other real person) and contains no stray third-party logos or team uniforms.

---

### Operational Governance Checklist for Redwood Creative
* **Lock Down Controls:** Disable Beta features and unapproved partner models in the Adobe Admin Console for this client workspace.
* **Keep a Provenance Trail:** Export and archive **Content Credentials**, model versions, prompts, and stock/talent releases for every final ad asset.
* **Verify Legal Flow-Down:** Confirm with client legal whether assets must be generated inside the client's Enterprise Adobe instance so indemnification attaches directly to the brand.
