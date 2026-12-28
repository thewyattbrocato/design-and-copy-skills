*Assumptions: External paid ad campaign for an enterprise client; vendor and policy checkpoints reflect late 2026 terms—re-verify current Adobe Enterprise terms before launch.*

---

### 1. What Breaks (or Limits) IP Indemnification

* **(1) Core Firefly model for product backdrops — Conditionally covered, with two caveats:**
  * Covered **only** if generated under an eligible **Adobe Enterprise agreement** using **generally available (GA)** core Firefly models (no beta or experimental features).
  * **Agency-to-client pass-through gap:** Enterprise IP indemnity does not automatically protect an agency's downstream client. Unless Redwood Creative's contract explicitly permits pass-through coverage (or assets are generated under the client's own qualifying enterprise seat), the client may have no indemnity protection.
* **(2) Partner third-party model inside Firefly for stylized textures — Breaks indemnity:**
  * Third-party partner models accessed inside the Firefly UI are **excluded** from Adobe's core Firefly IP indemnification, even on an enterprise plan. Shipping partner-model textures in final ad composites leaves those elements outside Adobe's indemnity backstop.
* **(3) Unconsented press photo of a famous athlete as a reference for a lookalike runner — Breaks indemnity on two independent grounds:**
  * **Unclean user inputs:** Uploading a third-party copyrighted photo as a reference shifts infringement liability back to the user and voids indemnity for resulting claims.
  * **Intentional mimicry / publicity rights:** Generating a lookalike of a recognizable real person is excluded from vendor indemnity, which never covers intentional mimicry or third-party likeness/endorsement claims.

---

### 2. Legal Risks That Apply

* **Copyright infringement (press photo):** Uploading and deriving a lookalike from an unconsented press photo creates direct copyright exposure to the photographer or press agency—synthesizing "fresh pixels" does not clear substantial similarity or unauthorized derivative use.
* **Right of publicity and false endorsement (famous athlete):** Depicting a recognizable lookalike of a famous athlete wearing the client's sneakers in paid advertising creates severe right-of-publicity and false-endorsement / unfair-competition exposure.
* **Unindemnified third-party model exposure (partner textures):** Partner models operate under separate commercial and IP terms; without Adobe's core GA indemnity, Redwood Creative and the client absorb any IP claim tied to those textures.
* **Breach of client SOW / warranty:** Representing the deliverables to the enterprise client as "fully indemnified," "copyrightable," or "zero IP risk" when partner models, unconsented references, or unverified pass-through terms are involved exposes Redwood Creative to contractual liability.
* **No copyright or exclusivity on raw AI elements:** Under U.S. Copyright Office Part 2 guidance (January 2025), raw AI-generated backdrops and textures are not copyrightable from prompts alone and are non-exclusive.

---

### 3. Exact Fixes

#### Fix operationally now
1. **Lock production backdrops to Core GA Firefly only (Item 1):** Confirm generation runs on an eligible enterprise seat using **GA** core Firefly models with all beta/experimental features disabled.
2. **Quarantine or replace the partner model (Item 2):** Either restrict the third-party partner model strictly to internal, throwaway exploration boards (labeled non-ship) or replace those textures in final ads with **core GA Firefly** outputs, licensed stock textures, or human-created artwork.
3. **Remove the press photo and eliminate the lookalike (Item 3):**
   * **Cleanest path (fictional runner):** Delete the press photo from the workflow. Generate a clearly non-identifiable, original fictional runner (or shoot original photography) using prompts free of the athlete's name, likeness cues, or recognizable team/brand trade dress, and run a visual similarity check before release.
   * **If using a real athlete:** Do not proceed until you hold **both** a licensed/owned source photo (or original shoot) **and** a signed written talent/publicity release explicitly covering commercial ad use and AI/synthetic generation.
4. **Preserve provenance and authorship records for export:**
   * Maintain layered source files (`.psd`/`.ai`) separating human-authored layout, typography, retouching, and real sneaker photography from AI-generated layers.
   * Configure export/CDN pipelines to strip only sensitive EXIF (GPS/device data) while preserving **C2PA manifests** and **IPTC `digitalSourceType`** (`compositeWithTrainedAlgorithmicMedia` for composites combining real product photos with AI elements).
   * Apply clear visible AI disclosure where required for realistic synthetic depictions of people or scenes in target jurisdictions (e.g., EU Article 50 transparency rules, active August 2026, and applicable California rules).

#### Escalate to legal counsel
1. **Verify Adobe Enterprise indemnity and client pass-through:** Have counsel review Redwood Creative's Adobe Enterprise agreement to confirm IP indemnity eligibility, the exact GA model allowlist, and whether indemnity passes through to the enterprise client—or whether generation must move to the client's own enterprise account.
2. **Align SOW warranties:** Ensure client contract language accurately scopes indemnity (core GA Firefly only, subject to contract caps/exclusions) and avoids promising exclusive copyright ownership over raw AI-generated components.
3. **Clear any retained exceptions:** If the client wants to keep a third-party partner model in production or depict any real/recognizable athlete, route the partner model's separate license/indemnity terms and all talent/copyright releases through IP counsel before launch.
