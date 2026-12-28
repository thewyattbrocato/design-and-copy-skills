*Assumptions: External paid ad campaign for an enterprise client; vendor indemnity and regulatory checkpoints are summarized as of late 2026—verify current Adobe Enterprise terms before launch.*

### 1. What Breaks (or Limits) IP Indemnification

Enterprise IP indemnification in Adobe Firefly is a narrow contractual defense promise, not blanket coverage for everything created inside the Firefly UI.

* **Item (2) — Partner third-party model (Breaks indemnity):** Adobe’s IP indemnity applies strictly to **core, generally available (GA) Adobe Firefly models** under a qualifying enterprise agreement. Third-party partner models accessed inside the Firefly interface—as well as any **beta or experimental** features—are excluded from Adobe’s core model indemnity.
* **Item (3) — Unconsented press photo & lookalike runner (Breaks indemnity):** Two separate exclusions void coverage:
  1. **Unclean user inputs:** Uploading a third-party copyrighted photo as a style/structure reference shifts infringement liability back to the user and voids indemnity for resulting claims.
  2. **Intentional mimicry / misuse:** Prompting or referencing specifically to imitate a protected work or recognizable real person voids vendor indemnification.
* **Item (1) — Core Firefly model for product backdrops (Conditional / agency pass-through gap):** This is the only component eligible for Firefly IP indemnity, and only if:
  * It is generated on a **qualifying enterprise plan** (not free, consumer, or standard self-serve seats) using **GA, non-beta** features only.
  * It is not mixed with unindemnified partner-model outputs or unconsented inputs in a way that compromises the final deliverable’s warranty scope.
  * **Agency-to-client pass-through is verified:** Vendor enterprise indemnity covers the subscribing entity by default and does **not** automatically pass through from an agency (Redwood Creative) to its downstream enterprise client unless expressly permitted by the contract.

---

### 2. Legal Risks That Apply

* **Third-party copyright infringement (Item 3):** Uploading the unconsented press photo infringes the photographer’s or publisher’s copyright, and generating "fresh pixels" does not cure substantial similarity in the output.
* **Right of publicity and false endorsement (Item 3):** Generating a recognizable lookalike of a famous athlete wearing the client’s sneakers creates direct right-of-publicity and false-endorsement exposure (implying commercial sponsorship without consent). Neither claim is covered by AI vendor indemnity.
* **Client SOW / warranty breach (Items 1–3):** Representing the ad series as "indemnified" or "IP-cleared" while using excluded partner models, unconsented references, or unverified agency pass-through indemnity exposes Redwood Creative to contractual liability to its client.
* **No enforceable copyright or exclusivity on raw AI elements (Items 1–3):** Commercial plan terms grant permission to use outputs, not exclusivity or copyright. Under U.S. Copyright Office Part 2 guidance (January 2025), text prompts alone do not establish human authorship over raw AI backdrops or textures—only recognizable human-authored elements (real product photography, substantial manual compositing/overpainting, original typography/layout) are protectable.
* **Provenance and ad-disclosure exposure (External ads):** Stripping provenance metadata during ad export or omitting visible disclosure on realistic synthetic depictions of people in regulated markets (such as EU AI transparency rules under Article 50, active August 2026) creates compliance risk.

---

### 3. Exact Fixes

#### Fix operationally now
1. **Lock backdrops (Item 1) to core GA Firefly models:** Confirm all backdrop generations run on a qualifying enterprise seat using core GA Firefly models only (no beta/preview toggles). Retain layered source files (`.psd`/`.ai`) separating human-authored product photography, manual retouching, and typography from AI-generated layers.
2. **Remove partner-model textures (Item 2) from indemnified deliverables:** Do not ship third-party partner-model outputs in any asset represented as Adobe-indemnified. Regenerate the stylized textures using core GA Firefly models, licensed stock/procedural textures, or human-created artwork. (If a partner model is still needed for non-indemnified exploration, isolate it from production assets and clear its separate commercial license terms first.)
3. **Purge the press photo and lookalike workflow (Item 3):** Delete the unconsented press photo and discard all outputs derived from it. Replace with one of two clean paths:
   * **Fictional runner:** Generate a clearly non-identifiable fictional runner using generic descriptive prompts (no athlete names, likeness cues, or third-party photo uploads), and run a visual similarity check before release; **or**
   * **Cleared talent:** Use a properly licensed or newly photographed model/athlete with both rights to the source photo and an explicit written talent release covering AI/synthetic use.
4. **Preserve provenance and apply disclosures on export:** In the export/CDN pipeline, strip only sensitive EXIF (GPS, device serials, local paths) while preserving XMP, C2PA manifests, and accurate IPTC `digitalSourceType` tags (`compositeWithTrainedAlgorithmicMedia` for composites combining real sneaker photos with AI backdrops; `trainedAlgorithmicMedia` for purely generated assets). Re-verify C2PA integrity on the final exported files, and add clear visible AI disclosure at first exposure if realistic synthetic people will run in EU-facing placements.

#### Escalate to legal counsel
1. **Enterprise indemnity & client pass-through:** Have IP/commercial counsel review Redwood Creative’s Adobe enterprise agreement (model allowlists, exclusions, and indemnity caps) and confirm whether indemnity passes through to the enterprise client—or whether the client must license the seat directly—before signing SOW IP warranties.
2. **Likeness & endorsement clearance:** If the client still wants a recognizable athlete (or any near-lookalike), route talent licensing, written AI-use releases, and false-endorsement review through counsel.
3. **Copyright registration & regional disclosures:** Route any U.S. copyright registration for the final ad layouts through IP counsel (to disclose and disclaim unprotectable AI layers) and confirm jurisdiction-specific visible disclosure wording for EU Article 50 and California transparency rules.
