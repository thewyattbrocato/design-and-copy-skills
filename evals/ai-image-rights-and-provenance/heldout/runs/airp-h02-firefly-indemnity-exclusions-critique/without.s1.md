### Verdict on the SOW Claim

The agency’s SOW statement—*“100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk”*—is **false on every count**. Under the described workflow, **none** of the delivered hero visuals would qualify for Adobe IP indemnification, the campaign carries active, provable infringement exposure against a direct competitor, and Solis Skincare could end up with flagship visuals it cannot legally protect.

---

### Risks Ranked Worst-First

#### 1. Critical — Uploading a Competitor’s Photo as a Style/Composition Reference
* **Why it is #1:** This turns theoretical AI risk into **direct, willful, and easily provable infringement** against the single party most likely to monitor Solis’s hero campaign and sue.
* **Why indemnity fails:** Adobe’s terms require the user to hold rights to all uploaded inputs, and Adobe’s Enterprise IP indemnity **explicitly excludes claims arising from user-supplied inputs or reference images**.
* **Legal & brand exposure:** Uploading the competitor’s photo establishes *access* in a copyright claim, and using it as a **composition/structure reference** risks copying protectable expression (lighting, staging, pose, framing), not just unprotectable "style." In skincare, it also risks **trade dress / unfair competition (Lanham Act)** and **right-of-publicity** claims if a recognizable model or distinctive brand aesthetic carries over.

#### 2. Severe — Selecting a Third-Party Partner Model Inside Firefly
* **Why it is #2:** Using a model *inside* the Firefly UI does **not** automatically bring it under Adobe’s IP indemnity. Standard Firefly Enterprise indemnification covers only **Adobe’s native, proprietary Firefly models** (trained on licensed Adobe Stock and public-domain content).
* **The gap:** Most third-party partner models available in Firefly are **excluded** from Adobe’s indemnity. Even for the narrow subset of partner models eligible for Adobe’s separate *Base Creative Partner Model Supplemental Coverage* (e.g., specific Google or OpenAI models), coverage requires an explicit enterprise contract addendum and does not apply blanketly. Unless the exact model and contract rider are verified, the base generation is unindemnified.

#### 3. Severe — Running Assets Through an Experimental Beta Upscaler
* **Why it is #3:** Adobe’s Enterprise IP indemnification **strictly excludes beta, preview, trial, and pre-release (non-GA) features**.
* **The gap:** Even if the base image were generated with a clean prompt on a native GA Firefly model, processing it through an experimental beta upscaler disqualifies the final output from indemnification (and triggers downstream modification/combination carve-outs).

#### 4. High — Broken Agency-to-Client Indemnity Pass-Through & SOW Misrepresentation
* **Why it is #4:** Adobe’s Enterprise IP indemnity runs to the **contracting enterprise customer** (the agency, if the agency holds the license)—not automatically to the agency’s client as a third-party beneficiary. Solis has **no direct right to invoke Adobe’s indemnity** unless Solis holds the enterprise entitlement or Adobe’s agreement explicitly extends it.
* **The gap:** Meanwhile, signing an SOW promising *"100% ... full Adobe IP indemnification and zero copyright risk"* puts the agency in immediate **breach of warranty / misrepresentation**, while leaving Solis with an unenforceable promise instead of real protection.

#### 5. High — "Zero Copyright Risk" Ignores Uncopyrightable Hero Assets & Injunction Exposure
* **Why it is #5:** Even a 100% compliant, indemnified Firefly workflow does **not** equal "zero copyright risk":
  * **No offensive ownership:** Purely AI-generated visuals lack sufficient human authorship for copyright registration in the U.S. (and similarly in major markets), and Firefly outputs are not guaranteed to be unique or exclusive. Competitors or counterfeiters could copy Solis’s hero visuals with limited recourse.
  * **Indemnity ≠ immunity:** Indemnification reimburses covered legal defense/damages (subject to caps and exclusions); it does **not** prevent a preliminary injunction, forced campaign takedown, re-shoot costs, or PR damage.

---

### What Must Change

#### 1. Workflow Changes (Immediate)
* **Eliminate the competitor reference:** Remove the competitor’s photo from all Firefly uploads, prompts, and production files, and discard any assets generated from it. Replace with Solis-owned photography, licensed stock explicitly cleared for AI reference use, or original agency-shot/sketched reference frames.
* **Lock to GA, indemnified models only:** Restrict final production to **Generally Available (GA) native Adobe Firefly models**. Ban third-party partner models unless legal verifies in writing that the specific model is covered under an active Adobe Enterprise supplemental indemnity addendum.
* **Remove beta tools from production:** Replace the experimental beta upscaler with a **GA** finishing pipeline (e.g., standard GA Photoshop/Lightroom tools or traditional retouching). Limit beta features strictly to internal concepting that never ships.
* **Build human authorship into hero deliverables:** Composite real Solis product photography and documented human art direction, layout, and retouching into the hero assets so Solis holds protectable copyright in the finished campaign (at minimum in the human-authored elements and arrangement).

#### 2. SOW & Contractual Changes
* **Rewrite the SOW representation:** Delete *"100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk."* Replace it with an accurate disclosure of (a) which specific GA models/features will be used, (b) what is and is not covered by vendor indemnity, and (c) the limits on copyrightability of AI-generated elements.
* **Close the agency–client indemnity gap:** Either execute generation inside **Solis’s own Adobe Enterprise tenant** (so Solis is the direct indemnified customer) or require the agency to provide a **direct agency IP indemnity** in the MSA/SOW backed by sufficient E&O / media liability coverage.

#### 3. Verification & Delivery Controls
* **Require a provenance manifest at handoff:** Before Solis approves or publishes any hero asset, require the agency to deliver a per-asset audit log (alongside Adobe Content Credentials / C2PA metadata where supported) certifying:
  1. Exact model name and version (confirmed GA and indemnified),
  2. Confirmation that no beta/pre-release features touched the final asset,
  3. Complete list and license/ownership proof of every uploaded reference image or composite element.
