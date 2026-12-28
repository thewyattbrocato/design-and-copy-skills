### Quick Verdict by Activity

| Planned Activity | Adobe IP Indemnification? | Primary Exposure |
| :--- | :--- | :--- |
| **(1) Core Firefly model for product backdrops** | **Eligible — with conditions** (enterprise tier, GA feature, clean inputs, proper licensee structure) | Voided if run on a non-enterprise plan, a beta feature, or if agency-to-client coverage isn't aligned |
| **(2) Partner third-party model inside Firefly for stylized textures** | **Broken (Excluded)** | Partner models sit outside Adobe's Firefly indemnity and carry separate third-party terms/training-data risk |
| **(3) Unconsented press photo of a famous athlete as reference for a lookalike runner** | **Broken (Excluded)** | Severe direct liability: Right of Publicity, Lanham Act false endorsement, copyright infringement, and client MSA breach |

---

### 1. What Breaks IP Indemnification

Adobe's Firefly IP indemnification only protects eligible enterprise customers against third-party IP claims arising from **native, generally available (GA) Adobe Firefly outputs** generated from clean inputs. Three things in Redwood Creative's plan break or jeopardize that protection:

1. **Using a Partner Third-Party Model (Activity 2):** Even though partner models (e.g., Google, OpenAI, etc.) are surfaced inside the same Firefly interface, Adobe explicitly carves out non-Adobe partner models from Firefly IP indemnification. Indemnification is **model-dependent, not interface-dependent**. Outputs from partner models fall under separate partner terms and do not share Firefly's commercially safe training-data baseline.
2. **Uploading an Unconsented Third-Party Reference Image & Targeting a Real Person (Activity 3):** Adobe's indemnity explicitly excludes claims arising from **customer-supplied inputs** (reference images, style/structure references, or prompts directing the model to mimic a specific person or brand). Uploading a press photo without commercial rights and generating a recognizable celebrity lookalike also violates Adobe's Generative AI User Guidelines, leaving Redwood Creative and its client completely unindemnified.
3. **Hidden Traps That Can Break Even Activity 1:**
   * **Beta/Trial Features:** Any feature, model, or app surface labeled *beta* or *trial* is excluded from indemnification.
   * **Licensee / Agency Pass-Through Gap:** Adobe's enterprise IP indemnity covers the contracting Adobe enterprise customer. If Redwood Creative generates assets under its own non-enterprise Creative Cloud plan—or under an agency plan that does not pass indemnity through to downstream clients—the enterprise client may have no direct coverage from Adobe.
   * **Downstream Modifications / Combinations:** Combining an otherwise indemnified Firefly backdrop with unindemnified partner-model textures or infringing foreground elements strips protection from the infringing parts/combination.

---

### 2. Applicable Legal Risks

* **Right of Publicity / Misappropriation of Likeness (State Law — Activity 3):** Using a recognizable lookalike of a famous athlete in commercial advertising without consent is a textbook publicity-rights violation. Courts have repeatedly held that commercial lookalikes and unmistakable evocations of a celebrity's identity are actionable even if the celebrity's name is never mentioned.
* **False Endorsement & Unfair Competition (Lanham Act § 43(a), 15 U.S.C. § 1125(a) — Activity 3):** Placing the client's sneakers on a famous athlete lookalike implies sponsorship, affiliation, or endorsement, exposing both the agency and the brand to federal injunctive relief, disgorgement of profits, damages, and attorneys' fees.
* **Copyright Infringement (17 U.S.C. § 106 — Activity 3):** Press photos are copyrighted by the photographer or wire/photo agency (e.g., AP, Getty, Reuters). Uploading the photo without a license creates an unauthorized reproduction, and generating a lookalike that carries over protectable expression (pose, framing, lighting, composition) creates an unauthorized derivative work. Standard editorial licenses never cover commercial ads or AI reference ingestion.
* **Deceptive Advertising / FTC Endorsement Guides (Activity 3):** Implying a famous athlete wears or endorses the product when no endorsement exists creates false-advertising exposure.
* **Third-Party Model Training-Data & Licensing Risk (Activity 2):** Partner models may be trained on broader, non-indemnified datasets and carry different commercial-use or output-ownership terms. If a "test" texture leaks into final production files, the client inherits unindemnified IP exposure.
* **Agency-Client Contract Breach & Indemnity Shift (Activities 2 & 3):** Standard agency MSAs require Redwood Creative to warrant that deliverables do not infringe third-party IP or publicity rights and to indemnify the client. Because Adobe will deny coverage on Activities 2 and 3, **Redwood Creative absorbs the defense costs and damages**.

---

### 3. Exact Fixes

#### Fix for Activity 1 (Product Backdrops)
* **Confirm Enterprise Entitlement & Licensee Structure:** Verify the work is generated under an Adobe Enterprise agreement that explicitly includes the **Firefly IP Indemnity** rider. Ideally, run generation inside the **enterprise client's own Adobe Enterprise tenant** (with Redwood added as an authorized agency user) or confirm with legal that Redwood's enterprise agreement covers client deliverables.
* **Use GA Eligible Features Only:** Restrict production to generally available, native Adobe Firefly models/features listed in Adobe's current *Eligible Firefly Features* Product Description—no beta tools or beta apps.
* **Keep an Audit Trail:** Preserve **Content Credentials (C2PA)** metadata, prompt logs, and model/version records for every final asset so the client can prove provenance if a claim ever arises.

#### Fix for Activity 2 (Stylized Textures)
* **Block Partner Models from Production Deliverables:** Do not include any partner-model output in final ad assets unless the client's legal team reviews the specific partner model's terms and signs off in writing on accepting unindemnified risk.
* **Enforce Governance in the Admin Console:** Disable third-party partner models in the Adobe Admin Console for this client workspace (or, if strictly used for early internal moodboarding, quarantine and watermark them so they can never be composited into production layouts).
* **Use Indemnified or Cleared Alternatives:** Generate the stylized textures using **native GA Firefly models**, **Adobe Substance 3D / procedural textures**, licensed **Adobe Stock** assets, or a **Firefly Custom Model** trained exclusively on client-owned brand assets.

#### Fix for Activity 3 (Athlete Lookalike Runner)
* **Cancel the Press-Photo Upload and Lookalike Concept Immediately:** Never upload unconsented third-party photos as references and never prompt for or imitate a real person's likeness.
* **Choose One of Two Clean Production Paths:**
  1. **Generic Runner (No Celebrity Likeness):** Generate a non-identifiable, generic runner using text-only prompts in a native GA Firefly model (no celebrity names, no third-party photo references, and run a visual check to ensure the output does not inadvertently resemble a real athlete)—**or** photograph a hired talent model under a signed commercial model release wearing the actual sneakers, using Firefly only for clean set/backdrop extensions.
  2. **Licensed Athlete Endorsement (If the Client Wants That Athlete):** Execute a formal talent/endorsement agreement covering **Name, Image, and Likeness (NIL)** and explicit **AI/digital-replica rights**, and source imagery from an original commercial shoot (or obtain a commercial + AI-derivative license from the copyright owner of any existing photo).

#### Agency-Wide Safeguard
* **Add a Pre-Flight Provenance Gate:** Before any AI-assisted asset goes to the client, require a sign-off log verifying: (1) native GA Firefly model used, (2) zero partner-model assets in final composites, (3) 100% cleared/owned inputs and talent releases, and (4) Content Credentials intact.

*(Note: This is practical legal/compliance risk analysis, not formal legal advice—have the client's counsel verify the exact Adobe Enterprise Product Description and indemnity rider tied to their contract date.)*
