### Bottom-Line Critique

The agency’s SOW claim—*"Because we build inside Adobe Firefly Enterprise, 100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk"*—is **false on its face and inverted in practice**.

Given the agency’s actual internal workflow, **0% of the delivered hero visuals currently carry Adobe IP indemnification**. Every single component of their pipeline independently breaks or falls outside Adobe’s coverage, and "zero copyright risk" is legally impossible for an AI-assisted hero campaign—even with a clean workflow.

---

### Risks Ranked Worst-First

#### 1. Critical — Competitor’s Lifestyle Photo Used as a Style/Composition Reference
* **Why it is #1:** Unlike passive training-data risk, feeding a competitor’s photo into a generator creates **direct, provable copying and derivative-work exposure**. In skincare—where competitors aggressively police hero campaigns—this invites copyright infringement, trade dress/unfair competition claims, and right-of-publicity claims if a model’s likeness or distinctive visual staging carries over.
* **Indemnity impact:** Adobe’s Generative AI User Guidelines require users to hold rights to all uploaded inputs, and Adobe’s Enterprise IP indemnity **explicitly excludes claims arising from user-supplied content**. Uploading an unlicensed competitor photo breaches Adobe’s terms and immediately voids indemnification for the output.

#### 2. Critical — Third-Party Partner Model Selected Inside Firefly
* **Why it is #2:** Being selectable inside Firefly’s interface does **not** make a model covered by Adobe’s standard Firefly IP indemnity. Standard Firefly indemnification applies only to **native Adobe Firefly models** (trained on licensed Adobe Stock and public-domain content).
* **Indemnity impact:** Most third-party partner models (e.g., Flux/Black Forest Labs, Runway, etc.) are excluded from Adobe IP indemnification altogether. While Adobe offers narrow *Creative Partner Model Supplemental Coverage* for specific GA Google and OpenAI models under qualifying enterprise add-ons, it is neither automatic nor universal across partner models.

#### 3. High — Experimental Beta Upscaling Feature
* **Why it is #3:** Adobe’s IP indemnification strictly covers **Generally Available (GA)** commercial features. Any feature designated as **beta, experimental, preview, or early access** is contractually excluded.
* **Indemnity impact:** Passing an asset through a beta upscaler strips or jeopardizes indemnification on the final deliverable, even if the base image was generated cleanly.

#### 4. High — Agency-to-Client Indemnification Pass-Through Gap (Privity)
* **Why it is #4:** Even if the agency fixed all three workflow issues above, Adobe’s Enterprise IP indemnity runs to the **contracting Adobe Enterprise (ETLA) customer**—not automatically to an agency’s downstream client. Standard enterprise software agreements disclaim third-party beneficiaries.
* **Indemnity impact:** Unless Solis Skincare holds the Adobe Enterprise agreement (with the agency working as an authorized contractor) or the agency has a specific ETLA pass-through rider, **Solis cannot enforce Adobe’s indemnity directly**. And if the agency is merely on Creative Cloud for Teams (not a qualifying ETLA with the indemnity entitlement), there is no Adobe indemnity at all.

#### 5. Medium-High — The "Zero Copyright Risk" Myth (Uncopyrightability & Non-Indemnified Exposure)
* **No exclusivity on hero creative:** Under U.S. Copyright Office rules, purely AI-generated visuals lack sufficient human authorship to be copyrightable. For a **hero campaign**, that means Solis cannot stop competitors from copying or scraping its flagship visuals unless there is substantial, documented human creative authorship.
* **Indemnification ≠ immunity:** Indemnity is a post-claim financial backstop (subject to contract caps, notice/defense-control rules, and exclusions for post-generation edits or trademark/publicity issues). It will not prevent a preliminary injunction, a forced media pull, or reputational damage.

---

### What Must Change

#### 1. Workflow Changes (Before Any Production Begins)
* **Ban third-party/competitor reference images:** Immediately purge the competitor photo and any assets derived from it. Restrict style/composition references to **Solis-owned photography, original agency sketches/moodboards built from cleared assets, or commercially licensed stock** whose license explicitly permits AI reference/derivative use.
* **Lock to GA native Firefly models:** Restrict generation to **Generally Available native Adobe Firefly models** (enforce this via Adobe Admin Console model controls if possible). Only allow a partner model if Solis’s legal team confirms it is GA *and* explicitly covered under active Adobe supplemental indemnity terms.
* **Remove beta tools from the pipeline:** Replace the experimental beta upscaler with a **GA, non-beta** workflow (e.g., standard Photoshop resampling/Super Resolution, GA Firefly tools, or traditional high-res compositing).
* **Build human authorship into hero deliverables:** Shoot real Solis product packaging/hero elements and combine them through documented human art direction, compositing, and retouching so Solis owns protectable copyright in the finished campaign layouts.

#### 2. SOW & Contractual Changes
* **Strike the blanket claim:** Delete *"100% of delivered visuals carry full Adobe IP indemnification and zero copyright risk."* Replace it with an accurate specification of approved tools (GA native Firefly only), prohibited inputs, and realistic IP allocation.
* **Close the privity gap:** Have the agency work inside **Solis Skincare’s own qualifying Adobe Enterprise (ETLA) environment** as an authorized contractor. If the agency must use its own license, require proof of a qualifying ETLA with explicit client pass-through **plus** a direct IP indemnity from the agency in the MSA/SOW covering its AI workflow and inputs.
* **Add AI disclosure & ownership terms:** Require the agency to flag which assets contain AI-generated components, obtain Solis’s sign-off before deploying AI visuals in flagship paid media, and warrant that no unlicensed third-party content or real-person likenesses were used as inputs.

#### 3. Governance & Pre-Launch Verification
* **Require a provenance log + Content Credentials (C2PA):** For every delivered hero asset, require the agency to preserve C2PA metadata and submit a lightweight manifest logging: model name/version, GA status, prompt, and the source/license of every reference image used.
* **Run pre-launch clearance:** Before buying media, run reverse-image searches against key skincare competitors, verify model/likeness clearance, and conduct a standard legal/trade-dress review on the final hero layouts.
